# issue.py — reading a newsletter issue file.


def read_issue(path: str) -> str:
    with open(path, encoding="utf-8") as issue_file:
        text: str = issue_file.read()
    return text
