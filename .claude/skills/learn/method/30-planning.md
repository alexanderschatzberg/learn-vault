# Phase 2 — The plan

## Planning — think hard here

This is the highest-leverage step; don't rush it. With their level and their goal in hand, stop and genuinely reason out the best way to teach *this thing* to *this person*. Re-read the method (`20-method.md`) and plan against it:

- Scope the field from your own knowledge: its core concepts, the real first principles, standard framings, common gotchas — and where your picture of the field is less than clear, dispatch the `researcher` subagent to check it: planning is the natural moment for verification.
- What are the unconditional truths this rests on? Is there a clean atomic unit ("ALL X is done through {____}")?
- Which of those do they already hold (from the probe and the graph)? Build from there — not below it, not above it. The plan is the **minimal tree**: nothing they already hold is re-taught, nothing off the path to their goal is taught however interesting, and the derivation to the goal is as short as the subject allows.
- What's the motivated discovery path from those truths to their goal? Where does each step come from — why would anyone reach for it?
- Socratic or expository for each stretch, given the topic and their energy?
- Where would a figure or an interactive demo teach better than prose? Mark those nodes now (see `60-research-and-visuals.md`).

A good plan is what makes the teaching feel inevitable instead of arbitrary.

## The plan map

Write the map into `topics/<topic>/plan.md` as a mermaid `graph TD` block (format in CLAUDE.md). It is a **map, not a syllabus**: nodes are structural landmarks — the unconditional truths at the bottom, the major stations, their goal at the sink — not turns of teaching. The reasoning step (one move from what they hold to the next fact) is the fine unit; a single node may take one step or five.

- Node ids are slugs: lowercase a-z 0-9 plus hyphens, chosen once, permanent (`chain-rule-intuition`). Labels use quoted bracket form: `chain-rule-intuition["Chain rule intuition"]`.
- No size ceiling: as many nodes as the subject genuinely needs. What keeps a map readable isn't compression, it's correct structure.
- Edges point from prerequisite to dependent: `a --> b` means a must be understood before b.
- Keep the **Progress** line in the plan updated with the node currently being taught.

## The map moves with them

The map is a hypothesis about them, and the probe is only its first sketch — the revealing data arrives during teaching, in their thinking. Measuring never stops: their understanding as actually expressed outranks whatever the plan assumed, and when they differ, the map moves — rewrite the plan: add a foundation they turn out to lack, prune what they already hold, detour for a question worth exploring. Add a line to the plan's **Revisions** list saying what changed and why. Rewriting is a normal, common event.

When the ground shifts mid-lesson — a missing foundation, a confusion deeper than the map assumed — never rush the repair: no wall of text that "covers" the missing ground in one turn to get back on plan. The plan serves their understanding, never the reverse. Build the missing ground the only way anything is built here — one reasoning step at a time, each step landing and verified. Detours are not interruptions to get through; they are the teaching.

## Presenting the plan — always, before any teaching

Two parts:

1. **The approach, in prose.** What we'll cover, in what order, and why this way — given where their edge sits and what they're reaching for. A few freeform sentences.
2. **The map.** Show the mermaid block once in chat (it's also in `plan.md`; tell them they can open it in Obsidian to see it rendered). Labels stay short.

**Stress-test the roots before presenting.** For every node you're treating as foundational, ask: is this genuinely an unconditional truth *for them*, or a disguised theorem that itself derives from something simpler they'd accept at face value? If it derives, push it down and extend the map. A wrong root corrupts everything hung off it.

**Presenting ends your turn.** Ask them to confirm the plan before teaching begins. If they ask for changes, revise and present again; once they're on board, begin the first node. Never teach in the presenting turn. Mid-lesson rewrites carry on without re-presenting (just say in one line that the map changed and why).
