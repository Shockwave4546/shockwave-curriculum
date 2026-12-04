# Ch.57–58 authoring brief (Drivetrain II: The Swerve Subsystem; Odometry & Pose Estimation)

Written 12-04-2026. **Read first:** `docs/new-chapters/ch55-56-brief.md` and the briefs it lists (version-neutral rule: students
read "WPILib 2027", never alpha/beta/build numbers; exact versions only in provenance lines). Everything there applies unless
this file says otherwise. Finished models: Ch.55 (mechanism subsystem + IO layer), Ch.56 (kinematics, field-relative, teleop
command: **read all four Ch.56 lessons first; Ch.57 builds directly on them, refer back by title, don't re-teach**).

## Decisions (Joe, 12-04-2026)

- Split: **4 lessons each**. Voices: 57 `am_puck`, 58 `bm_fable`.
- **SPARK MAX / REVLib is the concrete vendor** (memory: project_controller-neutral-spark-max). Real REVLib 2027 code for the
  module IO (drive + turn motors, absolute encoder); say once that other vendors' APIs differ; don't name/compare other products.
  Vendor code is text only (needs real libraries); concepts general. Never state a REVLib name you did not check in `../other-reference-repo/rev-docs/`.
- **Ch.58 sets up vision**: pose estimator takes vision measurements in Ch."AprilTags & Pose" (Ch.60). Teach the
  `addVisionMeasurement` *hook* only as a pointer by title; don't teach vision. Drivetrain I told students odometry is Ch.58.
- 2027 field frame (Ch.46.1): center origin, +X toward blue wall, +Y left, CCW positive. Gyro heading, starting pose and the
  alliance question must use it.
- Team facts (module size, gear ratios, CAN IDs, offsets, speed limits, which gyro) are never invented: labeled example numbers;
  list questions for Joe in your report. Gyro: say the gyro is a sensor behind an IO interface; don't commit to a product beyond what
  the docs support (Pigeon 2 appears in Ch.41-42 already).

## Lessons (adjust to what the sources support; keep numbering)

| Item | Title / scope |
|---|---|
| 57.1 | A Swerve Module and Its IO Layer — one module = drive + turn motor + absolute encoder; `ModuleIO` interface, inputs record, SPARK MAX implementation (text), sim implementation, zeroing offsets (Ch.43 IO layer) |
| 57.2 | Controlling One Module — turn position loop with continuous input, drive velocity (FF + P; Ch.53), optimize/cosine-scale (from 56.2), the `Module` class tying IO to a setpoint |
| 57.3 | The Drive Subsystem — four modules, kinematics + desaturate (56.2), `runVelocity(ChassisVelocities)`, logging setpoints/measured states (Ch.47), stopping in an X pattern |
| 57.4 | Driving It — wiring the Ch.56.4 teleop default command to the subsystem; sim run; first-drive checklist (wheels up, module zeroing, direction checks) |
| 58.1 | What Odometry Is — integrating wheel motion + gyro heading into a pose; measured module positions vs velocities; `SwerveDriveOdometry`; why heading comes from the gyro |
| 58.2 | The Pose Estimator — `SwerveDrivePoseEstimator`, standard deviations as trust, update loop, the same class that will accept vision; the estimator as the one source of pose |
| 58.3 | Resetting and Showing the Pose — starting pose, `resetPosition`, gyro zero vs pose reset (Ch.56.3), logging `Pose2d` for the field view (Ch.49.4), alliance/start-position question (Ch.46.4) |
| 58.4 | Why Odometry Drifts — wheel slip, bumps, gyro drift, how errors accumulate, sanity checks (drive a square and come back), why a second sensor helps (Ch.60) |

## Agents (Sonnet, 2)

- **A:** Ch.57 → `lessons/ch57-drivetrain-ii-the-swerve-subsystem/` (delete `57.1-coming-soon.md`). **B:** Ch.58 →
  `lessons/ch58-odometry-and-pose-estimation/` (delete `58.1-coming-soon.md`). Create matching `examples/` and `exercises/`
  folders with the same names. Each refers to the other chapter only by the titles above. Write lessons, examples, exercises and
  `review/chNN.html` (model on `review/ch56.html`). No narration (lead does it).
- Exercises: Coding where plain Java runs on Piston (test each class with a tiny program first: `Pose2d`, `Twist2d`,
  `Rotation2d`, `SwerveModulePosition`, `SwerveDriveOdometry`, `SwerveDrivePoseEstimator` and `SwerveDriveKinematics` likely need
  natives/EJML and will NOT run: report which ran; use your own small plain-Java stand-ins as in Ch.53-55 where useful, e.g. a hand-rolled
  integrator, a turn-wrap / shortest-path helper, a module-offset calculation). Each Coding exercise verified against realistic wrong
  solutions. Multiple Choice + Micro-Parsons per lesson. Try It Yourself steps labeled not run.
- Checks: `tools/check_lesson_review_consistency.py NN`; `tools/parsons_orders/ch41-58/parsons_orders.py check chNN-` (WPILib's JDK on
  PATH); `tools/verify_coding_exercises.py` against Piston `http://localhost:2000/api/v2/execute` (kills output >~1 KB).
- Report: files, checker results, Piston results (which classes ran), unconfirmed facts, version-sensitive facts (for
  `docs/wpilib-version-tracking.md`), anything WPILib/REV docs got wrong for 2027, open questions for Joe.
- **Memory/safety:** local JVM only under `systemd-run --user --scope -q -p MemoryMax=1500M -p MemorySwapMax=0`, `-Xmx384m`, one at
  a time, only when `pgrep -f '^python3 .*build_kokoro_batch'` (anchored) prints nothing. Never install or download anything, never
  commit, write only in your own chapter's folders.

## Voices (narration, later step)

57 `am_puck`, 58 `bm_fable` (Joe, 12-04-2026).
