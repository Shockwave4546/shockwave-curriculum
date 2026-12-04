# Ch.55–56 authoring brief (Flywheel & Simple State Coordination; Drivetrain I: Kinematics & Field-Relative Driving)

Written 12-04-2026. **Read first:** `docs/new-chapters/ch53-54-brief.md`, `ch51-52-brief.md`, `ch49-50-brief.md`, `ch46-brief.md`
(the **version-neutral wording rule**: students read "WPILib 2027" — never "alpha", "beta", build numbers; exact versions
only in provenance lines) and the briefs they list. Everything there applies unless this file says otherwise. Finished
models: Ch.43–45 (subsystems, IO layer), Ch.46 (field frame), Ch.53–54 (control; Coding exercises with plain-Java plants).

## Decisions (Joe, 12-04-2026)

- These are **new chapters, not from the 6328 deck**: sources are allwpilib source/Javadoc (read with `javap`/source as in
  Ch.51–54), `../other-reference-repo/` (read its README; `wpilib/`, `rev-docs/`, `advantagekit/`), and the wpilib-docs copy at
  `/tmp/claude-1000/wpidocs` if it still exists (cite its commit). Never invent UI labels; never state a number you did not check.
- **Drivetrain: swerve main path + a short differential intro** (Joe). Drivetrain I is the first of three drivetrain
  chapters (II: the swerve subsystem; Odometry & Pose Estimation after it; later, vision joins the pose estimator as a
  second sensor). **Do not teach odometry/pose estimation or the full swerve subsystem here** — point forward to them
  only by title ("Drivetrain II: The Swerve Subsystem", "Odometry & Pose Estimation").
- **Flywheel with simple state coordination** (Joe). Builds on Ch.53–54 (feedforward + PID; refer back by lesson title),
  Ch.43–44 (subsystem + IO layer), Ch.11 (enums), Ch.37–39 (commands/triggers). Intake and arm recipes are a later
  chapter: don't add them. SPARK onboard closed loop is the Ch.53 "Closed Loop on the Motor Controller (SPARK)" lesson;
  Ch.55's SPARK note just points back to it (no exercises on vendor code: needs real libraries, practice on the practice robot).
- 2027 field frame (Ch.46.1): center origin, +X toward the blue wall, +Y left, CCW positive; field-relative driving
  must use it. Refer back; don't re-teach.
- Voices: 55 `bf_emma`, 56 `af_jessica`.
- **Exercises:** WPILib classes that are plain Java run on Piston and drive real **Coding exercises** (test each with a
  tiny program first: `ChassisSpeeds`, `SwerveModuleState`/`SwerveModuleVelocity` (check the 2027 name), `SwerveDriveKinematics`,
  `DifferentialDriveKinematics`, `Rotation2d`, `Translation2d`, `PIDController`, `SimpleMotorFeedforward`, `Debouncer`,
  `MathUtil.applyDeadband`, `SlewRateLimiter` — which needs natives and will NOT run: text only). Use made-up plants
  and constants labeled as examples. Multiple choice + Micro-Parsons per lesson. Vendor/robot code and Try It Yourself on
  the practice robot or simulation: text only, steps labeled not run. Team facts (wheel sizes, module layout, gear ratios,
  which motors) are never invented: labeled example numbers; ask in your report.

## The lessons (adjust to what the sources support; keep numbering consistent)

| Item | Title / scope |
|---|---|
| 55.1 | Controlling Flywheel Speed — velocity as the setpoint, feedforward (kV) + a little P, why a flywheel is different from a position mechanism; units/RPM (Ch.34) |
| 55.2 | Ready to Shoot — tolerance, `atSetpoint`, debouncing, spin-up time, why "ready" must be stable not instantaneous; recovery after a shot |
| 55.3 | Simple State Coordination — an enum state machine (IDLE, SPINNING_UP, READY, FEEDING), transitions as methods/commands, what drives a transition, avoiding states that can't be left |
| 55.4 | The Flywheel as a Subsystem — IO layer (Ch.43), logging inputs/outputs (Ch.47), the SPARK note, putting it together |
| 56.1 | Chassis Speeds and a Differential Intro — `ChassisSpeeds` (vx, vy, omega), robot-relative frame, differential kinematics as the simple case |
| 56.2 | Swerve Kinematics — module states, `SwerveDriveKinematics`, desaturating wheel speeds, optimizing module angles; module layout in the 2027 frame |
| 56.3 | Field-Relative Driving — gyro heading, field-relative → robot-relative speeds, the alliance question (Ch.46.4), what goes wrong (gyro zero, sign/axis errors) |
| 56.4 | The Teleop Drive Command — joystick to speeds, deadband (Ch.39.2), squaring/scaling, slew limiting (text only if natives), the default command |

## Agents (Sonnet, at most 2)

- **Agent A:** Ch.55 → `lessons/ch55-flywheel-and-state-coordination/`. **Agent B:** Ch.56 →
  `lessons/ch56-drivetrain-i-kinematics-and-field-relative-driving/`. Folder names already exist with `NN.1-coming-soon.md`
  placeholders: delete them. Create matching `examples/` and `exercises/` folders with the same names. Each refers to
  the other chapter only by the titles above. Write lessons, examples, exercises and `review/chNN.html` (model the
  review page on `review/ch54.html`). Narration scripts are a later step.
- Checks: `tools/check_lesson_review_consistency.py NN`; `tools/parsons_orders/ch41-58/parsons_orders.py check chNN-` (WPILib's
  JDK on PATH as in earlier chapters); Coding exercises via `tools/verify_coding_exercises.py` (Piston
  `http://localhost:2000/api/v2/execute`; kills runs printing more than ~1 KB; no native libraries), each also against
  realistic wrong solutions. Report: files, checker results, Piston results (which classes ran), unconfirmed facts,
  version-sensitive facts (for `docs/wpilib-version-tracking.md`), anything in WPILib's docs that is wrong for 2027,
  open questions for Joe.
- **Memory / safety:** local JVM only under `systemd-run --user --scope -q -p MemoryMax=1500M -p MemorySwapMax=0`,
  `-Xmx384m`, one at a time, only when `pgrep -f '^python3 .*build_kokoro_batch'` (anchored) prints nothing. Never
  install or download anything, never commit, write only in your own chapter's folders.

## Voices (narration, later step)

55 `bf_emma`, 56 `af_jessica` (Joe, 12-04-2026).
