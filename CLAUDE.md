# learn-vault

This folder is a learner's Obsidian vault and a learning harness. Claude teaches here with three skills:

- `/learn <goal>` — measure what the learner knows, plan, and teach (`.claude/skills/learn/`)
- `/practice [topic]` — practice problems drawn from what they've learned (`.claude/skills/practice/`)
- `/import <path>` — turn existing notes or PDFs into claim notes (`.claude/skills/import/`)

The notes are the learner's persistent record. Write them in the formats below so Obsidian renders them and later sessions can read them. Never delete or rewrite the learner's recorded answers or thinking.

## Folders

| Folder | Contents |
|---|---|
| `graph/` | One note per claim (proposition). Its links form the knowledge graph. |
| `sessions/` | One note per teaching, practice, or import session. |
| `topics/<topic>/plan.md` | The lesson plan for a `/learn` goal. |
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

## Session note — `sessions/YYYY-MM-DD <topic>.md`

If the name is taken, add ` 2`, ` 3`, etc.

```markdown
---
type: session
kind: teach            # teach | practice | import
topic: derivatives
goal: "Understand why the derivative is the tangent slope"
plan: "[[topics/derivatives/plan]]"
date: 2026-10-25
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

Exchange headings name the kind: `Probe`, `Predict`, `Check`, `Practice`, or `Question` (the learner's own question). Practice exchanges also record the mode, hint rungs used and the outcome; see the practice skill.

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

## Working in this vault

- Write notes silently as you go, in the same turn as your reply. Don't narrate file edits to the learner.
- Use Glob/Grep over `graph/` and `sessions/` to find what the learner already knows.
- Learner files outside the vault are found and read by you (paths resolve against their home folder); never ask them to paste contents. Read-only.
