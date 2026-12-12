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
#   count_joined_since(text: str, run_date: date, days: int) -> int
#       How many subscribers joined in the last `days` days, counting back from run_date.
#       The window includes its first day (run_date minus days) and run_date itself.
#
#   next_send(run_date: date) -> date
#       The first Monday of the month after run_date's month.
#
#   run_command(words: list[str], today: date) -> str
#       Decides what to print from the words typed on the command line (argv).
#       words[0] is the file name; words[1], if there is one, is the command.
#       today is only used when no --run-date was typed. The function never reads
#       today's date itself, so the tests can hand it any date they like.

# Bring the functions over so the tests below can call them.
from datetime import date
from mailroom import (
    read_subscribers,
    count_emails,
    count_group,
    subscriber_report,
    count_joined_since,
    next_send,
    run_command,
)


# --- tests ---
subscriber_path: str = "data/subscribers.csv"
subscriber_text: str = read_subscribers(subscriber_path)

# A fixed "today" for the command tests, so they give the same answer on every day we run them.
fixed_today: date = date(2026, 12, 7)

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
assert run_command(["mailroom.py"], fixed_today) == "Usage: uv run mailroom.py subscribers"

# Test 6: the "subscribers" command prints the same report as test 4.
assert run_command(["mailroom.py", "subscribers"], fixed_today) == expected_report

# Test 7: an unknown command repeats the typed word, so the user can spot their typo.
assert run_command(["mailroom.py", "subcribers"], fixed_today) == "Unknown command: subcribers"

# --- dates ---
header: str = "first_name,last_name,email,group,joined_on,consent"

# Test 8: counted by hand: 7 subscribers joined from 2026-10-21 to 2026-11-20.
assert count_joined_since(subscriber_text, date(2026, 11, 20), 30) == 7

# Test 9: the first day of the window counts (2026-11-20 minus 30 days is 2026-10-21).
first_day_text: str = header + "\nAmara,Diallo,amara@example.com,tea-curious,2026-10-21,waitlist form"
assert count_joined_since(first_day_text, date(2026, 11, 20), 30) == 1

# Test 10: one day before the window does not count.
day_before_text: str = header + "\nHiroshi,Tanaka,hiroshi@example.com,daily-drinkers,2026-10-20,waitlist form"
assert count_joined_since(day_before_text, date(2026, 11, 20), 30) == 0

# Test 11: from November, the next month is December; its first Monday is the 7th.
assert next_send(date(2026, 11, 20)) == date(2026, 12, 7)

# Test 12: from December, the next month is January of the NEXT year.
assert next_send(date(2026, 12, 7)) == date(2027, 1, 4)

# Test 13: 2027-02-01 is already a Monday, so the loop must not step past it.
assert next_send(date(2027, 1, 15)) == date(2027, 2, 1)

# --- date commands ---
# Tests 14 and 16 pass a "today" far in the future, to prove --run-date wins over today.
far_future: date = date(2030, 1, 1)

# Test 14: --since-days with --run-date prints just the count.
assert run_command(["mailroom.py", "subscribers", "--since-days", "30", "--run-date", "2026-11-20"], far_future) == "7"

# Test 15: without --run-date, the count uses today.
assert run_command(["mailroom.py", "subscribers", "--since-days", "30"], date(2026, 11, 20)) == "7"

# Test 16: next-send with --run-date prints just the date.
assert run_command(["mailroom.py", "next-send", "--run-date", "2026-11-20"], far_future) == "2026-12-07"

# Test 17: without --run-date, next-send uses today.
assert run_command(["mailroom.py", "next-send"], fixed_today) == "2027-01-04"

print("All 17 tests passed.")
