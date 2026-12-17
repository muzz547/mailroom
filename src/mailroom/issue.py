# issue.py — the Issue class, and reading a newsletter issue file into one.


def read_label(line: str, label: str) -> str | None:
    # Splitting "Subject: Hello" on "Subject:" gives ["", " Hello"]. The empty first
    # piece proves the line starts with the label. A line without it gives one piece.
    parts: list[str] = line.split(label)
    if len(parts) < 2 or parts[0] != "":
        # None means "no such line", which is not the same as "" (the line is there, but empty).
        return None
    # .strip() removes the space after the colon, and turns only spaces into "".
    return parts[1].strip()


def find_links(text: str) -> list[str]:
    # A link is written [Button text](https://...). Every link has "](http" in it, and so
    # does an http:// link, so both count. Each piece after the first starts just after
    # a "](http", so we put "http" back and stop at the closing ")".
    links: list[str] = []
    piece_index: int = 0
    for piece in text.split("](http"):
        if piece_index >= 1:
            links.append("http" + piece.split(")")[0])
        piece_index = piece_index + 1
    return links


class Issue:
    # One newsletter issue. Issue(text) takes the raw text apart once, here, so the rest
    # of Mailroom can ask for issue.subject or issue.links and never touch raw text.
    def __init__(self, text: str) -> None:
        # Rules 1 and 2 fix the places: the Subject is line 1 and the Preview is line 2.
        # Everything after those two lines is the body.
        subject: str | None = None
        preview: str | None = None
        body: str = ""
        line_index: int = 0
        for line in text.split("\n"):
            if line_index == 0:
                subject = read_label(line, "Subject:")
            elif line_index == 1:
                preview = read_label(line, "Preview:")
            else:
                body = body + line + "\n"
            line_index = line_index + 1
        self.text: str = text
        self.subject: str | None = subject
        self.preview: str | None = preview
        # .strip() removes the empty lines before and after the body.
        self.body: str = body.strip()
        self.links: list[str] = find_links(text)

    def personalize(self, first_name: str) -> Issue:
        # Gives back a NEW issue, so this one keeps its {{first_name}} for the next reader.
        # Only {{first_name}} is replaced; {{unsubscribe_url}} and the others stay.
        return Issue(self.text.replace("{{first_name}}", first_name))


def read_issue(path: str) -> Issue:
    with open(path, encoding="utf-8") as issue_file:
        text: str = issue_file.read()
    return Issue(text)
