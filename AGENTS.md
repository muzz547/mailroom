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

**Not yet covered (do NOT use without teaching first):**
13.8 reading text from files (`open`, `with`, stripping invisible characters) ·
13.9 dates (`datetime`) · 13.10 reading tracebacks · 13.11 tests-first / TDG loop, pytest ·
13.12 judgment and red-teaming tests · 13.13 tool comparison · Lab 13 (ruff) ·
Chapter 14: classes/objects, dataclasses, async · Chapter 15: full testing, PRs, code review.
Also not covered: imports/modules beyond what is taught, packages, `try`/`except`, comprehensions,
f-strings beyond simple use, `__name__ == "__main__"`, exceptions you raise yourself, decorators,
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
uv run python main.py     # run the program
uv run pyright            # type-check (must show 0 errors)
uv add <package>          # add a dependency — ask the learner first
```

Before any commit: `uv run python main.py` runs and `uv run pyright` shows 0 errors.

## 6. Code conventions

- Type-hint every variable that isn't obvious and every function signature.
- Money is stored as whole cents (`int`), never `float`.
- Use `.get(key, default)` when a key may be missing; use `d[key]` only when a missing key
  should be an error — and say which one you chose and why.
- Names are plain English (`parcel_count`, not `pc`). Comments explain *why*, not *what*.
- Keep everything in `main.py` until the learner learns modules/imports.

## 7. Project log and decisions

- 2026-12-05 — Project created with uv, Python 3.15, Pyright strict. Flat layout (`main.py`),
  no package, because packages/modules have not been taught yet.

## 8. Git

- Repo: GitHub, branch `main`. Small commits with clear messages.
- Commit and push only when the learner asks.
