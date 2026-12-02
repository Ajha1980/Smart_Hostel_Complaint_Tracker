import csv
from smart_complaint_manager import CSV_FILE, EXPECTED_HEADERS
from ui import header, section, distribution, message, rule


def generate_analytics():
    header("COMPLAINT ANALYTICS", "ADMIN / INSIGHTS")

    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            if not reader.fieldnames or reader.fieldnames != EXPECTED_HEADERS:
                message("Complaint database is empty or has invalid headers.", "ERROR")
                return
            complaints = list(reader)

        if not complaints:
            message("No complaints available for analysis.")
            return

        total = len(complaints)

        # Count complaints by status
        status_count = {
            "Pending": 0,
            "In Progress": 0,
            "Resolved": 0
        }

        # Count complaints by priority
        priority_count = {
            "High": 0,
            "Medium": 0,
            "Low": 0
        }

        # Count complaints by category
        category_count = {}

        invalid_status = 0
        invalid_priority = 0

        for complaint in complaints:
            status = (complaint.get("Status") or "").strip()
            priority = (complaint.get("Priority") or "").strip()
            category = (complaint.get("Category") or "").strip() or "Unspecified"

            if status in status_count:
                status_count[status] += 1
            else:
                invalid_status += 1

            if priority in priority_count:
                priority_count[priority] += 1
            else:
                invalid_priority += 1

            category_count[category] = (
                category_count.get(category, 0) + 1
            )

        if invalid_status:
            status_count["Invalid / Other"] = invalid_status
        if invalid_priority:
            priority_count["Invalid / Other"] = invalid_priority

        # Calculate resolution percentage safely (total > 0 is guaranteed here)
        resolution_rate = (
            status_count["Resolved"] / total
        ) * 100

        # Display the calculations in a readable dashboard
        section("Overview")
        print(f"  Total complaints: {total}   |   Resolution rate: {resolution_rate:.2f}%")
        if invalid_status or invalid_priority:
            message(
                f"Detected {invalid_status} invalid status and {invalid_priority} invalid priority record(s).",
                "WARNING",
            )
        distribution("Status distribution", status_count, total)
        distribution("Priority distribution", priority_count, total)
        distribution("Category distribution", category_count, total)
        rule()

    except FileNotFoundError:
        message("Complaint database not found.", "ERROR")
    except (OSError, csv.Error) as error:
        message(f"Unable to read complaint database: {error}", "ERROR")
