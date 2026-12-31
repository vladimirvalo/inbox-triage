# Review log

The code in this app was written with AI. This log records what was actually reviewed, and when.

## 2026-12-26: `rules.py`, functions `priority` and `hours_allowed`

Done on a practice copy of the two functions, not in the app itself.

- **Read and predicted:** the result of `priority` for "quote" (3), "emergency" (1) and "spam" (4), before running it. All three were right, including why "spam" falls through to `else`.
- **Practice bug:** the copy of `hours_allowed` had the hours for levels 2 and 3 swapped on purpose. Found by comparing the code with the written rule, then fixed. The app never had this bug.
- **Practice change:** added an "invoice" email type with priority 3 to the copy of `priority`. It is not in the app.

## 2026-12-28: `rules.py`, functions `hours_allowed` and `is_late`

Done on a practice copy, not in the app itself.

- **Read and worked out:** the result of `is_late` for (1, 3), (3, 5) and (2, 4), with guiding questions. The hard part was following two functions at once: `is_late` calls `hours_allowed`. A wait of exactly the allowed time is not late, because `>` does not include equal.
- **Practice bug:** a practice function, `message`, had the comparison the wrong way round on purpose (`<` instead of `>`). Found by comparing the code with the written rule, then fixed. This function is not in the app.
- **Practice change:** lowered the allowed time for level 2 from 4 hours to 2 in the copy of `hours_allowed`. The app still uses 4.
- **Side effect explained:** after that change, `is_late(2, 4)` printed `True` instead of `False`, although that line was not touched. Reason given: the limit for level 2 had been changed.

## 2026-12-29: the emergency words loop from `checks.py`

Done on a shortened practice function, `find_words`, not in the app itself.

- **Practice bug:** `return` was inside the loop on purpose, so the function stopped after the first word. Found after a hint about what happens in the first round, then fixed. Reason given: `return` belongs level with `for`, so the whole list is checked first. The app never had this bug.

## 2026-12-30: `checks.py`, the checks for kind, summary, "sure" and missed emergencies

Done on a shortened practice copy, not in the app itself. Reviewed in a voice conversation with the AI assistant.

- **Read and predicted:** what `find_problems` returns for three answers. The empty list, "unknown kind" and "the AI is not sure" were found by reading, with guiding questions. "no summary" was missed before running, then explained: `.get` gives `None` when the field is not there.
- **Clarified:** three separate `if` statements are all checked, so one answer can have several problems. Only `elif` stops at the first match.
- **Practice bug:** a practice function, `missed_gas`, used `or` instead of `and` on purpose. Found with hints, then fixed. The app never had this bug.
- **Own mistake, corrected:** `!=` was changed to `is not` on the way. The output was still right, but only by chance: with text read from a JSON file, `is not` gives a false alarm. Changed back to `!=` after the reason was explained.
- **Practice change:** wrote a loop that lists each email with its kind, from a dictionary of answers. It is not in the app.

## 2026-12-31: `checks.py`, made-up names and phone numbers, and the summary length

Done on a shortened practice copy, not in the app itself. Reviewed in a voice conversation with the AI assistant.

- **Read and predicted:** which fields `made_up` reports for three answers. All three were right, after questions about what `continue` and `append` do. A missing field (`None`) is skipped, because it is not a mistake.
- **Practice bug:** a practice function, `safe_phone`, checked on purpose whether the name is in the email, instead of the phone. Found by reading, before running it, then fixed. The app never had this bug.
- **Practice change:** wrote a loop that finds emails whose summary is longer than the limit, with help on using `len` inside `if`. It is not in the app, which has its own check.

Not reviewed yet: the parts of `checks.py` that check whether a value is text (`isinstance`, `strip`), and all other files.
