# checks.py — checking an issue's text against the rules in docs/email-rules.md.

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
