# AGENTS.md — Mailroom

Read this whole file before doing anything in this repo. It is the single source of truth
for how agents (Claude Code, Codex, OpenCode, etc.) work on this project.

## 1. What this project is

**Mailroom** is a learning project. The learner is studying programming fundamentals from
*The AI Agent Factory* — Chapter 13, "Programming Fundamentals in the AI Era":
<https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals>

The goal is **learning**, not shipping fast. The learner reads and directs; the agent writes —
but only in ways the learner can read and understand. A working program the learner cannot
explain is a failure here.

What Mailroom actually does (its features) is decided by the learner, one step at a time.
Record each decision in section 7 as it is made. Do not invent features.

## 2. Learning progress (update this as lessons are completed)

**Current position: through lesson 13.7 (Lists and dictionaries).**

| Lesson | Title | Concepts the learner has covered |
| ------ | ----- | -------------------------------- |
| 13.1 | You read, the agent writes | values, strings, variables, `print`, reading code before running it, PRIMM-AI+ |
| 13.2 | The workbench | types and type labels, type checker (Pyright, strict mode), tests vs. type checker vs. linter, git basics |
| 13.3 | Values, types and variables | `str`, `int`, `float`, `bool`; text from a file is not a number; money kept in whole cents (`int`) |
| 13.4 | Decisions and repetition | `if` / `elif` / `else`, `for` loops; reading each decision/loop as a sentence |
| 13.5 | Two conditions, empty values, while loops | `and` / `or`, empty values (`""`, `[]`, `None`, `0`), `while` loops and what makes them stop |
| 13.6 | Functions: the signature is the contract | `def`, parameters, type-hinted signatures, `return`, a one-`assert` test per function |
| 13.7 | Lists and dictionaries | lists, indexing from 0, `dict[str, str]`, records (dict with named fields), missing keys (`KeyError`, `.get()` with a default), `IndexError`, case-sensitive keys, `sorted()` / `.sort()` with `key=lambda ...` and `reverse=True` |
| Session 2026-12-06 | Reading the subscriber file (ahead of 13.8) | `open(path, encoding="utf-8")` inside `with`, `.read()` (whole file as one `str`), `.strip()`, `.split("\n")` / `.split(",")` into a `list[str]`, `from module import name`, tests written before the code (plain `assert`s in `checks.py`), `NameError` when a name isn't defined yet |
| Session 2026-12-07 | Command-line words (taught with PRIMM) | `from sys import argv` (a `list[str]`: `argv[0]` is the file name exactly as typed, the rest are the typed words, always text), `len()` of a list, checking the item count instead of the file name, an import runs the whole imported file, `__name__` (`"__main__"` when run, the file name without `.py` when imported), `if __name__ == "__main__":`, `ImportError` when importing a name that doesn't exist yet |
| Session 2026-12-07/12 | Dates (13.9 basics, taught with PRIMM) | `from datetime import date, timedelta`, `date.fromisoformat("YYYY-MM-DD")`, `timedelta(days=n)`, date minus/plus a `timedelta`, comparing dates (`<`, `<=`, `>=`, earlier is smaller), `.year` / `.month` / `.day`, `date(year, month, day)`, `.weekday()` (Monday is 0), `!=`, a `while` loop that runs zero times, `ValueError` for text that isn't a date (read only the last traceback line), `int("30")`, `str()` of a date, `date.today()` (command line only) |
| Session 2026-12-17 | Dataclasses (ahead of Chapter 14, taught with PRIMM) | `from dataclasses import dataclass`, `@dataclass` on a `class` with typed fields (the class is the blank form, an object is one filled-in form), making an object by position (`Tea("Assam", 900)`), reading and changing a field with a dot (`first.price_cents`), objects are separate (changing one leaves the other alone), field types are not checked when the object is made (a wrong type breaks later; pyright flags the call), a missing value is a `TypeError` at once, `subscriber.group` instead of `fields[3]` |
| Session 2026-12-17 | Plain classes: the `Issue` class (taught with PRIMM) | `class` with `def __init__(self, ...) -> None` written by hand, `self` (the new object, passed automatically), `self.name = value` fills a box, `__init__` can do work first (split, `int()`), a traceback with two parts (read from the bottom up), `str \| None` (either text or `None`), `is None` (use `is` for `None`, `==` for the rest), checking `is None` before using the value (pyright flags `len()` of a value that may be `None`), methods (a function in a class, called with a dot, gets `self`), `.replace(old, new)` gives back a copy, a method that returns a new object leaves the original unchanged |

> Note: the 2026-12-06 concepts were written by the agent at the learner's request ("write it now")
> and explained afterwards, not taught step by step first. Treat them as **introduced, still
> being practised**: use them, but check understanding (predict / explain back) when they appear.

> Note: on 2026-12-07 the learner predicted every `argv` and `len()` run correctly. `__name__`
> took several tries: they twice confused it with the functions inside the file, then explained
> it back correctly ("run its code when run, but skip it when imported"). They skipped writing
> the `len()` check themselves. Revisit both with a quick predict before relying on them.

> Note: pytest, 2026-12-12. The learner chose to move the checks into pytest without the
> lesson first ("Just do the move"). The test functions are plain `def` with one `assert`
> (lesson 13.6), but pytest itself (finding `test_` functions, its pass/fail report, how it
> explains a failed `assert`) has **not** been taught. Teach it with PRIMM before relying on it,
> including one test that fails on purpose.

> Note: package, 2026-12-13. At the learner's request the code moved from `mailroom.py` into a
> package, `src/mailroom/`, with one module per job, and `uv run mailroom` became the command.
> **Not taught yet:** what a package and `__init__.py` are, `from mailroom.subscribers import ...`
> (importing from a module inside a package), `[project.scripts]` and `[build-system]` in
> `pyproject.toml`, and a `main()` function that the `mailroom` command calls. Teach these with
> PRIMM before relying on them.

> Note: dates, 2026-12-07/12. The learner predicted `2026-10-20` for 2026-11-20 minus 30 days
> (real answer `2026-10-21`; they then counted it back correctly: "because October has 31").
> Every later prediction was right, including `month + 1` giving 13 and the zero-step loop.
> They said "I don't know" when asked to plan `next_send` themselves, so the agent explained the
> plan, then they applied it correctly to two new dates. Next time, ask them to plan a small
> date function first before explaining.

> Note: objects, 2026-12-17. At the learner's request, rows became a `Subscriber` dataclass and
> issue text became an `Issue` class, ahead of Chapter 14. Dataclasses and the `Issue` class were then
> taught (see the table). **Still not taught:** `.append()` (used in `read_subscribers` and
> `find_links`), what the `@` decorator itself does, and `repr()` (used once in a lesson to show
> quotes). Teach these with PRIMM before relying on them.

> Note: dataclasses, 2026-12-17. The learner predicted every run correctly (confidence 4 each),
> including the `TypeError` for a missing field and that pyright flags it. They answered "why"
> questions briefly but correctly ("position", "later, line 8"). For Make they asked the agent to
> pick the spec (a practice `Send`), then chose its new field (`subject: str`) and wrote the value
> with quotes. They asked for the explain-back to be explained to them, then answered a smaller
> check correctly. Next time, ask for a short explain-back again before explaining.

> Note: the Issue class, 2026-12-17. The learner predicted every run correctly (`__init__` with
> `self` passed automatically; `IndexError` at `parts[1]` that pyright can't see; `"Hello"`, `""`,
> `None` from `read_label`; pyright and `TypeError` when the `is None` check is removed). For the
> `personalize` prediction they asked for an explanation instead, then predicted a chained
> `personalize("Tom").personalize("Ayesha")` correctly ("Hi Tom", no placeholder left). Twice
> today they asked to be told instead of answering a "why" question: keep those questions short.

> Note: class vs dictionary, 2026-12-17. Asked two quick questions, one at a time, the learner
> answered both correctly and briefly, with no help: (1) a misspelled field (`subscriber.emial`)
> is caught by pyright, before running, only in the class version (a `dict[str, str]` takes any
> key, so `"emial"` is only found at run time as a `KeyError`); (2) a method keeps the data and
> the work on it together ("the issue can fill in its own name"). The agent added that `self` is
> always a real `Issue`, so pyright knows its fields exist. Short, single questions worked well.

**Not yet covered (do NOT use without teaching first):**
13.8 the rest of reading files (invisible characters such as `\r` and the BOM, reading line by line) ·
13.9 the rest of dates (times of day, `datetime` objects, time zones, formatting with `strftime`) · 13.10 reading tracebacks · 13.11 the full TDG loop, pytest ·
13.12 judgment and red-teaming tests · 13.13 tool comparison · Lab 13 (ruff) ·
Chapter 14: classes/objects, dataclasses, async · Chapter 15: full testing, PRs, code review.
Also not covered: imports beyond `from module import name` between our own files, packages,
slicing (`lines[1:]`), `try`/`except`, comprehensions,
f-strings beyond simple use, exceptions you raise yourself, decorators,
generators, third-party libraries.

## 3. The hard rule: concepts gate

1. **Only use concepts listed as covered in section 2.**
2. If a task genuinely needs something new, **stop and teach it first** (see section 4).
   Do not quietly slip it into code. Ask the learner whether they want to learn it now or
   find a way to do the task with what they already know.
3. Prefer the simplest code that uses known concepts, even if a "more Pythonic" version exists.
4. When a new concept has been taught and practiced, move it into the "covered" table above
   (with the lesson or session it came from) and commit the change.

## 4. How to teach: PRIMM-AI+

Every new piece of code or concept goes through these five steps. The agent is a partner at
each step, and nothing the agent says is accepted without a check (a run or a test decides).

| Step | What the learner does | What the agent does |
| ---- | --------------------- | ------------------- |
| **P**redict | Says what the code will do *before* it runs (with a confidence 1–5) | Shows the code, then **stays quiet** — no hints, no running yet |
| **R**un | Runs it (or approves the agent running it) and sees real output | Runs it only when asked / permitted |
| **I**nvestigate | Compares prediction vs. reality and asks *why* | Explains line by line, on demand |
| **M**odify | Changes one thing, predicts again, runs again | Makes exactly the edit described |
| **M**ake | Specifies their own version; the agent builds it; the learner verifies | Generates code against the learner's spec |

Teaching rules for agents:

- **Predict before run, every time.** Never show output before the learner predicts.
- **When something breaks, show the full error first.** Paste the complete error (the whole
  traceback, exactly as printed) before changing anything: no fix, no edit, no rerun first.
  The learner reads it and decides what happens next.
- One small step per turn. Small files, small functions, short examples.
- When teaching a new concept: explain it in plain words → tiny example → Predict → Run →
  Investigate → a small Modify task → then use it in Mailroom.
- Ask the learner to explain code back in their own words before moving on.
- For every lookup, ask: *what happens if the key is missing?* For every sort, ask:
  *what does it compare?* (lesson 13.7 operating rule)
- Every number Mailroom produces should come from a function with at least one `assert` test
  (lesson 13.6).
- Don't do the learner's thinking for them in Make: ask for their spec first.

## 5. Tooling and commands

- Python **3.15** (pinned in `.python-version`), managed with **uv**.
- Type checker: **Pyright** in **strict** mode (configured in `pyproject.toml`).
- Test runner: **pytest** (dev dependency). The tests live in `test_mailroom.py`, one `test_`
  function per behavior, each named for the behavior it checks. Set up on 2026-12-12 at the
  learner's request, before lesson 13.11 taught it (see the note in section 2).
- Linter (ruff) is **not** set up yet — it arrives with a later lesson.

```bash
uv run mailroom subscribers        # print the subscriber report
uv run mailroom subscribers --since-days 30 [--run-date 2026-11-20]   # count recent joiners
uv run mailroom next-send [--run-date 2026-11-20]                     # first Monday of next month
uv run pytest                      # run the tests (must show "33 passed")
uv run pyright                     # type-check (must show 0 errors)
uv add <package>                   # add a dependency — ask the learner first
```

Before any commit: `uv run mailroom subscribers` runs, `uv run pytest` passes, and
`uv run pyright` shows 0 errors.

## 6. Code conventions

- **Every function has type hints**: every parameter and the return type, tests included
  (`-> None`). Also type-hint every variable that isn't obvious.
- **Pyright must be clean**: `uv run pyright` shows 0 errors. When pyright reports a wrong
  type in a call, **fix the call, not the hint**. The signature is the contract (lesson 13.6),
  so the caller must pass the right type. For example, pass `date(2026, 11, 20)`, not the text
  `"2026-11-20"`, to a `run_date: date` parameter. Changing a hint is the learner's decision.
- **Pass `Subscriber` and `Issue` objects around, never raw rows or raw text.** Raw text is only
  handled where an object is made: `read_subscribers` for rows, and `Issue(text)` (called by
  `read_issue`) for issues. Every other function takes a `Subscriber`, a `list[Subscriber]` or an
  `Issue`, and uses names like `subscriber.email` and `issue.links`.
- Money is stored as whole cents (`int`), never `float`.
- Never read today's date inside the logic. Pass the run date in as a parameter. Only the
  command line (`main()` in `src/mailroom/commands.py`) may read today's date, and only
  when no `--run-date` was typed. This keeps every date answer testable with a fixed date.
- Use `.get(key, default)` when a key may be missing; use `d[key]` only when a missing key
  should be an error — and say which one you chose and why.
- Names are plain English (`parcel_count`, not `pc`). Comments explain *why*, not *what*.
- File layout: Mailroom is a package in `src/mailroom/`, **one module per job**:
  - `subscribers.py` — the `Subscriber` dataclass, reading `data/subscribers.csv`, counting subscribers, and the dates
    (`count_joined_since`, `next_send`)
  - `issue.py` — the `Issue` class, and reading a newsletter issue file into one
  - `checks.py` — checking an issue against `docs/email-rules.md`
  - `commands.py` — the command line (`run_command`, `choose_run_date`, `main`)

  New code goes in the module whose job it is. A new job means a new module: ask the learner
  first. **Only the commands module prints**; every other module returns values, so importing
  any module prints nothing and every answer can be tested.
- `uv run mailroom` calls `main()` in `commands.py` (set in `[project.scripts]` in
  `pyproject.toml`). The tests go in `test_mailroom.py`, which imports from the modules
  (`from mailroom.subscribers import ...`). Run pytest and the command from the project folder:
  both read `data/subscribers.csv` by a relative path. Don't add more files without asking the
  learner.
- Write the test first (a new `test_` function in `test_mailroom.py`, named for the behavior it
  checks), see it fail, then write the code in the right module in `src/mailroom/`.
- **The learner decides the test cases and their expected answers.** Never change an expected
  answer to make a test pass. If an answer looks wrong, stop and tell the learner why; they
  decide whether it changes. Only the code changes to make a test pass.

## 7. Project log and decisions

- 2026-12-05 — Project created with uv, Python 3.15, Pyright strict. Flat layout (`main.py`),
  no package, because packages/modules have not been taught yet.
- 2026-12-06 — First feature: read `data/subscribers.csv` (24 subscribers; columns first_name,
  last_name, email, group, joined_on, consent). Learner chose tests-first: wrote 3 tests in
  `check.py` (file reads as `str`, 24 emails, 8 `daily-drinkers`), saw them fail with
  `NameError`, then the logic went into `mailroom.py` (`read_subscribers`, `count_emails`,
  `count_group`). All 3 pass.
- 2026-12-06 — Known gap, not yet decided: a row with an empty email but a group is counted by
  `count_group` but not by `count_emails`, with no warning. The learner decides what Mailroom
  should do with subscribers who have no email; that decision becomes the next test.
- 2026-12-06 — Learner renamed the test file `check.py` → `checks.py`.
- 2026-12-07 — Report feature, tests first: test 4 expects `subscriber_report` to return
  "24 subscribers" then one `group: count` line per group (groups listed by hand, alphabetical).
  `main.py` now prints that report (the old greeting was removed). `uv run mailroom.py subscribers`
  as a command is not built: it needs `sys.argv`, not yet taught.
- 2026-12-07 — Independent check: a shell count of `data/subscribers.csv` agreed with Mailroom
  (24 rows; 8 per group; no empty emails, no `\r`), and a 6-row copy counted 6.
- 2026-12-07 — Command feature. Learner chose `uv run mailroom.py subscribers` (Option 2) over
  `main.py subscribers`, so `argv`, `len()` and `__name__` were taught first. Spec, tests first
  (tests 5–7, saw them fail with `ImportError`): `run_command(words: list[str]) -> str` returns
  "Usage: uv run mailroom.py subscribers" for no word, the report for `subscribers`, and
  "Unknown command: <word>" (repeating the typed word) for anything else. The command reads
  `data/subscribers.csv` relative to the current folder, so run it from the project folder.
- 2026-12-07 — Independent check re-run after the command feature: all 7 tests pass;
  `uv run mailroom.py subscribers` agrees with a shell count (24 rows, 8 per group, 6 fields
  per row, no `\r`); a 6-row copy outside the project (run from its own folder) prints
  "6 subscribers", 2 per group. Learner explained why expected numbers come before the code:
  they counted the CSV by hand first, so the test doesn't just copy Mailroom's output. When a
  test fails, the mistake is in the test's number or the code (or the data changed); recount
  by hand to decide.
- 2026-12-07 — Dates feature specified (not built yet; needs `datetime`, lesson 13.9, taught
  first). Checks: with run date 2026-11-20, 7 subscribers joined in the last 30 days, and a
  2026-10-21 join counts (the 30-day window includes its first day). Next send = first Monday
  of the next month: 2026-12-07 for run date 2026-11-20, 2027-01-04 for 2026-12-07. Commands:
  `subscribers --since-days 30` and `next-send`, both with an optional `--run-date`. Rule
  added to section 6: never read today's date inside the logic. Hand check agreed: 7 rows
  with joined_on from 2026-10-21 to 2026-11-20 (2026-10-20 is just outside); `cal` shows
  Monday 2026-12-07 and Monday 2027-01-04.
- 2026-12-12 — Dates feature built, tests first (tests 8–17, saw them fail with `ImportError`).
  Learner kept the two edge tests (10: a 2026-10-20 join doesn't count; 13: 2027-02-01 is
  already a Monday, so the loop steps zero times), chose short output (`7`, `2026-12-07`), and
  agreed to `run_command(words, today)`, so tests 5–7 now pass a fixed today. New functions:
  `count_joined_since(text, run_date, days)`, `next_send(run_date)`, and
  `choose_run_date(words, position, today)`. The word order is fixed: `--since-days N` comes
  before `--run-date`. Independent check: all 17 pass; with today 2026-12-12,
  `subscribers --since-days 30` prints 3, which matches a shell count of joins from 2026-11-12
  to 2026-12-12; `next-send` prints 2027-01-04.
- 2026-12-12 — Known gaps, not yet decided: a bad or empty `joined_on`, or a bad `--run-date`,
  stops with `ValueError`; `--since-days` with a non-number stops with `ValueError`;
  `subscribers --since-days` with no number falls back to the full report; the usage message
  still mentions only `subscribers`.
- 2026-12-12 — Independent check of the dates, no files changed: all 17 tests pass;
  `next-send` agrees with plain `datetime` (Mailroom's code not used) for run dates 2026-11-20
  → 2026-12-07, 2026-12-07 → 2027-01-04, and 2026-12-31 → 2027-01-04 (across the year end);
  an `awk` count of joins from 2026-10-21 to 2026-11-20 gives 7, the same as
  `subscribers --since-days 30 --run-date 2026-11-20`. `date.today()` is read in one place
  only, under `if __name__ == "__main__":` in `mailroom.py`. Learner explained why the run
  date is passed in: if the logic read today itself, test 8 would fail as the date moves on
  (already 3, not 7, on 2026-12-12); only the main block reads today, so the logic stays
  testable.
- 2026-12-12 — Checks are now tests. Learner asked to move `checks.py` into pytest (one test
  per behavior, each named for what it checks) and to skip teaching pytest first. Added pytest as
  a dev dependency; the 17 asserts became 17 `test_` functions in `test_mailroom.py`, same
  expected values, nothing in `mailroom.py` changed; `checks.py` deleted. `uv run pytest`:
  17 passed; `uv run pyright`: 0 errors; `main.py` prints the same report.
- 2026-12-12 — Subject check (rule 1 of `docs/email-rules.md`), tests first. The learner chose
  the 6 cases and answers: a fitting subject and a 50-character one have no problems; 51
  characters is "too long"; an empty subject and one of only spaces are "empty"; no Subject line
  is "missing". Lengths agreed with `wc -c` (50 and 51). Saw the tests fail with `ImportError`,
  then wrote `check_subject(issue_text) -> list[str]`; no answer changed. 23 passed, pyright 0
  errors; `issues/issue-01.md` has no subject problems. Choices the agent made, for the learner
  to confirm: the problem texts ("Subject is missing" / "empty" / "too long"); only the first
  line counts (rule 1 says "start with"); the 50 counts the subject without "Subject:"; spaces
  around it are ignored. New in passing: `len()` of a `str` counts characters.
- 2026-12-12 — Rules 2–5 of `docs/email-rules.md`, tests first. The learner chose 5 cases and
  how many problems each has: `issues/issue-01.md` none; a 91-character preview one; no
  `{{first_name}}` one; two links (one `http://`) one; no footer and no greeting two. 91 agreed
  with `wc -m`. Saw them fail with `ImportError`, then wrote `read_issue`, `check_preview`,
  `check_greeting`, `check_link`, `check_footer` and `check_issue`; no answer changed. 28 passed,
  pyright 0 errors. Choices the agent made, for the learner to confirm: the problem texts;
  problems listed in rule order; a footer with either line wrong is one "Footer is missing".
  New in passing: `+` joins two lists. The `check` command is NOT built: exiting with 1 or 0
  needs `sys.exit`, not yet taught.
- 2026-12-12 — Known gaps in rules 2–5, not yet decided: an issue with no link has no problem
  (rule 4 says exactly one); the sign-off (rule 5) is not checked; an `http://` link is not
  reported as not https.
- 2026-12-12 — Independent check, no files changed: 28 passed; issue-01 has no problems; three
  broken copies outside the project (91-character preview, two links, no footer) each got
  exactly the right one problem.
- 2026-12-12 — Learner decided two things the rules file does not say: (1) the footer must be
  the last two lines, so text after it (a P.S.) counts as "Footer is missing" (the check already
  does this); (2) `{{first_name}}` only counts as the greeting after the Preview line. Their
  test for (2): `{{first_name}}` only in the Subject line gives one problem,
  "Greeting with {{first_name}} is missing".
- 2026-12-12 — Saw that test fail (`[]` instead of the one problem), then `check_greeting` now
  skips lines 1 and 2 with a line counter in its `for` loop; no answer changed. 29 passed,
  pyright 0 errors, issue-01 still has no problems.
- 2026-12-12 — Known gaps, not yet decided: `subject:` (lowercase) or a space before `Subject:`
  is reported as missing; a subject that itself contains "Subject:" is cut off there.
- 2026-12-13 — Learner decided how lengths are counted: a "character" in the email rules is
  what Python's `len()` counts (code points), not what a reader sees. So 👍🏽 counts as 2
  (👍 plus a skin-tone modifier), and "👍🏽 Thanks for joining" is 21, not 20. Bytes (27 for
  that subject, what `wc -c` counts) are not used; to check a length outside Python use
  `wc -m` with a UTF-8 locale. New test: a subject a reader sees as 50 characters but `len()`
  counts as 51 is "too long". It passed on its first run without any code change, because
  `check_subject` already used `len()`; the test locks the decision in. 30 passed, pyright 0
  errors.
- 2026-12-13 — Package. At the learner's request the code moved, unchanged, from `mailroom.py`
  into `src/mailroom/` with one module per job: `subscribers.py`, `issue.py`, `checks.py`,
  `commands.py`. `uv run mailroom` replaces `uv run mailroom.py` and `uv run python main.py`;
  `main.py` (unused) and `mailroom.py` were deleted. Only the imports changed in
  `test_mailroom.py`. Rule added to section 6: one module per job; only the commands module
  prints. 30 passed, pyright 0 errors; `uv run mailroom subscribers`, `--since-days 30
  --run-date 2026-11-20` (7) and `next-send --run-date 2026-11-20` (2026-12-07) print the same
  answers as before; importing each module prints nothing.
- 2026-12-13 — Known leftovers, not yet decided (left alone because this was a move only): the
  usage message still says "Usage: uv run mailroom.py subscribers" (test 5 expects that exact
  text, so changing it is the learner's call); the comment at the top of `test_mailroom.py`
  still says the functions live in `mailroom.py`.
- 2026-12-13 — Type experiment. The learner had a test call `count_joined_since` with the
  run date as the text `"2026-11-20"`. They predicted it would fail. pytest stopped with
  `TypeError` at `run_date - timedelta(...)` in `subscribers.py` (text minus days), before the
  `== 7` was checked, and pyright flagged the same call without running it. The learner found
  the stopping line and explained that pyright warns first, "before anything runs". The test was
  deleted. Rule added to section 6: every function has type hints, pyright must be clean, and a
  wrong type is fixed in the call, not the hint. All 46 functions already had hints; pyright
  checks 6 files, 0 errors.
- 2026-12-17 — Objects, tests first. `Subscriber` is a dataclass (the six columns; `joined_on` is
  a `date`); `Issue` is a class with `subject`, `preview`, `body`, `links` and
  `personalize(first_name)`. `read_subscribers` returns `list[Subscriber]`, `read_issue` returns an
  `Issue`, and every count and check takes those objects. The learner chose the new cases:
  `issues/issue-01.md` has one link, `https://kettlebird.example/steep-club`; `personalize("Ayesha")`
  fills in `{{first_name}}` and leaves `{{unsubscribe_url}}` (3 tests). Saw them fail with
  `ImportError`. One old test had to change because the request contradicts it: "reading the file
  gives text (`str`)" is now "gives `Subscriber` objects". Every other expected answer is the same.
  33 passed, pyright 0 errors; old and new `check_issue` agreed on 165 variations of issue-01.
- 2026-12-17 — Choices the agent made, for the learner to confirm: `personalize` returns a new
  `Issue` and leaves the original alone; it also fills in `{{first_name}}` in the subject and
  preview; `subject` / `preview` are `None` when the line is missing and `""` when it is empty;
  `links` holds every link, `http://` ones too.
- 2026-12-17 — Known gap, not yet decided: every row is now turned into a `Subscriber` when the
  file is read, so one bad `joined_on` stops every `subscribers` command with `ValueError` (before,
  only `--since-days`), and a row with no consent column stops with `IndexError`.
- 2026-12-17 — The old comment at the top of `test_mailroom.py` (leftover from 2026-12-13) is
  fixed; the usage message still says `mailroom.py`.
- 2026-12-17 — Class check, no code changed: 33 passed, pyright 0 errors; no `row["..."]` or
  `.get(` lookups anywhere; only `read_subscribers` reads fields by position (`fields[EMAIL_COLUMN]`).
  Made a `Subscriber` and an `Issue` from the real files: the `Subscriber` prints every field (the
  dataclass writes that), but the `Issue` prints only `<mailroom.issue.Issue object at 0x...>`
  (a plain class doesn't). `personalize("Ayesha")` filled in `{{first_name}}`, left
  `{{unsubscribe_url}}`, and left the original unchanged. Not decided: whether `Issue` should
  print its fields.

## 8. Git

- Repo: GitHub, branch `main`. Small commits with clear messages.
- Commit and push only when the learner asks.
