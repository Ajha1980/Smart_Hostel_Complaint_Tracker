import csv
import os
from ui import header, section, prompt, get_choice, show_options, confirm, message, details

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "complaints.csv")
REPORT_FILE = os.path.join(BASE_DIR, "complaint_report.csv")
EXPECTED_HEADERS = [
    "Complaint_ID",
    "Student_Name",
    "Enrollment_ID",
    "Room_No",
    "Category",
    "Description",
    "Priority",
    "Status",
]


def initialize_csv(csv_path=CSV_FILE):
    """Create or validate the CSV database without overwriting existing data."""
    try:
        if not os.path.exists(csv_path) or os.path.getsize(csv_path) == 0:
            with open(csv_path, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(EXPECTED_HEADERS)
            return True

        with open(csv_path, "r", newline="") as file:
            reader = csv.reader(file)
            header_row = next(reader, None)

        if header_row is None:
            with open(csv_path, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(EXPECTED_HEADERS)
            return True

        if header_row != EXPECTED_HEADERS:
            message(
                "Invalid CSV headers in complaints.csv. Existing data was not overwritten.",
                "ERROR",
            )
            return False

        return True
    except (OSError, csv.Error) as error:
        message(f"Unable to initialize complaint database: {error}", "ERROR")
        return False


def generate_complaint_id(csv_path=CSV_FILE):
    """Generate the next unique complaint ID, guarding against malformed or duplicate IDs."""
    max_id = 0
    seen_ids = set()

    with open(csv_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for complaint in reader:
            complaint_id = (complaint.get("Complaint_ID") or "").strip().upper()

            if complaint_id.startswith("C") and complaint_id[1:].isdigit():
                if complaint_id in seen_ids:
                    raise ValueError(f"Duplicate complaint ID detected: {complaint_id}")
                seen_ids.add(complaint_id)
                number = int(complaint_id[1:])
                max_id = max(max_id, number)

    return f"C{max_id + 1:03d}"

def register_complaint():
    header("REGISTER A COMPLAINT", "HOME / STUDENT SERVICES")
    print("  Enter 0 during data entry to cancel; choose n at review.")

    section("01 / Student details")
    name = prompt("Student name")
    while name != "0" and (
        len(name) < 2
        or len(name) > 50
        or not any(char.isalpha() for char in name)
        or not all(char.isalpha() or char.isspace() or char in ".-'"
                for char in name)
    ):
        message("Enter a valid name (2-50 characters, letters only).", "ERROR")
        name = prompt("Student name")
    if name == "0":
        message("Registration cancelled; no complaint saved.")
        return

    enrollment_id = prompt("Enrollment ID").upper()
    while enrollment_id != "0" and (
        not (10 < len(enrollment_id) < 13)
        or not enrollment_id.isascii()
        or not enrollment_id.isalnum()
    ):
        message("Enter a valid Enrollment ID using letters and numbers only.", "ERROR")
        enrollment_id = prompt("Enrollment ID").upper()
    if enrollment_id == "0":
        message("Registration cancelled; no complaint saved.")
        return

    section("02 / Hostel location")
    hostel_blocks = {"1": ("C", range(1, 13)), "2": ("D", range(1, 7)), "3": ("E", range(1, 2))}
    options = {key: "Block " + value[0] for key, value in hostel_blocks.items()}
    options["0"] = "Cancel"
    show_options(options)
    block_choice = get_choice(options, "Hostel block")
    if block_choice == "0":
        message("Registration cancelled; no complaint saved.")
        return
    block_name, sub_blocks = hostel_blocks[block_choice]
    section(f"Sub-block of {block_name}")
    options = {str(number): f"{block_name}{number}" for number in sub_blocks}
    options["0"] = "Cancel"
    show_options(options)
    sub_block = get_choice(options, "Sub-block number")
    if sub_block == "0":
        message("Registration cancelled; no complaint saved.")
        return
    room_number = prompt("Room number")
    while room_number != "0" and (not room_number.isdecimal() or not 101 <= int(room_number) < 1300):
        message("Enter a room number between 101 and 1299.", "ERROR")
        room_number = prompt("Room number")
    if room_number == "0":
        message("Registration cancelled; no complaint saved.")
        return
    room = f"{block_name}-{sub_block} {room_number}"

    section("03 / Complaint details")
    categories = {"1": "Electrical", "2": "Plumbing", "3": "Cleaning", "4": "Food", "5": "Internet", "6": "Other", "0": "Cancel"}
    show_options(categories)
    category_choice = get_choice(categories, "Complaint category")
    if category_choice == "0":
        message("Registration cancelled; no complaint saved.")
        return
    category = categories[category_choice]
    description = prompt("Describe the issue (max 120 chars)")
    while description != "0" and (not description or len(description) > 120):
        if not description:
            message("Description cannot be empty.", "ERROR")
        else:
            message(
                f"Description must be 120 characters or fewer (currently {len(description)}).",
                "ERROR",
            )
        description = prompt("Describe the issue (max 120 chars)")
    if description == "0":
        message("Registration cancelled; no complaint saved.")
        return
    section("04 / Priority")
    priorities = {"1": "Low", "2": "Medium", "3": "High", "0": "Cancel"}
    show_options(priorities)
    priority_choice = get_choice(priorities, "Priority")
    if priority_choice == "0":
        message("Registration cancelled; no complaint saved.")
        return
    priority = priorities[priority_choice]

    section("05 / Review and submit")
    details([("Student", name), ("Enrollment ID", enrollment_id), ("Room", room),
             ("Category", category), ("Description", description), ("Priority", priority)])
    if not confirm("Submit this complaint?"):
        message("Registration cancelled; no complaint saved.")
        return

    if not initialize_csv():
        message("Cannot register complaint because the database is invalid.", "ERROR")
        return

    # Generate ID safely
    try:
        complaint_id = generate_complaint_id()
    except ValueError as error:
        message(str(error), "ERROR")
        message("Please contact the administrator.", "INFO")
        return
    except (OSError, csv.Error) as error:
        message(f"Unable to read complaint database: {error}", "ERROR")
        return

    # Default status
    status = "Pending"

    try:
        # Ensure the existing file ends with a newline
        with open(CSV_FILE, "rb+") as file:
            file.seek(0, 2)

            if file.tell() > 0:
                file.seek(-1, 2)

                if file.read(1) != b"\n":
                    file.write(b"\n")

        # Save complaint
        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                complaint_id,
                name,
                enrollment_id,
                room,
                category,
                description,
                priority,
                status
            ])
    except OSError as error:
        message(f"Unable to save complaint: {error}", "ERROR")
        return

    message("Complaint registered successfully!", "SUCCESS")
    details([("Complaint ID", complaint_id), ("Student", name), ("Enrollment ID", enrollment_id),
             ("Room", room), ("Category", category), ("Priority", priority), ("Status", status)])
    print("  Save your complaint ID for future reference.")


def main():
    initialize_csv()

    register_complaint()


if __name__ == "__main__":
    main()