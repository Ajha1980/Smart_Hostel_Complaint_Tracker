import textwrap

WIDTH = 68


def rule(char='-'):
    print(char * WIDTH)


def header(title, subtitle=''):
    print()
    rule('=')
    print(title.center(WIDTH))
    if subtitle:
        print(subtitle.center(WIDTH))
    rule('=')


def section(title):
    print('\n  ' + title.upper())
    rule()


def menu_item(key, label, detail=''):
    print(f'  [{key}] {label}' + (f'  -  {detail}' if detail else ''))


def show_options(options):
    for key, label in options.items():
        menu_item(key, label)


def message(text, kind='INFO'):
    print(f'\n  [{kind}] {text}')


def prompt(label):
    return input('  ' + label + ': ').strip()


def get_choice(options, label='Select an option'):
    while True:
        choice = prompt(label)
        if choice in options:
            return choice
        message('Choose one of: ' + ', '.join(options), 'ERROR')


def confirm(question):
    return get_choice({'y': True, 'n': False}, question + ' [y/n]') == 'y'


def pause_screen():
    input('\n  Press Enter to return to the menu...')


def details(fields):
    rule()
    for label, value in fields:
        lines = textwrap.wrap(str(value), width=48) or ['']
        print(f'  {label:<13}: {lines[0]}')
        for line in lines[1:]:
            print(' ' * 17 + line)
    rule()


def complaint_details(complaint):
    details([(label, complaint.get(key) or '') for label, key in [
        ('ID', 'Complaint_ID'),
        ('Student', 'Student_Name'),
        ('Enrollment ID', 'Enrollment_ID'),
        ('Room', 'Room_No'),
        ('Category', 'Category'),
        ('Description', 'Description'),
        ('Priority', 'Priority'),
        ('Status', 'Status')
    ]])


def complaint_table(complaints):
    columns = [
        ('ID', 'Complaint_ID', 7),
        ('Student', 'Student_Name', 13),
        ('Room', 'Room_No', 10),
        ('Category', 'Category', 12),
        ('Priority', 'Priority', 8),
        ('Status', 'Status', 11)
    ]

    line = '+'.join('-' * w for _, _, w in columns)

    print(line)
    print('|'.join(label.ljust(w) for label, _, w in columns))
    print(line)

    for record in complaints:
        cells = [
            textwrap.wrap(str(record.get(key) or ''), w) or ['']
            for _, key, w in columns
        ]

        for i in range(max(map(len, cells))):
            values = []

            for j, (_, key, width) in enumerate(columns):
                value = cells[j][i] if i < len(cells[j]) else ''
                values.append(value.ljust(width))

            print('|'.join(values))

        enrollment_id = record.get('Enrollment_ID') or 'N/A'
        print('  Enrollment ID: ' + enrollment_id)
        for line_part in textwrap.wrap(
            'Details: ' + (record.get('Description') or ''), WIDTH - 2
        ):
            print('  ' + line_part)

        print(line)

    print(f'  {len(complaints)} complaint(s) displayed.')


def distribution(title, counts, total):
    section(title)

    for label, count in counts.items():
        share = count / total if total else 0
        filled = round(share * 20)
        bar = '#' * filled + '.' * (20 - filled)

        print(f'  {label:<16} {bar} {count:>3} ({share:>6.1%})')