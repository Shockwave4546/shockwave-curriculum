# Shockwave Curriculum

A learning platform for FRC programming.  The concept didn't solidify until seeing Mechanical Advantage (FRC 6328)'s lesson-deck ([`mechacoder-test`](../mechacoder-test)) — it's being built outward from there ever since.  So this is very much inspired by, and honestly borrowing generously from, their approach.

This repo holds the curriculum *content*: Team 6328's lesson structure combined with AP CS A content and other
sources into a sourced outline and the lessons written from it. The site that serves it, with in-browser code
checking, is a separate repo.

## The four repos

1. **[mechacoder-test](../mechacoder-test)** — Team 6328's existing static slide-deck app
   (`java-1.js`/`java-2.js` and friends), the starting point/inspiration for all of this. Frozen:
   never edited directly from this project.
2. **[csawesome-2026](../csawesome-2026)** — verbatim capture of CSAwesome2 (AP CSA Java), the
   primary content source. Frozen except for corrections.
3. **shockwave-curriculum (this repo)** — combines Repo 1's existing structure with Repo 2's
   (and Repo 4's) captured content into the outline, lessons and exercises.
4. **[other-reference-repo](../other-reference-repo)** — verbatim captures of other external
   sources (Oracle's Java Tutorials, WPILib's docs, another FRC team's public training guide)
   for topics CSAwesome doesn't cover at all.

## What's here

- **`OUTLINE.md`** — the source of truth. A plain-text chapter/item tree of the entire combined
  curriculum, with CSA/ORACLE/WPILIB/T5817 citations on every item, plus the reasoning behind
  every structural decision (why something moved, was dropped, was merged, is still open).
- **`curriculum-ledger.html`** — a published, formatted view of the same structure (numbers,
  names, existing/new status, source citations only — no rationale/prose, that all lives in
  `OUTLINE.md`). Synced from `OUTLINE.md` one-way: edit the outline first, then mirror the
  change here and republish. See the top of `OUTLINE.md` for the full sync-workflow rule.
- **`docs/exercise-authoring-conventions.md`** — the rules for authoring `examples/` (worked
  examples) and `exercises/` (Multiple Choice, Micro-Parsons and Coding) content: the complexity rubric,
  the Micro-Parsons fragment-count rule, and a record of specific corrections made and why —
  read this before authoring new chapters' worked examples or exercises.

## Current stage (as of 12-05-2026)

**Content is written for Ch.1-62 of 63.** Each chapter has lessons, worked examples, exercises, a review page and
narrated lessons (Kokoro TTS). Exercises are Multiple Choice, Micro-Parsons and, where plain Java can run, Coding.

- Ch.1-28: Java and design topics. Ch.29-62: FRC robot programming for WPILib 2027.
- **Ch.63 (Autonomous II: PathPlanner & Trajectories) is on hold** until PathPlanner supports Commands v3.
- Back burner: a Competition Day chapter, a capstone, and more mechanism recipes (intake, arm).
- The learning site (lessons, in-browser code checking, accounts) lives in
  [`shockwave-programming-academy`](../shockwave-programming-academy) and is deployed. Sections from Ch.29 on are
  staff-only until a mentor has reviewed them.
- Team decisions: `docs/team-decisions.md`.
- Mentor and student code review checklist: `docs/code-review-checklist.md`.
- Team rules (12-05-2026): an unknown alliance is treated as Red 1; every command has a period (Auto, Teleop or
  Anytime); opmodes start and end through the team parent class (Lesson 38.5).
- Version-sensitive facts, unconfirmed items and open questions: `docs/wpilib-version-tracking.md`.
  Per-chapter authoring briefs: `docs/new-chapters/`.

## Provenance & eventual open-sourcing

Every lesson file built from this outline carries a reference line back to its sources
— see `OUTLINE.md`'s "Provenance convention" section for the exact format. When this project
eventually goes open-source, full credit will go to every original source and inspiration —
Team 6328's own lesson deck, CSAwesome/Runestone, Oracle, WPILib, Team 5817, and any added
later — with Claude's role in the process documented transparently.
