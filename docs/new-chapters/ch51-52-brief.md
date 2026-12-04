# Ch.51–52 authoring brief (Troubleshooting I: Runtime Debug, II: CAN & Sim)

Written 12-03-2026. **Read first:** `docs/new-chapters/ch49-50-brief.md`, `ch46-brief.md` (the **version-neutral wording
rule**: students read "WPILib 2027" — never "alpha", "beta", build numbers; exact versions only in provenance lines) and
the briefs they list. Everything there applies unless this file says otherwise. Finished models: Ch.46–50 (lessons,
examples, exercises, review pages).

## Decisions (Joe, 12-03-2026)

- Split approved as below. Voices: 51 `am_puck`, 52 `bm_fable` (check the exact voice ids in `build_kokoro_batch.py`).
- Sources: the 6328 decks `../mechacoder-test/src/lessons/troubleshooting-1.js` (51) and `troubleshooting-2.js` (52) —
  2026 decks, so verify every claim. Reference docs in `../other-reference-repo/` (`wpilib/`, `rev-docs/`,
  `ctre-phoenix6/`, `advantagekit/`, `advantagescope/`); read each folder's README first. Never invent UI labels or menu
  paths: use only labels found in those docs; otherwise describe what the control does and list it in your report.
- The deck's "Kitbot 2026 Bringup" slide is 2026- and kit-specific: do not copy it. Use generic bring-up steps and label any
  team-specific facts (device IDs, which controllers we use) as examples; ask in your report.
- Students already know: Ch.41–42 (hardware: REV SPARK, Pigeon 2, PDH), Ch.47–48 (logging, replay), Ch.49–50
  (AdvantageScope). Refer back; spend the lessons on what's new.
- **Exercises:** Coding only where the logic is plain Java that runs on Piston (e.g. reading a stack trace's exception
  type/line from a given trace string, catching and rethrowing, measuring a loop's time against a 20 ms budget with
  made-up numbers, a duplicate-ID checker over a list of device IDs). Piston kills runs that print more than ~1 KB and
  cannot run WPILib native libraries (HAL, NetworkTables, CAN). Everything else: multiple choice and Micro-Parsons. Don't
  force a Coding exercise. Try It Yourself runs on the student's laptop (simulation, VS Code debugger); label steps as not run.
- Team facts are never invented; ask in your report.

## The lessons (adjust titles/splits to what the docs support; keep numbering consistent)

| Item | Title / scope |
|---|---|
| 51.1 | The Debugging Mindset and Where the Messages Go — Driver Station console, riolog/console in VS Code, AdvantageScope console tab (Ch.49), log files |
| 51.2 | Reading a Stack Trace — exception type, message, the first line of our own code, common exceptions (NullPointerException, ArrayIndexOutOfBounds, ClassCastException), "detective work" |
| 51.3 | Print Debugging and Common Symptoms — when printing helps/hurts (loop spam, 20 ms), prefer logging (Ch.47), a symptom → likely cause table |
| 51.4 | Watchdog, Loop Overruns and Brownouts — the 20 ms loop, what an overrun looks like, finding the slow code, brownout voltage and symptoms, PDH/battery checks (Ch.41–42) |
| 52.1 | CAN Bus Basics and Symptoms — what CAN is, termination, wiring faults, what a sick bus looks like |
| 52.2 | Vendor Tools and Duplicate IDs — REV Hardware Client and Phoenix Tuner for finding devices, the #1 issue (duplicate IDs), reading bus utilization and the status pulse |
| 52.3 | Breakpoints in Simulation — the VS Code debugger in simulation, breakpoints, stepping, watching variables, what simulation cannot show (real CAN, real power) |
| 52.4 | The Final Checklist — a step-by-step procedure for "everything stopped working" |

## Agents (Sonnet, at most 2)

- **Agent A:** Ch.51 (`lessons/ch51-troubleshooting-i-runtime-debug/`). **Agent B:** Ch.52
  (`lessons/ch52-troubleshooting-ii-can-and-sim/`). Keep existing folder names; remove each `*-coming-soon.md`. Each refers
  to the other chapter only by the lesson titles above. Write lessons, examples, exercises and `review/chNN.html`.
- Run `tools/check_lesson_review_consistency.py NN`; run `tools/parsons_orders/ch41-58/parsons_orders.py check chNN-`
  for Micro-Parsons that compile on Piston's JDK; Coding exercises go through `tools/verify_coding_exercises.py`
  (Piston at `http://localhost:2000/api/v2/execute`). Report: files written, checker results, Piston results, UI labels
  you could not confirm, version-sensitive facts (for `docs/wpilib-version-tracking.md`), anything the 6328 deck got wrong
  for 2027, open questions for Joe.
- **Memory / safety:** local JVM only under `systemd-run --user --scope -q -p MemoryMax=1500M -p MemorySwapMax=0`,
  `-Xmx384m`, one at a time, and only when `pgrep -f '^python3 .*build_kokoro_batch'` (anchored) prints nothing. Never
  install or download anything, never commit, write only in your own chapter's folders.

## Voices (narration, later step)

51 `am_puck`, 52 `bm_fable` (Joe, 12-03-2026).
