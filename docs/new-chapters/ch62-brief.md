# Ch.62 authoring brief (Autonomous I)

Written 12-05-2026. **Read first:** `docs/new-chapters/ch61-brief.md` and the briefs it lists (version-neutral rule: students read
"WPILib 2027"; exact versions only in provenance lines). Everything there applies unless this file says otherwise.
**Read first as content (build on these, don't repeat):** Lessons 37.3 (auto routine from small commands, timeouts), 36.3 (choosers),
25.7 and the OpModes lesson (find it with grep "OpModes: One Class per Mode"), 38 (scheduler), 46.4 (alliance flip), 58.3 (start pose),
Ch.55 (flywheel states), Ch.61 (drive-to-pose, heading lock, start gate), Ch.47-49 (logging).

## Decisions (Joe, 12-05-2026)

- **No path library.** Autonomous II (PathPlanner & Trajectories, Ch.63) is on hold until PathPlanner supports Commands v3; Joe
  wants to stay with PathPlanner. Refer to it only by title; don't teach path following; don't mention Choreo.
- **4 lessons.** Voice `af_jessica`.
- Start pose: the team SETS the pose once at robot initialization and places the robot at the known start; no reset when auto starts (58.3).
- Team facts: REV MAXSwerve, Pigeon 2, SPARK MAX; field and spots are the made-up field of Ch.46 (no real game); all times, speeds and
  tolerances are labeled example numbers. Never invent the 2027 autonomous period length or game rules: verify or leave unstated.
- 6328 deck `../mechacoder-test/src/lessons/auto-1.js` for topics only (2026; check everything; time-based driving is a teaching
  contrast, not the recommended way).

## Lessons

| Item | Title / scope |
|---|---|
| 62.1 | How Autonomous Runs — the 2027 autonomous OpMode hook (verify the API in allwpilib), what the scheduler does at start and end, cancelling at teleop, what must be true before it starts (pose, gyro, mechanisms), start pose |
| 62.2 | Building Routines — compose drive-to-pose (61.3) and mechanism commands (55.3) into a routine; sequence/parallel/race/deadline in v3 form; timeouts and what to do when a step fails; reuse |
| 62.3 | Choosing a Routine — chooser (36.3), a safe default ("do nothing"/leave), start positions, alliance flip asked when used, showing the choice to the drive team, when the selection is read |
| 62.4 | Making It Reliable — simulate, log each step and the chosen routine, time budget, repeatability (battery, start placement, odometry drift), test plan on blocks and on carpet, failure review in AdvantageScope |

## Agent

One Sonnet agent. Folder `lessons/ch62-autonomous-i/` (delete `62.1-coming-soon.md`), matching `examples/`, `exercises/`, and
`review/ch62.html` (model on `review/ch61.html`). No narration. Exercises: Multiple Choice + Micro-Parsons per lesson, Coding where
plain Java / WPILib classes run on Piston. Checks, safety rules and report as in the ch61 brief.
