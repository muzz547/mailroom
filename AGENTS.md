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

> Note: the 2026-12-06 concepts were written by the agent at the learner's request ("write it now")
> and explained afterwards, not taught step by step first. Treat them as **introduced, still
> being practised**: use them, but check understanding (predict / explain back) when they appear.

> Note: on 2026-12-07 the learner predicted every `argv` and `len()` run correctly. `__name__`
> took several tries: they twice confused it with the functions inside the file, then explained
> it back correctly ("run its code when run, but skip it when imported"). They skipped writing
> the `len()` check themselves. Revisit both with a quick predict before relying on them.

**Not yet covered (do NOT use without teaching first):**
13.8 the rest of reading files (invisible characters such as `\r` and the BOM, reading line by line) ·
13.9 dates (`datetime`) · 13.10 reading tracebacks · 13.11 the full TDG loop, pytest ·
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
- Linter (ruff) and test runner (pytest) are **not** set up yet — they arrive with later lessons.

```bash
uv run python main.py              # run the program
uv run mailroom.py subscribers     # print the subscriber report as a command
uv run python checks.py            # run the tests (must print "All 7 tests passed.")
uv run pyright                     # type-check (must show 0 errors)
uv add <package>                   # add a dependency — ask the learner first
```

Before any commit: `uv run python main.py` runs, `uv run python checks.py` passes, and
`uv run pyright` shows 0 errors.

## 6. Code conventions

- Type-hint every variable that isn't obvious and every function signature.
- Money is stored as whole cents (`int`), never `float`.
- Use `.get(key, default)` when a key may be missing; use `d[key]` only when a missing key
  should be an error — and say which one you chose and why.
- Names are plain English (`parcel_count`, not `pc`). Comments explain *why*, not *what*.
- File layout: Mailroom's logic goes in `mailroom.py`; its tests go in `checks.py`, which imports
  from `mailroom.py`. `main.py` is still the program's entry point. `mailroom.py` can also be run
  as a command; its command code stays inside `if __name__ == "__main__":` so importing it prints
  nothing. Don't add more files without asking the learner.
- Write the test first (in `checks.py`), see it fail, then write the code in `mailroom.py`.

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

## 8. Git

- Repo: GitHub, branch `main`. Small commits with clear messages.
- Commit and push only when the learner asks.
