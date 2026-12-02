from smart_complaint_manager import initialize_csv, register_complaint
from admin import (
    admin_login, view_all_complaints, search_complaint,
    update_complaint_status, sort_complaints_by_priority,
    generate_complaint_report,
)
from analytics import generate_analytics
from ui import header, section, menu_item, rule, get_choice, confirm, message, pause_screen


def display_menu():
    header('SMART HOSTEL COMPLAINT TRACKER', 'HOSTEL SERVICES  /  STUDENT SUPPORT')
    section('Home')
    menu_item('1', 'Register a complaint', 'Student services')
    menu_item('2', 'Administrator login', 'Staff access')
    menu_item('3', 'Exit application')
    rule()


def admin_menu():
    if not admin_login():
        pause_screen()
        return

    actions = {
        '1': view_all_complaints, '2': search_complaint,
        '3': update_complaint_status, '4': sort_complaints_by_priority,
        '5': generate_analytics, '6': generate_complaint_report,
    }
    while True:
        header('ADMIN DASHBOARD', 'HOME / ADMIN  |  Signed in')
        section('Complaint management')
        menu_item('1', 'View all complaints')
        menu_item('2', 'Search by complaint ID')
        menu_item('3', 'Update complaint status')
        menu_item('4', 'Sort complaints by priority')
        section('Insights & reporting')
        menu_item('5', 'View complaint analytics')
        menu_item('6', 'Generate CSV report')
        section('Account')
        menu_item('7', 'Logout and return home')
        rule()
        choice = get_choice([*actions, '7'])
        if choice == '7':
            message('Logged out successfully.', 'SUCCESS')
            return
        actions[choice]()
        pause_screen()


def main():
    if not initialize_csv():
        message("Please fix complaints.csv headers or restore a backup before continuing.", "ERROR")
        return
    while True:
        display_menu()
        choice = get_choice(['1', '2', '3'])
        if choice == '1':
            register_complaint()
            pause_screen()
        elif choice == '2':
            admin_menu()
        elif confirm('Exit the application?'):
            message('Thank you for using Smart Hostel Complaint Tracker.')
            break


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nSession ended.')
