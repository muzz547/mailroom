# checks.py — checking an Issue against the rules in docs/email-rules.md.
from mailroom.issue import Issue

# docs/email-rules.md, rule 1: the subject may be 50 characters or fewer.
SUBJECT_LIMIT: int = 50


def check_subject(issue: Issue) -> list[str]:
    # None means there is no Subject line; "" means the line is there, but empty.
    if issue.subject is None:
        return ["Subject is missing"]
    elif issue.subject == "":
        return ["Subject is empty"]
    # len() of a str is how many characters it has.
    elif len(issue.subject) > SUBJECT_LIMIT:
        return ["Subject is too long"]
    else:
        return []


# docs/email-rules.md, rule 2: the preview may be 90 characters or fewer.
PREVIEW_LIMIT: int = 90


def check_preview(issue: Issue) -> list[str]:
    if issue.preview is None:
        return ["Preview is missing"]
    elif issue.preview == "":
        return ["Preview is empty"]
    elif len(issue.preview) > PREVIEW_LIMIT:
        return ["Preview is too long"]
    else:
        return []


def check_greeting(issue: Issue) -> list[str]:
    # The learner's decision: {{first_name}} only counts after the Preview line,
    # and the body is exactly what comes after it.
    if "{{first_name}}" in issue.body:
        return []
    else:
        return ["Greeting with {{first_name}} is missing"]


def check_link(issue: Issue) -> list[str]:
    if len(issue.links) > 1:
        return ["More than one link"]
    else:
        return []


def check_footer(issue: Issue) -> list[str]:
    # The body has no empty lines at its end, so its last two lines must be the footer.
    lines: list[str] = issue.body.split("\n")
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


def check_issue(issue: Issue) -> list[str]:
    # The checks run in the order of the rules, so the problems are listed in that order.
    # "+" between two lists makes one list holding the items of both.
    problems: list[str] = check_subject(issue)
    problems = problems + check_preview(issue)
    problems = problems + check_greeting(issue)
    problems = problems + check_link(issue)
    problems = problems + check_footer(issue)
    return problems
