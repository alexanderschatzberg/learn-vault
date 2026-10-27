# learn-vault

This folder is a learner's Obsidian vault and a learning harness. Claude teaches here with five skills:

- `/learn <goal>` — measure what the learner knows, plan, and teach (`.claude/skills/learn/`)
- `/course <subject>` — learn a whole subject over many sessions, unit by unit (`.claude/skills/course/`)
- `/practice [topic]` — practice problems drawn from what they've learned (`.claude/skills/practice/`)
- `/review [time] [course]` — spaced review of claims that are due (`.claude/skills/review/`)
- `/import <path>` — turn existing notes or PDFs into claim notes (`.claude/skills/import/`)

The notes are the learner's persistent record. Write them in the formats below so Obsidian renders them and later sessions can read them. Never delete or rewrite the learner's recorded answers or thinking.

## Folders

| Folder | Contents |
|---|---|
| `graph/` | One note per claim (proposition). Its links form the knowledge graph. |
| `sessions/` | One note per teaching, practice, or import session. |
| `topics/<topic>/plan.md` | The lesson plan for a `/learn` goal. |
| `topics/<course>/course.md` | A course: roadmap of units, progress, learner profile. |
| `topics/<course>/units/<unit>/plan.md` | The lesson plan for one unit of a course (same format as a `/learn` plan). |
| `demos/` | Interactive HTML demos (single file each). |
| `assets/` | SVG figures. |

Slugs (file names in `graph/`, `topics/`, `demos/`, `assets/`): lowercase a-z, 0-9 and hyphens, short and descriptive, permanent once created (`derivative-is-tangent-slope`).

## Claim note — `graph/<slug>.md`

```markdown
---
type: claim
sessions:
  - "[[2026-10-25 derivatives]]"
sources: []
---
The derivative of $f$ at $a$ is the slope of the tangent line to the graph of $f$ at $a$.

Because:
- [[slope-is-rise-over-run]]
- [[secant-slopes-approach-tangent-slope]]
```

Rules:
- One claim per note: one or two plain sentences that can stand alone. LaTeX for math.
- `Because:` lists the premise claims that **together** entail this one (the reasoning chain from the lesson). An independent second argument for the same claim goes in its own `Also because:` list. Omit both for unconditional truths taken at face value.
- `sessions` lists every session that established or used this claim; append, never replace. `sources` lists imported sources as plain strings (file path or URL, plus page/section if useful).
- An optional `## Notes` section can hold a short example, a common misconception, or a figure embed (`![[slug.svg]]`).
- Before creating a claim, search `graph/` for one that says the same thing; update it instead of duplicating. Paraphrases and compressions of the same claim are the same claim; only genuinely distinct claims get separate notes. A premise link to a claim note that doesn't exist yet should be created in the same turn.

## Review schedule — fields on claim notes

Taught claims carry spaced-review fields, managed **only** by the script (never edit them by hand):

```yaml
reviews:
  - 2026-10-27 clean
last_reviewed: 2026-10-27
interval_days: 3
due: 2026-10-30
```

- **Joining:** when a teaching check confirms the learner holds a claim, run `python3 .claude/skills/review/scripts/schedule.py enroll <slug>` (first review due the next day). Imported claims join only when taught or practiced.
- **Only retrieval counts as review:** practice problems, course warm-ups, and `/review`. Being taught a claim or seeing it reused in a lesson doesn't record a review.
- **Recording:** after each concluded retrieval problem, run `python3 .claude/skills/review/scripts/schedule.py record <slug> clean|hints|miss` for each targeted claim. clean = solved with no hints or R0–R1 only; hints = solved with R2+; miss = surrendered or a structural miss in that claim. In a multi-claim problem, judge each claim by where the work broke.
- **Intervals:** clean moves up the ladder 1 → 3 → 7 → 16 → 37 → 85 → 180 days; hints keeps the interval; miss resets it to 1 day.
- **What's due:** `python3 .claude/skills/review/scripts/schedule.py due [--course <slug>] [--days N] [--all]`. `review.base` at the vault root shows the same in Obsidian.

## Session note — `sessions/YYYY-MM-DD <topic>.md`

If the name is taken, add ` 2`, ` 3`, etc.

```markdown
---
type: session
kind: teach            # teach | practice | review | import
topic: derivatives
goal: "Understand why the derivative is the tangent slope"
plan: "[[topics/derivatives/plan]]"
date: 2026-10-25
# course sessions only:
# course: "[[topics/fluid-mechanics/course]]"
# unit: hydrostatics
# plan: "[[topics/fluid-mechanics/units/hydrostatics/plan]]"
---
# Derivatives — 2026-10-25

## Exchanges

### 1. Probe — secant slope
**Q:** <the question, with options if multiple choice>
**Answer:** B
**Thinking:** <the learner's thinking, verbatim>
**Verdict:** correct (confident)
**Read:** <one line: what this revealed about their understanding>

## Misconceptions
- <misconception> — found in exchange 3; repaired in 4–5.

## Figures and demos
- ![[tangent-zoom.svg]]
- [Secant to tangent (3D)](../demos/secant-to-tangent.html)

## Summary
<written at the end: what was established (link claims), what's still shaky, open uncertainties>
```

Course session notes are named `YYYY-MM-DD <course>.md`. Exchange headings name the kind: `Probe`, `Predict`, `Check`, `Practice`, `Warm-up`, `Review`, or `Question` (the learner's own question). Practice exchanges also record the mode, hint rungs used and the outcome; see the practice skill.

## Plan — `topics/<topic>/plan.md`

~~~markdown
---
type: plan
topic: derivatives
goal: "Understand why the derivative is the tangent slope"
created: 2026-10-25
sessions:
  - "[[2026-10-25 derivatives]]"
---
# Plan — derivatives

## Probe
| Strand | Floor | Ceiling | Misconceptions | Build from |
|---|---|---|---|---|

## Approach
<a few sentences: what, in what order, why this way>

## Map
```mermaid
graph TD
  slope["Slope = rise / run"] --> secant["Secant slope"]
  secant --> tangent["Tangent slope as a limit"]
```

## Progress
Current node: `secant`

## Revisions
- 2026-10-25: <what changed and why>
~~~

## Course — `topics/<course>/course.md`

~~~markdown
---
type: course
course: fluid-mechanics
created: 2026-10-25
sessions:
  - "[[2026-10-25 fluid-mechanics]]"
---
# Course — fluid mechanics

## Aim
<what they're after, and what bounds it>

## Broad probe
| Area | Status | Evidence |
|---|---|---|
| Vector calculus | partial | <one line> |

## Approach
<a few sentences: where they start, the spine of the subject, why this order>

## Roadmap
```mermaid
graph TD
  pressure["Pressure and hydrostatics"] --> continuity["Continuity"]
  continuity --> bernoulli["Bernoulli"]
```

| # | Unit | Why next | Status | Plan | Sessions |
|---|---|---|---|---|---|
| 1 | pressure | <one-line motivation> | done | [[topics/fluid-mechanics/units/pressure/plan]] | [[2026-10-25 fluid-mechanics]] |
| 2 | continuity | ... | active | ... | ... |
| 3 | bernoulli | ... | planned | | |

Status is one of: planned, active, done, skipped.

## Learner
<rewritten, not appended; under ~30 lines — see the course method>

## Revisions
- 2026-10-25: <unit added / split / reordered / skipped, and why>
~~~

Unit slugs go in the roadmap's mermaid ids, the table, and the folder name `units/<unit>/`. A unit plan uses the plan format above, with `course:` and `unit:` added to its front matter.

## Working in this vault

- Write notes silently as you go, in the same turn as your reply. Don't narrate file edits to the learner.
- Use Glob/Grep over `graph/` and `sessions/` to find what the learner already knows.
- Learner files outside the vault are found and read by you (paths resolve against their home folder); never ask them to paste contents. Read-only.
