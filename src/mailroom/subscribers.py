# subscribers.py — the Subscriber record, reading data/subscribers.csv into a list of them,
# counting them, and the send dates.
from dataclasses import dataclass
from datetime import date, timedelta

# Column positions in data/subscribers.csv (counting from 0). Only read_subscribers
# needs them; everything else uses names like subscriber.email.
FIRST_NAME_COLUMN: int = 0
LAST_NAME_COLUMN: int = 1
EMAIL_COLUMN: int = 2
GROUP_COLUMN: int = 3
JOINED_ON_COLUMN: int = 4
CONSENT_COLUMN: int = 5


# @dataclass writes the code that fills in these fields, so
# Subscriber("Ayesha", "Khan", ...) works without us writing it by hand.
@dataclass
class Subscriber:
    first_name: str
    last_name: str
    email: str
    group: str
    joined_on: date
    consent: str


def read_subscribers(path: str) -> list[Subscriber]:
    # 'with' closes the file automatically when the block ends,
    # so we never leave it open by mistake.
    with open(path, encoding="utf-8") as subscriber_file:
        text: str = subscriber_file.read()
    subscribers: list[Subscriber] = []
    # .strip() removes the empty line at the very end of the file,
    # so .split("\n") doesn't give us a blank last row.
    for line in text.strip().split("\n"):
        fields: list[str] = line.strip().split(",")
        # The header's joined_on column holds the word "joined_on", which is not a date,
        # so we skip the header before turning the text into a date (it would be a ValueError).
        if fields[JOINED_ON_COLUMN] != "joined_on":
            subscriber: Subscriber = Subscriber(
                first_name=fields[FIRST_NAME_COLUMN],
                last_name=fields[LAST_NAME_COLUMN],
                email=fields[EMAIL_COLUMN],
                group=fields[GROUP_COLUMN],
                joined_on=date.fromisoformat(fields[JOINED_ON_COLUMN]),
                consent=fields[CONSENT_COLUMN],
            )
            subscribers.append(subscriber)
    return subscribers


def count_emails(subscribers: list[Subscriber]) -> int:
    email_count: int = 0
    for subscriber in subscribers:
        # A subscriber with an empty email is not counted here.
        if "@" in subscriber.email:
            email_count = email_count + 1
    return email_count


def count_group(subscribers: list[Subscriber], group: str) -> int:
    group_count: int = 0
    for subscriber in subscribers:
        if subscriber.group == group:
            group_count = group_count + 1
    return group_count


def subscriber_report(subscribers: list[Subscriber]) -> str:
    # The groups are listed by hand, in alphabetical order, so the report's order
    # never changes. A new group in the file will NOT appear until it is added here.
    groups: list[str] = ["daily-drinkers", "gift-buyers", "tea-curious"]
    # str() turns the int count into text so it can be joined with "+".
    report: str = str(count_emails(subscribers)) + " subscribers"
    for group in groups:
        report = report + "\n" + group + ": " + str(count_group(subscribers, group))
    return report


def count_joined_since(subscribers: list[Subscriber], run_date: date, days: int) -> int:
    # The run date is passed in, never read here, so a test can pick any date it likes.
    window_start: date = run_date - timedelta(days=days)
    joined_count: int = 0
    for subscriber in subscribers:
        # Both edges count: the first day of the window and the run date itself.
        # The second half stops anyone who joined after the run date being counted.
        if subscriber.joined_on >= window_start and subscriber.joined_on <= run_date:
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
