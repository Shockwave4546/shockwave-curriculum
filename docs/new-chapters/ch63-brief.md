# Ch.63 authoring brief (Autonomous II: Path Planning with Choreo)

Written 12-06-2026; Ch.63 itself (lessons, examples, exercises, review, narration) authored the same day. **Read first:** `docs/new-chapters/ch61-brief.md`, `ch62-brief.md` and the briefs they list (version-neutral rule: students
read "WPILib 2027"; exact versions only in provenance lines). Everything there applies unless this file says otherwise.
**Read first as content (build on these, don't repeat):** 57.3 (`Drive.runVelocity`), 58.1-58.3 (pose estimator, start pose), 46 (field,
alliance flip), 47-50 (AdvantageKit, AdvantageScope), 62.1-62.2 (autonomous opmodes and routines), 36.3 (choosers), 31.3/31.4 (simulation,
dashboards), 38 (scheduler).

## Decisions (Joe, 12-06-2026)

- **Choreo is the path tool.** Lessons say plainly that Choreo is the tool the team uses now. This can change: if the team adds options,
  chapters or sections are added; if it switches fully, these chapters are rewritten.
- **Do not wait for a release.** Write against today's ChoreoLib (Commands v3 build `choreo.commands3`, compiled from source until its Maven
  artifact is published) and update if the API changes. Recheck list: `docs/wpilib-version-tracking.md`.
- **Frame (revised by Joe, 12-06-2026): teach Choreo's own corner origin** (origin at the blue-alliance wall corner, +X toward red, +Y left; ChoreoLib mirrors for red with `fieldLength - x` and heading `PI - heading`). Put a clearly marked NOTE BLOCK in the lessons that use it listing how this differs from the 2027 center-origin frame (Ch.46) and that some flip/mirror step will almost always be needed (mirror vs rotate: Ch.46's field is rotated, Choreo's flip is a mirror). Choreo is expected to change when its updated code is released: keep the frame facts inside those note blocks so they are easy to update.
- **Students use their own Ch.57-58 drivetrain** (they have built or used swerve bases before this point). No provided reference drive.
- **Choreo app itself: rely on Choreo's own documentation** (link it); teach what students need, not every feature.
- **Simulation is the test bed.** Sim and real robot differ by one switch (the IO layer picks sim or real IO); the rest of the code is the same.
- Racing details (CAN IDs, gains, speeds) are labeled example numbers; they are not secrets and may appear in lessons.
- No AdvantageKit/AdvantageScope real-log deep dive here (Ch.47-50 own that); use AdvantageScope for plan-versus-actual in sim.

## Facts from the test project (`swerve-v3-test`, kept out of the lessons as a project; use them as facts)

- A path is only a path: it must be wrapped in a command inside an opmode (`AutoFactory`, `AutoRoutine`/`AutoTrajectory`). Only paths that
  have a routine registered appear as opmodes.
- ChoreoLib will not start a routine while the alliance is unknown (it mirrors paths for red). In simulation, set the alliance (Driver
  Station window or a dashboard control).
- Re-selecting the opmode reloads the path files (no need to restart the sim).
- **Never reset the gyro to start a path: reset the pose** (`poseEstimator.resetPosition(gyroNow, positions, startPose)`; 58.3 / 41.4). The
  sim-only mistake of forcing the simulated gyro made every second run start wrong.
- The path is one smooth timed trajectory through its waypoints, not stop-and-go legs.
- **Elastic cannot draw a `Pose2d` logged as a struct.** Its Field widget needs a plain `double[] {x, y, degrees}` topic with `.type`
  "Field2d". AdvantageKit logs structs, so students publish one extra array for Elastic. AdvantageScope reads structs directly; add the pose
  to each of its tabs (2D and 3D) separately.
- Elastic writes a chooser selection to `<topic>/tune`; a robot reading a custom chooser must accept it (the `Tunables` API does).
- Elastic 2027 has no Driver Station controls: the sim Driver Station window enables and selects opmodes.
- Debug method worth teaching: log what actually arrives before changing code.

## Lessons (7)

| Item | Title / scope |
|---|---|
| 63.1 | What a Path Is — waypoints versus the timed trajectory; constraints; the 2027 center-origin frame; why plan-versus-actual comparison matters |
| 63.2 | The Choreo App — waypoints, headings, constraints, events, saving the `.traj`; where Choreo's docs take over |
| 63.3 | From Path to Opmode — a path is not an auto; `AutoFactory`; the routine in an opmode; `followTrajectory` on the student's `Drive` (builds on `runVelocity`); alliance must be known; start pose set on selection (as 62.1) |
| 63.4 | Elastic in Depth — layouts, the Field widget, the plain-array pose, choosers, saving/loading a layout; Elastic as the driver dashboard |
| 63.5 | Testing in Simulation — run the opmode in sim; AdvantageScope plan-versus-actual (2D/3D tabs); reading what the robot did |
| 63.6 | Adjust and Iterate — gains, constraints, start pose; what error is normal; fixing one thing at a time |
| 63.7 | More Than One Path — several paths and routines, a short pointer to vision correction |

Items per lesson are defined when authored. Exercises: multiple choice and order-the-steps (no runnable Coding unless plain Java).
