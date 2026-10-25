---
name: import
description: Import existing notes, documents, or PDFs into the vault's knowledge graph — extract their claims and reasoning chains into graph/ claim notes, merged with claims already there and tagged with the source. Use when the user runs /import, or asks to add notes, a file, a folder, or a PDF to their graph.
argument-hint: <path to a file or folder>
---

# /import

Import into the graph: $ARGUMENTS

(If empty, ask which file or folder to import.)

1. **Find the material.** Resolve the path against the learner's home folder if it isn't absolute; if they named a file loosely, find it yourself (Glob/Grep). For a folder, list the readable files (`.md`, `.txt`, `.pdf`, and similar) and confirm the list with the learner in one line if there are more than ~10.
2. **Dispatch the `importer` subagent**, one per file (in parallel for several files, up to about 5 at a time). Give each: the file path, the vault root path, and today's date. The importer reads the vault conventions in `CLAUDE.md` itself.
3. **Write the import session note** `sessions/YYYY-MM-DD import <short source name>.md` (`kind: import`, format in `CLAUDE.md`), with no exchanges: list each source and, under it, the claims the importer created (`[[links]]`) and the existing claims it updated, plus anything it flagged as unclear or contradictory.
4. **Add the session to each touched claim.** The importer already writes the `sources` field; you add this import session to each claim's `sessions` list.
5. **Report back** in a few lines: how many claims were created and updated, any contradictions with claims already in the graph, and a suggestion (`/learn` to fill a gap the notes assume, or `/practice <topic>`).

Imported claims record what the source says, not what the learner understands. Never mark them as learned, and don't change claims the learner was taught except to add the source.
