# mailroom.py — the real logic. checks.py tests these functions.
# It can also be run as a command: uv run mailroom.py subscribers
from sys import argv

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


def run_command(words: list[str]) -> str:
    # words[0] is always the file name, so a list of one item means no command was typed.
    # We count the items instead of comparing the file name, because the file name
    # changes with how it was typed (e.g. "./mailroom.py").
    if len(words) == 1:
        return "Usage: uv run mailroom.py subscribers"
    elif words[1] == "subscribers":
        subscriber_text: str = read_subscribers("data/subscribers.csv")
        return subscriber_report(subscriber_text)
    else:
        return "Unknown command: " + words[1]


# Only when this file is the one being run (not imported by checks.py or main.py):
# read the typed words and print the answer.
if __name__ == "__main__":
    print(run_command(argv))
