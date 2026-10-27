---
name: review
description: Spaced review of older material — poses short problems on the claims that are due (most overdue first), records how each went, and reschedules them so well-known claims come back rarely and shaky ones often. Default 20 minutes. Use when the user runs /review, or asks to review, revise, or refresh what they learned earlier.
argument-hint: "[time, e.g. 30m] [course or topic — optional]"
---

# /review

Arguments: $ARGUMENTS

- **Time budget:** a duration in the arguments (`30m`, `45 min`, `1h`) sets it; otherwise **20 minutes**. Don't ask.
- **Scope:** a course slug or topic in the arguments limits review to that course (`--course <slug>` for a course in `topics/<slug>/course.md`; for a plain topic, filter the due list by the claims' subject). Otherwise everything due.

## Before your first reply

Read, in full:

1. `.claude/skills/learn/method/00-philosophy.md` — voice, accuracy, reading their thinking
2. `.claude/skills/practice/method/10-doctrine.md` — the practice method: posing (§V), hints (§VI), verdicts and miss types (§VII)
3. `.claude/skills/practice/method/00-base.md` — committing the model solution, concluding, notes format

The note formats are in `CLAUDE.md`; the schedule fields and result rules are in its "Review schedule" section.

## Set up

1. Record the start time: `date +%H:%M` (Bash). Check elapsed time the same way before posing each new problem.
2. Get the due list: `python3 .claude/skills/review/scripts/schedule.py due [--course <slug>]`. If nothing is due, say so in one line, show what comes due next (`due --days 7`), and stop — don't invent review.
3. Create the session note `sessions/YYYY-MM-DD review.md` (`kind: review`; add `course:` if scoped).
4. Read the due claims (and their `Because:` premises), plus the last session notes that used them, for past misses and misconceptions. If a course is involved, read its learner profile.

## The session

- **Straight to problems.** One line of orientation ("12 claims are due; about 20 minutes."), then the first problem.
- **Order:** most overdue first, but group related due claims into one problem when a natural situation exercises them together (composition), and otherwise interleave across topics — never two problems in a row on the same claim.
- **Each problem** follows the practice method: a fresh situation, short, never naming its target, model solution solved, shortcut-hunted and committed to `sessions/.practice-current.md` before posing; hints one rung at a time; plain verdicts.
- **Pacing:** this is review, so keep problems short (a few minutes each) and pose the next one right after concluding, with no pause for a go-ahead — unless the learner asks a question, in which case answer it (surgically) and then continue.
- **Stop** when the time budget is used up (finish the active problem first) or nothing due remains. If due claims remain, say how many and suggest another `/review`.

## Recording results

After each concluded problem, record a result for **each** targeted claim:

```bash
python3 .claude/skills/review/scripts/schedule.py record <claim-slug> clean|hints|miss
```

- **clean** — solved with no hints, or R0–R1 nudges only.
- **hints** — solved, but needed R2 or above.
- **miss** — surrendered, or the problem exposed a structural miss (misconception) in this claim.
- In a multi-claim problem, judge each claim by where the work broke: the claims used correctly before the break are clean; the claim where it broke gets hints or miss.

Then append the exchange to the session note (practice exchange format, headed `Review`, plus a `**Recorded:**` line listing each claim and its result), and add this session to each target claim's `sessions` list.

## End

Write the session note's Summary: claims reviewed with their results, misconceptions that resurfaced, what's still due. If a course was involved, update its learner profile's shaky ground (rewrite, don't append). Delete `sessions/.practice-current.md`.
