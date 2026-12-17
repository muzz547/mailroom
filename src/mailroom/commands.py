# commands.py — the command line: uv run mailroom subscribers
# This is the only module that prints.
from sys import argv
from datetime import date
from mailroom.subscribers import (
    Subscriber,
    read_subscribers,
    subscriber_report,
    count_joined_since,
    next_send,
)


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
        subscribers: list[Subscriber] = read_subscribers("data/subscribers.csv")
        # "subscribers --since-days 30" puts the number at position 3,
        # and an optional "--run-date" after it, at position 4.
        if len(words) >= 4 and words[2] == "--since-days":
            # argv words are always text, so "30" must become the number 30.
            days: int = int(words[3])
            since_run_date: date = choose_run_date(words, 4, today)
            return str(count_joined_since(subscribers, since_run_date, days))
        else:
            return subscriber_report(subscribers)
    elif words[1] == "next-send":
        # "next-send" may be followed by "--run-date" at position 2.
        send_run_date: date = choose_run_date(words, 2, today)
        # str() of a date gives the same YYYY-MM-DD text that print() showed.
        return str(next_send(send_run_date))
    else:
        return "Unknown command: " + words[1]


# `uv run mailroom` calls this function (see [project.scripts] in pyproject.toml).
# It reads the typed words and prints the answer. This is the ONLY place that reads
# today's date (AGENTS.md rule); everything above has it passed in.
def main() -> None:
    print(run_command(argv, date.today()))
