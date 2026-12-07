# checks.py — tests written BEFORE the code they test.
# The functions live in mailroom.py. Their signatures are the contract:
#
#   read_subscribers(path: str) -> str
#       Reads the whole subscriber file and gives it back as one piece of text.
#
#   count_emails(text: str) -> int
#       How many subscriber emails are in the text (the header row is not a subscriber).
#
#   count_group(text: str, group: str) -> int
#       How many subscriber rows belong to the given group, e.g. "daily-drinkers".
#
#   subscriber_report(text: str) -> str
#       The text the program prints: the subscriber total, then one line per group.
#
#   run_command(words: list[str]) -> str
#       Decides what to print from the words typed on the command line (argv).
#       words[0] is the file name; words[1], if there is one, is the command.

# Bring the functions over from mailroom.py so the tests below can call them.
from mailroom import read_subscribers, count_emails, count_group, subscriber_report, run_command


# --- tests ---
subscriber_path: str = "data/subscribers.csv"
subscriber_text: str = read_subscribers(subscriber_path)

# Test 1: reading the file gives us text (a str), not a list or a number.
assert type(subscriber_text) == str

# Test 2: the file holds 24 subscribers, so 24 emails.
assert count_emails(subscriber_text) == 24

# Test 3: 8 of those subscribers are in the "daily-drinkers" group.
assert count_group(subscriber_text, "daily-drinkers") == 8

# Test 4: the report says "24 subscribers", then each group's count on its own line.
# "\n" starts a new line. Written by hand from the data file, not copied from the code.
expected_report: str = "24 subscribers\ndaily-drinkers: 8\ngift-buyers: 8\ntea-curious: 8"
assert subscriber_report(subscriber_text) == expected_report

# Test 5: no command typed (only the file name in the list) prints how to use Mailroom.
assert run_command(["mailroom.py"]) == "Usage: uv run mailroom.py subscribers"

# Test 6: the "subscribers" command prints the same report as test 4.
assert run_command(["mailroom.py", "subscribers"]) == expected_report

# Test 7: an unknown command repeats the typed word, so the user can spot their typo.
assert run_command(["mailroom.py", "subcribers"]) == "Unknown command: subcribers"

print("All 7 tests passed.")
