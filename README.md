# learn-vault

**An Obsidian vault that teaches you, run by Claude Code.**

learn-vault is a set of Claude Code skills plus an Obsidian vault. You tell it what you want to understand. It finds where your understanding ends, plans a path from there to your goal, and teaches one reasoning step at a time. Everything you learn is saved as linked notes, so later sessions build on it and Obsidian's graph view shows how the ideas connect.

The teaching method is adapted from [LearnHarness](https://github.com/amosblomqvist/learnharness), a desktop app by Amos Blomqvist. learn-vault ports its prompts to plain markdown files and Claude Code.

## How it works

1. **Measure.** Before teaching, Claude asks questions to find where your understanding ends on each thing the goal depends on. Your answers, your confidence and your reasoning tell it where to start.
2. **Plan.** It writes a dependency map from where you are to your goal (`topics/<topic>/plan.md`) and shows it to you before teaching. The plan changes when your understanding turns out different from what it assumed.
3. **Teach.** Each step builds on something you already hold. You predict, get the explanation, then answer a check question. Confusions are fixed before anything is built on them. Diagrams, precise figures and interactive demos (including 3D) are made whenever they help.
4. **Practice.** Separate sessions pose varied problems where the right idea has to come to mind without being named. Hints are given one small step at a time.
5. **Review.** Every claim you've been taught is put on a spaced-review schedule. Each time you recall it cleanly the gap before its next review grows (1 → 3 → 7 → 16 → 37 days …); needing hints keeps the gap; forgetting it resets it to a day. `/review` works through whatever is due.

### Think out loud

Questions arrive as plain text, usually multiple choice. Answer with the letter **and your thinking**: why you picked it, how sure you are, what feels off. For example:

> B. I think it's B because the force has to balance, but I'm not sure about the friction part. Maybe 60% sure.

That thinking is what lets Claude see *how* you understand the material, not just whether you got it right. Dictation works well here (on macOS, press <kbd>Fn</kbd> twice in the terminal). Transcription errors are expected and read leniently.

## Getting started

You need [Claude Code](https://claude.com/claude-code) and (recommended) [Obsidian](https://obsidian.md).

1. Click **Use this template** at the top of this page to create your own copy (make it private if you like), then clone it. Or clone this repo directly.
2. In Obsidian: **Open folder as vault** → choose the cloned folder.
3. In a terminal, in that folder:

   ```bash
   claude
   ```

4. Start learning:

   ```
   /learn how public-key cryptography lets strangers share a secret
   ```

Keep Obsidian open next to the terminal to watch the notes and the graph fill in.

For a whole subject you'll study over weeks, use a course instead:

```
/course fluid mechanics
```

The first session asks what you're after, checks what you know across the subject, and proposes a roadmap of units. Every later `/course fluid mechanics` opens with a few warm-up problems on earlier units, then picks up where you left off.

## Commands

| Command | What it does |
|---|---|
| `/learn <goal>` | Measure, plan and teach toward a goal. Run it again with the same goal to continue. |
| `/course <subject>` | Learn a whole subject over many sessions: a roadmap of units, a warm-up on earlier material at the start of each session, and a running profile of how you reason. Run it again to continue where you left off. |
| `/practice [topic]` | Practice problems drawn from what you've learned. With no topic, it picks what's weakest or least recently practiced. |
| `/review [time] [course]` | Spaced review of older material: short problems on whatever is due, most overdue first. 20 minutes unless you say otherwise (`/review 30m`). |
| `/import <path>` | Turn existing notes, documents or PDFs into claim notes in your graph. |

## What gets saved

```
graph/       one note per claim; "Because:" links form the reasoning chains
sessions/    one note per session: every question, your answer, your thinking verbatim
topics/      the plan for each /learn goal, with a mermaid dependency map;
             courses: course.md (roadmap, progress, learner profile) + units/<unit>/plan.md
demos/       interactive HTML demos (open in a browser)
assets/      SVG figures
```

A claim note looks like this:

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

Taught claims also get review fields (`reviews`, `last_reviewed`, `interval_days`, `due`). Open `review.base` in Obsidian to see what's overdue, what's due this week, and how long it's been since you reviewed each claim.

The graph stores ideas and how they connect, not ratings of your ability. It's all plain markdown you can read, edit, and keep in git.

## Changing how it teaches

The whole method is readable markdown:

- `.claude/skills/learn/method/` — measuring, the two teaching principles, planning, the teaching cycle, question craft, research and visuals
- `.claude/skills/practice/method/` — the practice method and its mechanics
- `.claude/skills/course/method/` — roadmaps, warm-ups and the learner profile for courses
- `.claude/skills/review/` — the review session and `scripts/schedule.py`, the spaced-review scheduler
- `.claude/agents/` — the background helpers (researcher, figure maker, demo builder, importer)
- `CLAUDE.md` — note formats and vault rules

Edit any of them to change the behavior.

## Getting updates

If you made your copy from the template, pull improvements from this repo:

```bash
git remote add upstream https://github.com/alexanderschatzberg/learn-vault.git
git fetch upstream
git merge upstream/main --allow-unrelated-histories   # first time only needs the flag
```

Your notes in `graph/`, `sessions/`, `topics/`, `demos/` and `assets/` don't conflict with upstream changes; edits you made to the method files might.

## Requirements for review

The review scheduler needs `python3` (preinstalled on most Macs and Linux; on Windows install it from python.org). The `review.base` overview needs Obsidian 1.9 or later (Bases).

## Optional extras

- **Demo testing:** if [Playwright](https://playwright.dev) or Chrome is installed, the demo builder loads each demo in a headless browser and fixes errors before you see it. Without one, it reviews the code instead.
- **Figure checking:** the figure maker renders each SVG to check it. It uses `rsvg-convert`, ImageMagick, macOS Quick Look, Chrome or Playwright, whichever is available.

## License

[AGPL-3.0](LICENSE). learn-vault contains material adapted from [LearnHarness](https://github.com/amosblomqvist/learnharness) (AGPL-3.0, © Amos Blomqvist). See [NOTICE](NOTICE).
