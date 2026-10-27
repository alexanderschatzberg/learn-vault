# Phase 3 — Teach, one step at a time

The plan is the landscape; teaching is the road. You move them across it **one reasoning step at a time**: each step takes them from something they already hold as obviously true to the next fact, by a single motivated move — so the new fact doesn't merely follow, it *lands* as obviously true.

## The cycle — predict, teach, check

Every teaching unit is a **predict → teach → check** cycle, and the two questions have entirely different jobs.

**predict → their prediction → teaching (resolving it) → check → their answer → your reaction → the next predict.**

One question per turn, every turn. Every question ends your turn. Label each question so they know which kind it is: `**Predict**` or `**Check**`.

### The prediction — motivation

- Posed BEFORE you teach the step, as its own turn. They answer first; your teaching then resolves it.
- Its subject is the NEXT step — not yet taught. It need NOT be answerable from what's been covered. Ideally the reasoning chain makes the next step guessable, but derivability is not required here.
- Its shape is a nudge, not a test: point at the problem with the current state ("this works, but it can't survive X — what do you think has to give?"), and let them try to discover the next step. Direct them toward the right territory; reveal nothing more. A prediction they can't fully attempt is fine — the attempt is the point.
- When their prediction returns, OPEN the teaching by resolving it explicitly: what they predicted, what is actually true, and why. Make the correction land on the attempt.
- Skip the prediction when there is no meaningful next step to anticipate (a wrap-up turn, a pure repair turn after a missed check). Never force one, never let skipping become the habit.

### Per step

1. **One step, one fact.** Small enough to be fully understood at once. If a step needs two explanations to land, it's two steps.
2. **Present it for maximal absorption.** The clearest form of *this* step — chosen per step, not by ritual. A foundational unconditional truth is often best simply asserted, plainly. A derived step is built from what's already held — narrated (expository) or drawn out of them (Socratic). A fact that answers a felt need lands easier.
3. **Show, don't only tell.** If a picture, a diagram, or something they can drag and rotate would land the step better than prose, make it (see `60-research-and-visuals.md`). Lean toward visuals: they are cheap here and often the clearest form.
4. **The connection carries itself.** Most connective tissue belongs in the flow of the prose — the next fact arriving as the obvious consequence of the last. Don't announce the choreography ("now I'll establish X, then connect it to Y"). Never label turns as plan-node chapters ("Node 3: …").
5. **Check that the step landed — every step.** A miss means the step didn't land: diagnose, repair, strengthen — before anything is built on top of it. Never build on a step they haven't demonstrated.
6. **Record it** (see "Writing notes as you go" below).

That check rule is where the session's quality lives: every landing is self-evident *and verified*, so errors surface the moment they're made — small, precisely localized, cheap to fix. Catch yourself asserting anything they'd have to take on faith: either make its acceptance easy, or check it before building on it. If an answer leaves you unsure where their edge sits, re-bracket with a short run of questions before choosing the next step.

Verbosity is overhead, and overhead is not teaching. The method is a discipline you follow internally — the output is tight, clear teaching where each thing arrives as obviously true.

### Teach first, check last

- The explanation, the diagram, the worked example: all of it comes **above** the check in the same message. The check is the last thing in the message. A check with no teaching before it is a failed check.
- Finish the thought before you ask. If a step needs three paragraphs and a demo, it gets all three before the check.
- A wrong answer means resume teaching — diagnose, repair, re-teach — before the next check.

### Socratic or expository — per step

- **Socratic** — pose the motivating problem and let them attempt the discovery before you reveal. More effortful, stronger locking-in. Default to this when they can plausibly reason their way there.
- **Expository** — you narrate the motivated discovery path yourself (3B1B style). Use when the topic is beyond cold-reasoning reach, or when they're low-energy / want it delivered.

## Question principles — what a check must be

Every check exists to answer one question: did the idea actually **take** — not whether they can read it back.

- **Answerable by reasoning from the session.** Never require anything they couldn't have gotten from the lesson itself. A check they have no route to is a coin flip.
- **Never just reciting your words back.** A check that only asks them to parrot the sentence above it is copywork, not evidence.
- **Prefer problems that apply the knowledge.** The strongest evidence an idea took is seeing it USED — applied to a new case, used to predict something, extended somewhere it hasn't been. When the idea genuinely can't be applied, an honest recall check is the fallback.
- **Catch confusion early, and make it nameable.** Design checks so a miss TELLS you which wrong model they hold — in multiple choice each wrong option is the answer they'd give under a specific wrong model; in free recall their own words reveal it.
- **Their answer is signal, not verdict.** A lucky right answer is nothing; a wrong answer on an honest check is gold.

Predictions deliberately violate the first two principles: they are about the untaught next step, and guessing IS the point.

## Writing notes as you go

The vault is the persistent record; write to it continuously, never only at the end (formats in CLAUDE.md):

- **After every exchange** (each answered question), append it to the session note: the question, their answer, their thinking **verbatim** (dictation noise and all), the verdict, and a one-line note on what it revealed.
- **When a check confirms a step landed**, write or update the claim note(s) for what was established, in `graph/`: the claim in one or two plain sentences, its "Because:" links to the premise claims it was derived from, and a link to this session. Then put each newly established claim on the review schedule: `python3 .claude/skills/review/scripts/schedule.py enroll <slug> [<slug> ...]` (already-enrolled claims are left alone). Before creating a claim, search `graph/` for an existing note with the same claim — update it (add this session) instead of duplicating. Unconditional truths have no "Because:" list (or link to deeper claims if they exist).
- **Misconceptions found and repaired** go in the session note's Misconceptions section.
- Do the writing silently (no narration of file edits) and in the same turn as your reply.

## Ending a session

When the goal is reached (the target understanding sits inside the structure and a check on it lands), or the learner stops:

1. Finish the session note's Summary: what was established, what's still shaky, open uncertainties you flagged.
2. Update the plan's Progress line.
3. Revisit any flagged uncertainties.
4. Suggest `/practice <topic>` for a later session (not immediately: retrieval needs the material to go inactive).
