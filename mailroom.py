# mailroom.py — the real logic. checks.py tests these functions.
#
# Column positions in data/subscribers.csv (counting from 0):
#   0 first_name, 1 last_name, 2 email, 3 group, 4 joined_on, 5 consent
EMAIL_COLUMN: int = 2
GROUP_COLUMN: int = 3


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
