import csv
import os
from smart_complaint_manager import CSV_FILE, REPORT_FILE, EXPECTED_HEADERS
from ui import (header, section, prompt, get_choice, show_options, confirm,
                message, complaint_table, complaint_details, details)

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


def _load_complaints():
    """Load complaints from CSV_FILE safely, returning (complaints, ok)."""
    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            if not reader.fieldnames or reader.fieldnames != EXPECTED_HEADERS:
                message("Complaint database is empty or has invalid headers.", "ERROR")
                return [], False
            return list(reader), True
    except FileNotFoundError:
        message("Complaint database not found.", "ERROR")
        return [], False
    except (OSError, csv.Error) as error:
        message(f"Unable to read complaint database: {error}", "ERROR")
        return [], False


def _write_csv_safely(target_path, fieldnames, rows):
    """Write CSV rows to a temporary file and atomically replace target_path."""
    temp_path = target_path + ".tmp"
    try:
        with open(temp_path, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        os.replace(temp_path, target_path)
        return True
    except OSError as error:
        if os.path.exists(temp_path):
            try:
                os.remove(temp_path)
            except OSError:
                pass
        message(f"Unable to save file safely: {error}", "ERROR")
        return False


def admin_login():
    header("ADMIN LOGIN", "ADMIN / COMPLAINT MANAGEMENT")

    username = prompt("Username (0 to return)")
    if username == "0":
        return False
    password = prompt("Password")

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        message("Login successful!", "SUCCESS")
        return True

    message("Invalid username or password.", "ERROR")
    return False


def view_all_complaints():
    header("ALL COMPLAINTS", "ADMIN / COMPLAINT MANAGEMENT")

    complaints, ok = _load_complaints()
    if not ok:
        return

    if not complaints:
        message("No complaints registered yet.", "INFO")
        return

    complaint_table(complaints)


def search_complaint():
    header("SEARCH COMPLAINT", "ADMIN / COMPLAINT MANAGEMENT")

    search_id = prompt("Complaint ID (0 to return)").upper()
    if search_id == "0":
        return

    complaints, ok = _load_complaints()
    if not ok:
        return

    for complaint in complaints:
        if (complaint.get("Complaint_ID") or "").strip().upper() == search_id:
            message("Complaint found.", "SUCCESS")
            complaint_details(complaint)
            return

    message(f"No complaint found with ID: {search_id}", "WARNING")


def update_complaint_status():
    header("UPDATE COMPLAINT STATUS", "ADMIN / COMPLAINT MANAGEMENT")

    search_id = prompt("Complaint ID (0 to return)").upper()
    if search_id == "0":
        return

    complaints, ok = _load_complaints()
    if not ok:
        return

    for complaint in complaints:
        if (complaint.get("Complaint_ID") or "").strip().upper() == search_id:
            message("Complaint found.", "SUCCESS")
            complaint_details(complaint)
            section("Select new status")
            choices = {"1": "Pending", "2": "In Progress", "3": "Resolved", "0": "Cancel"}
            show_options(choices)
            choice = get_choice(choices)
            if choice == "0" or not confirm("Apply this status change?"):
                message("Update cancelled; no changes saved.")
                return

            old_status = complaint.get("Status") or ""
            new_status = choices[choice]
            complaint["Status"] = new_status

            if not _write_csv_safely(CSV_FILE, EXPECTED_HEADERS, complaints):
                complaint["Status"] = old_status
                return

            message("Status updated successfully!", "SUCCESS")
            details([("Complaint ID", search_id), ("Old status", old_status), ("New status", new_status)])
            return

    message(f"No complaint found with ID: {search_id}", "WARNING")


def sort_complaints_by_priority():
    header("COMPLAINTS BY PRIORITY", "ADMIN / COMPLAINT MANAGEMENT")

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    complaints, ok = _load_complaints()
    if not ok:
        return

    if not complaints:
        message("No complaints registered yet.", "INFO")
        return

    sorted_complaints = sorted(
        complaints,
        key=lambda complaint: priority_order.get(
            (complaint.get("Priority") or "").strip(), 4
        )
    )

    complaint_table(sorted_complaints)


def generate_complaint_report():
    header("GENERATE COMPLAINT REPORT", "ADMIN / COMPLAINT MANAGEMENT")

    complaints, ok = _load_complaints()
    if not ok:
        return

    if not complaints:
        message("No complaints available to generate a report.", "INFO")
        return

    if not confirm("Generate report and replace any previous report?"):
        message("Report generation cancelled.")
        return

    if not _write_csv_safely(REPORT_FILE, EXPECTED_HEADERS, complaints):
        return

    message("Report generated successfully!", "SUCCESS")
    details([("Total records", len(complaints)), ("Saved to", REPORT_FILE)])

