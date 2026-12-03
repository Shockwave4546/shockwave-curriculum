# Ch.49–50 authoring brief (Debugging & Visualization: AdvantageScope I, II)

Written 12-03-2026. **Read first:** `docs/new-chapters/ch47-48-brief.md`, `ch46-brief.md` (the **version-neutral wording rule**: students
read "AdvantageScope 2027" — never "alpha", "beta", build numbers or "the beta source"; exact versions only in provenance
lines) and the briefs they list. Everything there applies unless this file says otherwise. Finished models: Ch.46–48
(lessons, examples, exercises, review pages) and Ch.31 (a chapter about a desktop tool, with no code to run).

## Decisions (Joe, 12-03-2026)

- **AdvantageScope 2027** (first 2027 beta, `v27.0.0-beta-1`, 11-25-2026). Docs captured at
  `../other-reference-repo/advantagescope/v27-beta-1/` (36 pages — read the README there; images are not captured).
  Source for checking claims (UI labels, defaults): `/tmp/claude-1000/ascope27/` (reference only; never build or run it).
  The 6328 deck files (read only; 2026, so check everything): `../mechacoder-test/src/lessons/advscope-1.js` (49),
  `advscope-2.js` (50).
- **Ch.49 builds on Ch.47–48** (the logs students already make: AdvantageKit logs, `RealOutputs/...`, replay output
  logs `..._sim.wpilog`) and Ch.46 (the field coordinate system). Refer back; spend the lessons on what's new.
- **The 2027 field coordinate system is AdvantageScope's default for 2027 fields** ("Center/Red (Systemcore)": origin at
  the field center, +X facing away from the red alliance wall = toward the blue wall; this matches Lesson 46.1). Teach it as
  *the* system and mention the older "Blue Wall" system (2023–2026 default) only so students can read old logs/tutorials;
  AdvantageScope shows alerts for coordinate-system mismatches. Read `more-features/coordinate-systems.md`.
- **Tuning paths:** Ch.47's agent noted that with AdvantageKit the tunable path is `/Tuning/...` (`LoggedNetworkNumber`)
  while WPILib `Tunables` uses `/Tunables/...`. Read Lessons 45.2, 47.2 and 44.3, then
  `overview/live-sources/tuning-mode.md` and make Ch.49's tuning section consistent with both (what students will see in
  each setup).
- **No screenshots exist** (we can't run the app here): describe each tab in words, name only UI labels that appear in the
  captured docs or in the source (`/tmp/claude-1000/ascope27/src`, grep for the label), and never invent click paths. Where
  a label can't be confirmed, say what the control does instead and put it in your report. A mentor may add screenshots later.
- **Nothing here runs on Piston.** Exercises are **multiple choice**, plus **Micro-Parsons** where there is a real code
  order (e.g. the `Logger.recordOutput` / pose-logging code students write — plain-Java stand-ins as in Ch.47), and a
  **Coding exercise only if** the logic is plain Java that runs on Piston (test feasibility first with one tiny program: e.g.
  flattening a `Pose2d` list into the array AdvantageScope reads, or positioning an articulated component with
  `Pose3d`/`Rotation3d` — some 3D classes may need native libraries; say in your report what ran). Don't force one.
- **Try It Yourself runs on the student's own laptop** (Windows, macOS or Linux; AdvantageScope has installers for all
  three and WPILib's own installer includes it — check `overview/installation.md`): open a log from their own simulation
  run (Lessons 47.4 / 48.2), connect live to the simulation, etc. Label steps as not run.
- Team facts (which logs the team keeps, who installs what) are never invented: ask in your report.
- **Memory / safety:** Piston at `http://localhost:2000/api/v2/execute`. Local JVM only under `systemd-run --user --scope -q
  -p MemoryMax=1500M -p MemorySwapMax=0`, `-Xmx384m`, one at a time, and only when `pgrep -f '^python3 .*build_kokoro_batch'`
  (anchored) prints nothing. Agents never install anything (do **not** install or run AdvantageScope), never download
  dependencies, never commit. Write only in your own chapter's folders.

## The lessons (adjust titles/splits to what the docs support; keep the item numbering consistent)

| Item | Title / scope |
|---|---|
| 49.1 | What Is AdvantageScope, and Connecting to Data — what it is for; live sources (Systemcore, simulation) vs. log files; getting logs off the robot; navigation basics |
| 49.2 | Visualizing Variables — the sources list, the Line Graph tab (axes, units), Table, Statistics, Console, Metadata, Joysticks tabs |
| 49.3 | Logging What You Need to See — what to log for AdvantageScope (Ch.47.3's outputs): pose types and arrays, structs, naming, units; "log it before you need it" |
| 49.4 | The Field Tabs and Coordinate Systems — 2D and 3D Field, robot, ghost and trajectory poses, the 2027 coordinate system (Ch.46) |
| 49.5 | Analyzing a Match — the timeline, power and current analysis, gyro and rotation, tuning mode, a debugging walkthrough |
| 50.1 | Why Custom Assets? and the Types of Assets — robot models, field models, mechanism components |
| 50.2 | Importing Your Robot — the asset folder and config file, glTF conversion, where files go, AdvantageScope Lite uploads |
| 50.3 | Articulated Components — pose per component, zeroing, rotations about an axis, matching the robot's mechanisms (Ch.43–44's elevator/pivot) |
| 50.4 | Best Practices and Troubleshooting — model size and cleanup, naming, versioning assets in Git (Ch.29–30), common mistakes |

## Agents (Sonnet, at most 2)

- **Agent A:** Ch.49 (`lessons/ch49-advantagescope-i-visualization/`). **Agent B:** Ch.50
  (`lessons/ch50-advantagescope-ii-custom-3d-assets/`). Keep the existing folder names; remove each chapter's
  `*-coming-soon.md`. B refers to Ch.49 only by the lesson titles above.
- Run `tools/check_lesson_review_consistency.py NN`; run `tools/parsons_orders/ch41-58/parsons_orders.py check chNN-` for any
  Micro-Parsons that compile on Piston's JDK (text-only ones: check orders with a small script, as in Ch.47). Report: files
  written, checker results, Piston results, UI labels you could not confirm, version-sensitive facts (for
  `docs/wpilib-version-tracking.md`), anything the 6328 deck or the docs got wrong for 2027, open questions for Joe.

## Voices (narration, later step)

49 `bf_emma`, 50 `af_jessica` (Joe, 12-03-2026).
