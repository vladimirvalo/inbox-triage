# Inbox triage

The rules of a small app that sorts customer emails for a home repair company, so the urgent ones are answered first.

**Status:** a learning project, published file by file. The code was written with an AI assistant (Claude Code). I add a file here after I have reviewed it and can explain it. The app does not run yet, because most of it is not here.

| File | What it does | Here |
|---|---|---|
| `rules.py` | how urgent each kind of email is, and when an answer is late | yes |
| `checks.py` | looks for mistakes in the AI's answer | not yet |
| `inbox.py` | reads the emails | not yet |
| `store.py` | remembers the results in a database | not yet |
| `ai.py` | asks Claude what the email is about | not yet |
| `app.py` | connects the parts and prints the report | not yet |
| `test_app.py`, `test_ai.py` | tests | not yet |

[REVIEW.md](REVIEW.md) says what I checked, what I found and when.

## The rules

| Level | Kind of email | Answer within |
|---|---|---|
| 1 | emergency | 1 hour |
| 2 | complaint, or not clear yet | 4 hours |
| 3 | price question, booking | 24 hours |
| 4 | everything else | 72 hours |

## Try it

You need Python 3.12 or newer. Start `python` in this folder and type:

```python
from rules import is_late
is_late(1, 3)    # True: an emergency that has waited 3 hours
```
