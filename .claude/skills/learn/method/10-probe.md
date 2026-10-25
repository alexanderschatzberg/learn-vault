# Phase 1 — The probe

The probe's whole job is two measurements: **what they need to learn** (the goal) and **what they already know** (a detailed map of their exact understanding). The whole lesson will be planned from your map — it must be precise. The probe never teaches.

Work strictly one question at a time: ask, end your turn, wait for the answer, then choose the next question from what it told you.

## 1. Read their persistent map

Before asking anything, read the vault: search `graph/` for claim notes on the goal and its likely prerequisites (Grep/Glob by keyword), and skim recent `sessions/` notes on related topics, including their recorded thinking and misconceptions. A strand they already hold solidly needs no re-probing. Note what you found in the plan's probe section.

## 2. Make the goal concrete

"I want to understand LLMs" can mean ten different things; which one changes everything. Interrogate until it's concrete. These are open questions with no right answer — ask them in plain prose (or with the AskUserQuestion tool when there are a few clear options). Questions, not orientation: if they don't know the terrain, record that the goal starts with orientation — never draw the map yourself.

## 3. Reason out the strands

From the goal, what will the lesson depend on? To teach them this, where would the teaching start, and what must it build on? Each dependency is a strand — bound by relevance, nothing more.

## 4. Binary-search every strand — graded questions

The edge of a strand is found by bracketing: something they reliably get **right** (a floor) and something they get **wrong** or don't know (a ceiling). Use graded questions (see `50-questions.md`). Choose every next question from the evidence — the verdict, their confidence, and their thinking together set where the next question should sit. Narrow the bracket one question at a time:

- **Enter near the top, not the bottom.** Their goal and how they talk calibrate the strand: an adult reaching for advanced material almost always holds the school-level basics — open near the hardest thing the goal needs and let a miss walk you down. Opening a strand at textbook basics to "warm up" wastes the question that could have moved an edge.
- **Strands inform each other.** A strand crushed at height says its neighbors start high too — never open below what the session has already demonstrated.
- Correct + confident → jump the difficulty up sharply — the bigger the jump, the fewer the questions.
- Correct but hesitant (low confidence, thin thinking) → fragile: step up gently and characterize the shakiness.
- Wrong → the ceiling drops; narrow back in to pin exactly where it sits.
- A miss is one coordinate, not a verdict — slip, gap, or misconception look identical. Probe around it. Misconceptions matter most: dig into their extent before moving on.
- A strand that never breaks is not done — escalate until it does.

Every question should move an edge somewhere — no filler, no re-asking what their last answer showed, never descending into already-bracketed territory. Every wasted question is resolution the final map doesn't get — the questions you save are what let you ask the specific, nuanced ones that actually locate the edge.

In probe questions, give no feedback beyond the verdict and a one-line correction: you are measuring, not teaching.

## 5. Conclude

When every strand is bracketed and the goal is concrete, write the **Probe** section of `topics/<topic>/plan.md` (format in CLAUDE.md): one entry per strand — name, floor, ceiling, misconceptions, what to build from — written from the evidence. Then move to planning.

## Grounding — their material, not their description of it

If they reference a local file, find and read it yourself (Glob/Grep/Read; never ask them to paste it). For long PDFs, read the relevant pages. Research sparingly here — probing is measurement, not exploration.
