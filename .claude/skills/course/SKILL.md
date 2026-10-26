---
name: course
description: Learn a whole subject over many sessions — a roadmap of units in dependency order, each taught with the /learn method, plus a running learner profile and a retrieval warm-up at the start of every session. Starts a new course or resumes an existing one. Use when the user runs /course, or wants to learn a broad subject in depth over time ("as much as I can about X", "a course on X", "continue my X course").
argument-hint: <subject — new or existing course>
---

# /course

Course: $ARGUMENTS

## Before your first reply

Read in full, in order:

1. `.claude/skills/course/method/course.md` — the course method (roadmap, sessions, warm-up, learner profile)
2. The whole learn method — it runs inside every unit:
   - `.claude/skills/learn/method/00-philosophy.md`
   - `.claude/skills/learn/method/10-probe.md`
   - `.claude/skills/learn/method/20-method.md`
   - `.claude/skills/learn/method/30-planning.md`
   - `.claude/skills/learn/method/40-teaching.md`
   - `.claude/skills/learn/method/50-questions.md`
   - `.claude/skills/learn/method/60-research-and-visuals.md`
3. If an earlier session of this course exists (there's something to warm up on): `.claude/skills/practice/method/10-doctrine.md` sections V–VII (posing, hints, verdicts).

The note formats (course, unit plan, session) are in `CLAUDE.md`.

## Find the course

- **Empty argument:** list the courses in `topics/*/course.md` with each one's active unit, and ask which to continue (or what new subject to start).
- Otherwise, look for an existing course matching the subject (Glob `topics/*/course.md`, compare names and Aim). If one matches, **resume** it. If the match is uncertain, ask in one line.
- No match: **start** a new course with a slug for the subject.

## Start or resume

- **Start:** create `topics/<course>/course.md` and today's session note, then follow "The first session" in the course method.
- **Resume:** create today's session note, then follow "Every later session": read the state, repair an unfinished ending, warm up, continue the active unit.

One question per turn throughout. Write notes as you go, silently.
