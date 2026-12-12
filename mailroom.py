# mailroom.py — the real logic. checks.py tests these functions.
# It can also be run as a command: uv run mailroom.py subscribers
from sys import argv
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


def choose_run_date(words: list[str], position: int, today: date) -> date:
    # "--run-date 2026-11-20" may be typed at this position. If it isn't, use today.
    # We check the length first, so a missing word never causes an IndexError.
    if len(words) > position + 1 and words[position] == "--run-date":
        return date.fromisoformat(words[position + 1])
    else:
        return today


def run_command(words: list[str], today: date) -> str:
    # words[0] is always the file name, so a list of one item means no command was typed.
    # We count the items instead of comparing the file name, because the file name
    # changes with how it was typed (e.g. "./mailroom.py").
    if len(words) == 1:
        return "Usage: uv run mailroom.py subscribers"
    elif words[1] == "subscribers":
        subscriber_text: str = read_subscribers("data/subscribers.csv")
        # "subscribers --since-days 30" puts the number at position 3,
        # and an optional "--run-date" after it, at position 4.
        if len(words) >= 4 and words[2] == "--since-days":
            # argv words are always text, so "30" must become the number 30.
            days: int = int(words[3])
            since_run_date: date = choose_run_date(words, 4, today)
            return str(count_joined_since(subscriber_text, since_run_date, days))
        else:
            return subscriber_report(subscriber_text)
    elif words[1] == "next-send":
        # "next-send" may be followed by "--run-date" at position 2.
        send_run_date: date = choose_run_date(words, 2, today)
        # str() of a date gives the same YYYY-MM-DD text that print() showed.
        return str(next_send(send_run_date))
    else:
        return "Unknown command: " + words[1]


# docs/email-rules.md, rule 1: the subject may be 50 characters or fewer.
SUBJECT_LIMIT: int = 50


def check_subject(issue_text: str) -> list[str]:
    # Rule 1 says an issue must START with the Subject line, so only the first line counts.
    first_line: str = issue_text.split("\n")[0]
    # Splitting "Subject: Hello" on "Subject:" gives ["", " Hello"]. The empty first
    # piece proves the line starts with "Subject:". A line without it gives one piece.
    parts: list[str] = first_line.split("Subject:")
    if len(parts) < 2 or parts[0] != "":
        return ["Subject is missing"]
    # .strip() removes the space after the colon, and turns a subject of only spaces into "".
    subject: str = parts[1].strip()
    if subject == "":
        return ["Subject is empty"]
    # len() of a str is how many characters it has.
    elif len(subject) > SUBJECT_LIMIT:
        return ["Subject is too long"]
    else:
        return []


# docs/email-rules.md, rule 2: the preview may be 90 characters or fewer.
PREVIEW_LIMIT: int = 90


def read_issue(path: str) -> str:
    with open(path, encoding="utf-8") as issue_file:
        text: str = issue_file.read()
    return text


def check_preview(issue_text: str) -> list[str]:
    lines: list[str] = issue_text.split("\n")
    # Rule 2 says the Preview line comes right after the Subject line, so only line 2
    # (index 1) counts. A one-line issue has no index 1: check the length first.
    if len(lines) < 2:
        return ["Preview is missing"]
    # The same "split on the label" trick as check_subject: an empty first piece
    # proves the line starts with "Preview:".
    parts: list[str] = lines[1].split("Preview:")
    if len(parts) < 2 or parts[0] != "":
        return ["Preview is missing"]
    preview: str = parts[1].strip()
    if preview == "":
        return ["Preview is empty"]
    elif len(preview) > PREVIEW_LIMIT:
        return ["Preview is too long"]
    else:
        return []


def check_greeting(issue_text: str) -> list[str]:
    # The learner's decision: {{first_name}} only counts after the Preview line, so the
    # Subject (index 0) and the Preview (index 1) are skipped.
    lines: list[str] = issue_text.split("\n")
    line_index: int = 0
    found_name: bool = False
    for line in lines:
        if line_index >= 2 and "{{first_name}}" in line:
            found_name = True
        line_index = line_index + 1
    if found_name:
        return []
    else:
        return ["Greeting with {{first_name}} is missing"]


def check_link(issue_text: str) -> list[str]:
    # A link is written [Button text](https://...). Every link has "](http" in it,
    # and so does an http:// link, so both count. Splitting on it gives one more
    # piece than there are links.
    link_count: int = len(issue_text.split("](http")) - 1
    if link_count > 1:
        return ["More than one link"]
    else:
        return []


def check_footer(issue_text: str) -> list[str]:
    # .strip() removes the empty line at the very end, so the last two items
    # are the last two lines that have text on them.
    lines: list[str] = issue_text.strip().split("\n")
    if len(lines) < 2:
        return ["Footer is missing"]
    second_last_line: str = lines[len(lines) - 2]
    last_line: str = lines[len(lines) - 1]
    because_parts: list[str] = second_last_line.split("You're getting this because")
    starts_with_because: bool = len(because_parts) >= 2 and because_parts[0] == ""
    has_unsubscribe: bool = "Unsubscribe: {{unsubscribe_url}}" in last_line
    if starts_with_because and has_unsubscribe:
        return []
    else:
        # The footer is one rule, so a footer with either line wrong is one problem.
        return ["Footer is missing"]


def check_issue(issue_text: str) -> list[str]:
    # The checks run in the order of the rules, so the problems are listed in that order.
    # "+" between two lists makes one list holding the items of both.
    problems: list[str] = check_subject(issue_text)
    problems = problems + check_preview(issue_text)
    problems = problems + check_greeting(issue_text)
    problems = problems + check_link(issue_text)
    problems = problems + check_footer(issue_text)
    return problems


# Only when this file is the one being run (not imported by checks.py or main.py):
# read the typed words and print the answer. This is the ONLY place that reads
# today's date (AGENTS.md rule); everything above has it passed in.
if __name__ == "__main__":
    print(run_command(argv, date.today()))
