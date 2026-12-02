# Smart Hostel Complaint Tracker

A Python-based command-line application designed to simplify hostel complaint registration, management and tracking.

The Smart Hostel Complaint Tracker provides students with a structured way to submit hostel-related complaints and gives administrators tools to manage complaint records, monitor their status and analyse complaint data.

Developed as a collaborative university project for Computational Thinking and Programming.

## Features

### Student Module
- Register hostel-related complaints.
- Enter student details, enrollment ID and hostel room information.
- Select complaint categories: Electrical, Plumbing, Cleaning, Food, Internet and Other.
- Assign complaint priority: Low, Medium or High.
- Review complaint information before submission.
- Receive a unique complaint ID for tracking.
- Cancel registration at different stages.

### Administrator Module
- Administrator login.
- View all registered complaints.
- Search complaints using their unique complaint ID.
- Update complaint statuses:
  - Pending
  - In Progress
  - Resolved
- Sort complaints according to priority.
- Generate CSV complaint reports.

### Analytics Module
- Calculate the total number of complaints.
- Analyse complaint distribution by status.
- Analyse complaint distribution by priority.
- Analyse complaint distribution by category.
- Calculate the complaint resolution percentage.
- Display visual distribution bars directly in the terminal.

### User Interface
- Structured command-line menus.
- Consistent headers and section separators.
- Formatted complaint tables.
- Aligned complaint details.
- Text-based visual analytics bars.

## Technologies Used

- Python 3
- CSV module
- File handling
- Modular programming
- Command-Line Interface (CLI)

## Project Structure

```text
Smart_Hostel_Complaint_Tracker/
│
├── main.py
├── ui.py
├── smart_complaint_manager.py
├── admin.py
├── analytics.py
│
├── README.md
└── .gitignore
```

### Module Description

| File | Description |
|---|---|
| `main.py` | Controls the main application flow and menu navigation. |
| `ui.py` | Handles CLI formatting, menus, tables and visual presentation. |
| `smart_complaint_manager.py` | Handles complaint registration, validation, ID generation and database initialization. |
| `admin.py` | Implements administrator login and complaint management operations. |
| `analytics.py` | Processes complaint data and generates analytical summaries. |

## Getting Started

### Prerequisites

- Python 3.x
- A terminal or command-line environment.

No external Python packages are required by the current implementation.

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/satwik0708-create/Smart_Hostel_Complaint_Tracker.git
```

**2. Navigate to the project directory**

```bash
cd Smart_Hostel_Complaint_Tracker
```

**3. Run the application**

```bash
python3 main.py
```

On systems where Python is configured as `python`, you can alternatively use:

```bash
python main.py
```

## Data Storage

The application uses CSV files for persistent storage.

- `complaints.csv` stores registered complaint records.
- `complaint_report.csv` stores generated complaint reports.

The complaint database is automatically initialized when the application starts if the file does not exist or is empty.

Existing complaint records are preserved when the application is restarted.

The CSV files are generated locally and are not included in the repository, allowing each user to start with a fresh database.

## Administrator Access

The current university demonstration version uses hardcoded administrator credentials.

These credentials are intended only for demonstration purposes and should not be considered secure authentication.

## Team Contributions

| Team Member | Responsibility |
|---|---|
| Satwik Yenumula | Computational Logic & Core Development |
| Rishi Vanka | Data Management & Analysis |
| Ankit Raj | Testing & Integration |
| Chanakya Borah | User Interaction & Menu Design |
| Vishnu | Task Management & Documentation |

## Learning Outcomes

This project demonstrates the practical application of:

- Computational thinking and problem decomposition.
- Modular programming and function-based design.
- Conditional statements and loops.
- Input validation and error handling.
- CSV file handling and persistent data storage.
- Searching, sorting and data processing.
- Basic statistical analysis and data interpretation.
- Designing structured command-line interfaces.

## Future Improvements

Potential extensions include:

- Secure administrator authentication.
- Complaint filtering by date and category.
- Improved reporting and data visualisation.
- A graphical or web-based interface.
- Automated notifications for complaint status changes.

---

**Project:** Smart Hostel Complaint Tracker  
**Platform:** Python CLI  
**Storage:** CSV  
**Project Type:** Collaborative University Project
