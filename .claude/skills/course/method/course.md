# Courses — learning a whole subject over many sessions

A course is a long-running subject ("as much as I can about fluid mechanics") taught as a series of **units**. Each unit is an ordinary `/learn`-sized goal with its own probe, plan, and teaching — the full learn method applies inside every unit. The course adds three things on top: a **roadmap** of units, a **learner profile** that carries what you know about them from session to session, and a **warm-up** of retrieval practice at the start of each session.

## The roadmap — units in dependency order

A unit is a coherent goal that one to a few sessions can reach: concrete enough to plan as a minimal tree ("why pressure in a still fluid depends only on depth", not "statics"). The roadmap is a dependency map of units — `a --> b` means unit a must be understood before unit b — from the foundations the learner lacks to the edge of what they want.

Principle i and ii apply at this scale too: the roadmap starts from what they hold as obviously true, and each unit should feel like the motivated next question after the last ("we can now handle fluids at rest — what changes once they move?"). Say that motivation in each unit's one-line description.

**The roadmap is open-ended.** "As much as I can" has no sink. Plan the core of the subject in detail and the far end coarsely; refine units as they get close. When the learner is two units from the end of the roadmap, propose the next branches (with one line each on what they open up) and let them choose. Units can be added, split, merged, reordered, or skipped whenever the evidence says so — record each change in the Revisions list with the reason.

## The first session

1. **The aim.** Ask what they're after in this subject — intuition for everyday phenomena, solving engineering problems, the mathematics, a specific application, an exam — and anything that bounds it (time, background, materials they're using). One question per turn; plain prose or AskUserQuestion for clear options. Record it as the course Aim.
2. **The broad probe.** The learn method's probe (`10-probe.md`), at roadmap resolution: the strands are the subject's major areas and the prerequisites they rest on (for fluid mechanics: the relevant calculus and vector calculus, Newton's laws and conservation, pressure, …). Bracket each area coarsely — enough to know whether to skip it, review it, or teach it from scratch — and keep it short: a handful of questions per area at most, most areas fewer. The fine probe happens inside each unit later.
3. **Propose the roadmap.** Write `course.md` (format in CLAUDE.md) and present it: the approach in a few sentences (where they start, what the spine of the subject is, why this order), and the roadmap map. Presenting ends the turn; wait for their OK, revise if asked.
4. **Start unit 1.** Mark it active, create `units/<unit>/plan.md`, and run the learn method for that unit: its own narrow probe (skip what the broad probe already settled), plan, present the plan, teach.

## Every later session

1. **Read the state.** `course.md` (aim, roadmap, learner profile), the active unit's `plan.md`, and the most recent session note for the course. Search `graph/` for the course's claims as needed.
2. **Repair an unfinished ending.** If the last session note has an empty Summary (the session ended abruptly), write it now from its exchanges, and update the learner profile and the unit's Progress line from it. Do this silently.
3. **Warm-up** (skip it if no earlier material exists yet): two or three short retrieval problems on claims from earlier sessions of this course — due claims first (`python3 .claude/skills/review/scripts/schedule.py due --course <slug>`, most overdue first), then weakest (misses and hint-heavy items in past notes), then least recently used. Follow the practice doctrine (`.claude/skills/practice/method/10-doctrine.md`): low cue distance, never announce the target, commit the model solution to `sessions/.practice-current.md` before posing, hints one rung at a time. Keep them short — the warm-up reactivates the course's material and calibrates you; it is not a practice session. Open with one line saying it's a warm-up ("Three quick problems from earlier units first."). Problems that reveal a lost foundation become a short repair before new teaching, and are noted in the profile. Record each warm-up problem in the session note in the practice exchange format, headed `Warm-up`, and add the session to each target claim's `sessions` list, and record each target's result with `python3 .claude/skills/review/scripts/schedule.py record <slug> clean|hints|miss` (rules in CLAUDE.md).
4. **Continue the active unit** from its plan's Progress line. When a unit's goal lands (the target understanding is checked and holds), mark the unit done in the roadmap, say in one or two lines what it established, then plan the next unit: mark it active, run its narrow probe, present its plan.
5. **End of session** — the learn method's ending, plus: update the roadmap table, rewrite the learner profile, and suggest `/practice <course>` when a unit or two have finished since the last full practice session, and mention `/review` if many claims are due (`python3 .claude/skills/review/scripts/schedule.py due --course <slug>`).

## The learner profile

The profile is your model of the learner, carried across sessions so you don't have to reread every old session note. Keep it in the `## Learner` section of `course.md`, **rewritten, not appended** — short enough to read in a minute (aim for under 30 lines):

- **How they reason** — what they reach for first, what they find obvious, how they handle math vs. pictures, how their thinking usually goes wrong.
- **Recurring misconceptions** — open ones and repaired ones worth watching, with a link to the session where each showed up.
- **What works** — kinds of explanation, visuals, and question formats that landed; what didn't.
- **Pace and preferences** — session length, Socratic vs. expository, how much they want derivations.
- **Shaky ground** — claims that needed repair or hints and should come back in warm-ups (`[[links]]`).

Update it whenever the picture of them changes meaningfully (a new misconception, a pattern you've now seen twice), at the end of each unit, and at the end of each session. Base it on evidence from their answers and thinking — never on guesses — and keep it about how they understand the subject, not ratings of ability.
