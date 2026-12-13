# subscribers.py — reading data/subscribers.csv, counting subscribers, and the send dates.
from datetime import date, timedelta

# Column positions in data/subscribers.csv (counting from 0):
#   0 first_name, 1 last_name, 2 email, 3 group, 4 joined_on, 5 consent
EMAIL_COLUMN: int = 2
GROUP_COLUMN: int = 3
JOINED_ON_COLUMN: int = 4


def read_subscribers(path: str) -> str:
    # 'with' closes the file automatically when the block ends,
    # so we never leave it open by mistake.
    with open(path, encoding="utf-8") as subscriber_file:
        text: str = subscriber_file.read()
    return text


def count_emails(text: str) -> int:
    # .strip() removes the empty line at the very end of the file,
    # so .split("\n") doesn't give us a blank last row.
    lines: list[str] = text.strip().split("\n")
    email_count: int = 0
    for line in lines:
        fields: list[str] = line.strip().split(",")
        # The header row's email column holds the word "email", which has no "@",
        # so this check skips the header without needing a special case.
        if "@" in fields[EMAIL_COLUMN]:
            email_count = email_count + 1
    return email_count


def count_group(text: str, group: str) -> int:
    lines: list[str] = text.strip().split("\n")
    group_count: int = 0
    for line in lines:
        fields: list[str] = line.strip().split(",")
        # The header's group column holds the word "group", so it never matches
        # a real group name like "daily-drinkers".
        if fields[GROUP_COLUMN] == group:
            group_count = group_count + 1
    return group_count


def subscriber_report(text: str) -> str:
    # The groups are listed by hand, in alphabetical order, so the report's order
    # never changes. A new group in the file will NOT appear until it is added here.
    groups: list[str] = ["daily-drinkers", "gift-buyers", "tea-curious"]
    # str() turns the int count into text so it can be joined with "+".
    report: str = str(count_emails(text)) + " subscribers"
    for group in groups:
        report = report + "\n" + group + ": " + str(count_group(text, group))
    return report


def count_joined_since(text: str, run_date: date, days: int) -> int:
    # The run date is passed in, never read here, so a test can pick any date it likes.
    window_start: date = run_date - timedelta(days=days)
    lines: list[str] = text.strip().split("\n")
    joined_count: int = 0
    for line in lines:
        fields: list[str] = line.strip().split(",")
        # The header's joined_on column holds the word "joined_on", which is not a date,
        # so we skip it before turning the text into a date (it would be a ValueError).
        if fields[JOINED_ON_COLUMN] != "joined_on":
            joined_on: date = date.fromisoformat(fields[JOINED_ON_COLUMN])
            # Both edges count: the first day of the window and the run date itself.
            # The second half stops anyone who joined after the run date being counted.
            if joined_on >= window_start and joined_on <= run_date:
                joined_count = joined_count + 1
    return joined_count


def next_send(run_date: date) -> date:
    # December's "next month" is January of the next year; adding 1 would give month 13.
    if run_date.month == 12:
        send_day: date = date(run_date.year + 1, 1, 1)
    else:
        send_day = date(run_date.year, run_date.month + 1, 1)
    # Step forward until we reach a Monday (weekday 0). If the 1st is already a Monday,
    # the loop never runs, so we don't skip past it.
    while send_day.weekday() != 0:
        send_day = send_day + timedelta(days=1)
    return send_day
