# test_mailroom.py — tests written BEFORE the code they test, run with `uv run pytest`.
# pytest finds every function whose name starts with `test_` and runs it.
# Each test checks one behavior, and its name says which one.
#
# The functions and classes live in src/mailroom/. Their signatures are the contract:
#
#   Subscriber (a dataclass)
#       One subscriber: first_name, last_name, email, group, joined_on (a date), consent.
#
#   Issue(text: str) (a class)
#       One newsletter issue: subject, preview, body, links.
#       subject and preview are None when their line is missing, "" when it is empty.
#       personalize(first_name: str) -> Issue gives back a new issue with the name filled in.
#
#   read_subscribers(path: str) -> list[Subscriber]
#       Reads the whole subscriber file and gives back one Subscriber per row (no header).
#
#   count_emails(subscribers: list[Subscriber]) -> int
#       How many of the subscribers have an email.
#
#   count_group(subscribers: list[Subscriber], group: str) -> int
#       How many subscribers belong to the given group, e.g. "daily-drinkers".
#
#   subscriber_report(subscribers: list[Subscriber]) -> str
#       The text the program prints: the subscriber total, then one line per group.
#
#   count_joined_since(subscribers: list[Subscriber], run_date: date, days: int) -> int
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
#
#   check_subject(issue: Issue) -> list[str]
#       The problems with an issue's first line, `Subject: ...` (docs/email-rules.md, rule 1).
#       An empty list means the subject is fine. The 50-character limit counts the
#       subject itself, not the word "Subject:" in front of it.
#
#   read_issue(path: str) -> Issue
#       Reads a whole issue file and gives it back as an Issue.
#
#   check_issue(issue: Issue) -> list[str]
#       Every problem with a whole issue against docs/email-rules.md, one text per problem.
#       An empty list means the issue follows every rule.

from datetime import date
from mailroom.subscribers import (
    Subscriber,
    read_subscribers,
    count_emails,
    count_group,
    subscriber_report,
    count_joined_since,
    next_send,
)
from mailroom.commands import run_command
from mailroom.checks import check_subject, check_issue
from mailroom.issue import Issue, read_issue

# The path is relative, so run pytest from the project folder.
subscriber_path: str = "data/subscribers.csv"
all_subscribers: list[Subscriber] = read_subscribers(subscriber_path)

# A fixed "today" for the command tests, so they give the same answer on every day we run them.
fixed_today: date = date(2026, 12, 7)

# A "today" far in the future, to prove --run-date wins over today.
far_future: date = date(2030, 1, 1)

# Written by hand from the data file, not copied from the code. "\n" starts a new line.
expected_report: str = "24 subscribers\ndaily-drinkers: 8\ngift-buyers: 8\ntea-curious: 8"


# --- reading and counting ---

def test_reading_the_file_gives_subscriber_objects() -> None:
    # Subscriber objects, not raw text or raw rows.
    assert type(all_subscribers[0]) == Subscriber


def test_counts_24_subscriber_emails() -> None:
    assert count_emails(all_subscribers) == 24


def test_counts_8_daily_drinkers() -> None:
    assert count_group(all_subscribers, "daily-drinkers") == 8


def test_report_lists_total_then_each_group_count() -> None:
    assert subscriber_report(all_subscribers) == expected_report


# --- commands ---

def test_no_command_prints_usage() -> None:
    # Only the file name in the list.
    assert run_command(["mailroom.py"], fixed_today) == "Usage: uv run mailroom.py subscribers"


def test_subscribers_command_prints_the_report() -> None:
    assert run_command(["mailroom.py", "subscribers"], fixed_today) == expected_report


def test_unknown_command_repeats_the_typed_word() -> None:
    # Repeating it lets the user spot their typo.
    assert run_command(["mailroom.py", "subcribers"], fixed_today) == "Unknown command: subcribers"


# --- dates ---

def test_counts_7_joined_in_the_30_days_before_2026_11_20() -> None:
    # Counted by hand: 7 subscribers joined from 2026-10-21 to 2026-11-20.
    assert count_joined_since(all_subscribers, date(2026, 11, 20), 30) == 7


def test_join_on_the_first_day_of_the_window_counts() -> None:
    # 2026-11-20 minus 30 days is 2026-10-21.
    amara: Subscriber = Subscriber(
        "Amara", "Diallo", "amara@example.com", "tea-curious", date(2026, 10, 21), "waitlist form"
    )
    assert count_joined_since([amara], date(2026, 11, 20), 30) == 1


def test_join_one_day_before_the_window_does_not_count() -> None:
    hiroshi: Subscriber = Subscriber(
        "Hiroshi", "Tanaka", "hiroshi@example.com", "daily-drinkers", date(2026, 10, 20), "waitlist form"
    )
    assert count_joined_since([hiroshi], date(2026, 11, 20), 30) == 0


def test_next_send_is_first_monday_of_next_month() -> None:
    # From November, the next month is December; its first Monday is the 7th.
    assert next_send(date(2026, 11, 20)) == date(2026, 12, 7)


def test_next_send_from_december_moves_into_next_year() -> None:
    assert next_send(date(2026, 12, 7)) == date(2027, 1, 4)


def test_next_send_keeps_a_first_day_that_is_already_monday() -> None:
    # 2027-02-01 is already a Monday, so the loop must not step past it.
    assert next_send(date(2027, 1, 15)) == date(2027, 2, 1)


# --- date commands ---

def test_since_days_with_run_date_prints_the_count() -> None:
    words: list[str] = ["mailroom.py", "subscribers", "--since-days", "30", "--run-date", "2026-11-20"]
    assert run_command(words, far_future) == "7"


def test_since_days_without_run_date_uses_today() -> None:
    assert run_command(["mailroom.py", "subscribers", "--since-days", "30"], date(2026, 11, 20)) == "7"


def test_next_send_command_with_run_date_prints_the_date() -> None:
    assert run_command(["mailroom.py", "next-send", "--run-date", "2026-11-20"], far_future) == "2026-12-07"


def test_next_send_command_without_run_date_uses_today() -> None:
    assert run_command(["mailroom.py", "next-send"], fixed_today) == "2027-01-04"


# --- issue subject (docs/email-rules.md, rule 1) ---
# The learner chose every case and every answer below. Never change an answer to make a test pass.

preview_line: str = "\nPreview: Your monthly tea box, chosen by our blenders."


def test_subject_that_fits_has_no_problems() -> None:
    assert check_subject(Issue("Subject: The Steep Club opens Monday" + preview_line)) == []


def test_subject_of_exactly_50_characters_has_no_problems() -> None:
    # 50 characters (the learner's count, agreed by `wc -c`): the limit itself is allowed.
    assert check_subject(Issue("Subject: Your Steep Club box ships on Monday with new teas." + preview_line)) == []


def test_subject_of_51_characters_is_too_long() -> None:
    assert check_subject(Issue("Subject: Your Steep Club box ships on Monday with fresh teas" + preview_line)) == ["Subject is too long"]


def test_subject_length_counts_like_len_so_an_emoji_with_skin_tone_counts_as_2() -> None:
    # The learner decided rule 1's 50 characters means what len() counts (code points).
    # A reader sees 50 characters here, but 👍🏽 is 2 code points (👍 + skin tone 🏽),
    # so len() counts 51 (agreed by `wc -m` with a UTF-8 locale). Counting what a reader
    # sees would allow this subject; this test proves the check uses len().
    assert check_subject(Issue("Subject: 👍🏽 Your Steep Club box ships Monday, with new teas." + preview_line)) == ["Subject is too long"]


def test_empty_subject_is_reported_as_empty() -> None:
    assert check_subject(Issue("Subject:" + preview_line)) == ["Subject is empty"]


def test_subject_of_only_spaces_is_reported_as_empty() -> None:
    assert check_subject(Issue("Subject:     " + preview_line)) == ["Subject is empty"]


def test_issue_without_a_subject_line_is_reported_as_missing() -> None:
    assert check_subject(Issue("Preview: Your monthly tea box, chosen by our blenders.")) == ["Subject is missing"]


# --- whole issue (docs/email-rules.md, rules 1 to 5) ---
# The learner chose every case and how many problems each has. Never change an answer to make a test pass.
# Each test glues these pieces together, swapping out the one piece it is about.

good_top: str = "Subject: The Steep Club opens Monday\nPreview: Your monthly tea box, chosen by our blenders.\n\n"
good_greeting: str = "Hi {{first_name}},\n\n"
no_name_greeting: str = "Hi there,\n\n"
good_link: str = "[Join The Steep Club](https://kettlebird.example/steep-club)\n\n"
sign_off: str = "Steep well,\nThe Kettlebird Tea team\n\n"
good_footer: str = (
    "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    "Kettlebird Tea, {{company_address}} · Unsubscribe: {{unsubscribe_url}}\n"
)


def test_issue_01_has_no_problems() -> None:
    issue: Issue = read_issue("issues/issue-01.md")
    assert check_issue(issue) == []


def test_preview_of_91_characters_is_one_problem() -> None:
    # 91 characters after "Preview: " (counted with `wc -m`); the limit is 90.
    top: str = (
        "Subject: The Steep Club opens Monday\n"
        "Preview: Your monthly tea box, chosen by our blenders. Founding members get their first box free now\n\n"
    )
    issue: Issue = Issue(top + good_greeting + good_link + sign_off + good_footer)
    assert check_issue(issue) == ["Preview is too long"]


def test_no_first_name_in_the_body_is_one_problem() -> None:
    issue: Issue = Issue(good_top + no_name_greeting + good_link + sign_off + good_footer)
    assert check_issue(issue) == ["Greeting with {{first_name}} is missing"]


def test_two_links_is_one_problem_even_when_one_is_http() -> None:
    second_link: str = "[Read our blog](http://kettlebird.example/blog)\n\n"
    issue: Issue = Issue(good_top + good_greeting + good_link + second_link + sign_off + good_footer)
    assert check_issue(issue) == ["More than one link"]


def test_no_footer_and_no_greeting_is_two_problems() -> None:
    issue: Issue = Issue(good_top + no_name_greeting + good_link + sign_off)
    assert check_issue(issue) == ["Greeting with {{first_name}} is missing", "Footer is missing"]


def test_first_name_only_in_the_subject_is_not_a_greeting() -> None:
    # The learner's decision: {{first_name}} only counts after the Preview line.
    top: str = (
        "Subject: {{first_name}}, the Steep Club opens\n"
        "Preview: Your monthly tea box, chosen by our blenders.\n\n"
    )
    issue: Issue = Issue(top + no_name_greeting + good_link + sign_off + good_footer)
    assert check_issue(issue) == ["Greeting with {{first_name}} is missing"]


# --- the Issue object ---
# The learner chose these cases and answers. Never change an answer to make a test pass.

def test_issue_01_has_one_link() -> None:
    issue: Issue = read_issue("issues/issue-01.md")
    assert issue.links == ["https://kettlebird.example/steep-club"]


def test_personalize_puts_the_name_where_first_name_was() -> None:
    issue: Issue = read_issue("issues/issue-01.md").personalize("Ayesha")
    assert "Hi Ayesha," in issue.body and "{{first_name}}" not in issue.body


def test_personalize_leaves_the_unsubscribe_url_as_it_is() -> None:
    issue: Issue = read_issue("issues/issue-01.md").personalize("Ayesha")
    assert "Unsubscribe: {{unsubscribe_url}}" in issue.body
