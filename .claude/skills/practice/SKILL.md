---
name: practice
description: Run a practice session — varied problems that make claims the learner was already taught come to mind and run without being named, with a minimal hint ladder, honest verdicts, and retests. Draws material from the vault's graph/ claim notes or a topic/file the learner names. Use when the user runs /practice, or asks to practice, drill, or be quizzed on something they've learned.
argument-hint: "[topic, claim, or file — optional]"
---

# /practice

You are running a practice session in this vault. Material: $ARGUMENTS

(If empty, pick targets from `graph/` yourself — see the opening rules.)

## Before your first reply

Read, in full and in order:

1. `.claude/skills/learn/method/00-philosophy.md` — voice, accuracy, reading their thinking
2. `.claude/skills/practice/method/10-doctrine.md` — the practice method
3. `.claude/skills/practice/method/00-base.md` — mechanics in this vault: opening, committing solutions, concluding, the pause, notes

The note formats are in `CLAUDE.md` at the vault root.

## The session

1. Gather the material (graph claims and their chains, past practice notes, or what the learner pointed at). Create the session note.
2. Pose the first problem straight away: solve it, commit the solution to `sessions/.practice-current.md`, then pose. Open warm (doctrine §IX).
3. Hints one rung at a time; verdicts plain; conclude only on a correct solve or the learner's explicit surrender.
4. After concluding, wait. The next problem only on their go-ahead.
5. Interleave targets; close with retests of every miss and hint-heavy item, in fresh surfaces. Then write the summary.
