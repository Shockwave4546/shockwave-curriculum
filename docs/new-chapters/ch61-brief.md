# Ch.61 authoring brief (Aiming & Drive-to-Pose)

Written 12-05-2026. **Read first:** `docs/new-chapters/ch59-60-brief.md`, `ch57-58-brief.md`, `ch57-58-revisions.md`, `ch55-56-brief.md`
and the briefs they list (version-neutral rule: students read "WPILib 2027"; exact versions only in provenance lines). Everything
there applies unless this file says otherwise. **Read first as content:** Ch.53-54 (PID, feedforward, motion profiles), Ch.56-58
(kinematics, drive subsystem, pose estimator), Ch.59.3 and Ch.60 (vision), Ch.46.4 (alliance flip), Ch.37-39 (commands, triggers).
Refer back by title; don't re-teach.

## Decisions (Joe, 12-05-2026)

- A new chapter before Autonomous (Autonomous is now Ch.62-63; refer to it only by title: "Autonomous I", "Autonomous II").
  Don't teach autonomous routines or path following here.
- **4 lessons.** Voice: `bf_emma`.
- Team facts: REV MAXSwerve modules (Ch.57), Pigeon 2, SPARK MAX; driver button mapping changes each year (Ch.57.4). Scoring
  spots/targets are the made-up field of Ch.46 (no real game). Gains, tolerances and speeds are labeled example numbers; ask in report.
- 2027 field frame (center origin) everywhere; flip goal poses/targets for alliance (Ch.46.4), asked when used, never stored.

## Lessons (adjust to what the sources support; keep numbering)

| Item | Title / scope |
|---|---|
| 61.1 | Heading Lock — a PID on the robot heading with continuous input; driver keeps translating (field-relative, Ch.56) while rotation is automatic; omega clamp; face a fixed direction; the default-command handoff and cancel |
| 61.2 | Aiming at a Target — angle to a field point from the estimated pose (atan2, which side of the robot faces it) vs. camera yaw (59.3); when each works; moving while aiming (state it, don't teach shoot-on-the-move); freshness/no-target handling |
| 61.3 | Driving to a Pose — x, y and heading controllers on the estimated pose, speed limits, motion profile constraints (Ch.54; check which 2027 classes exist: `ProfiledPIDController`, `HolonomicDriveController` or successors), field-relative to robot-relative conversion, tolerances |
| 61.4 | Making It Driver-Safe — a command that finishes or holds, driver override/cancel, don't trust a bad pose (60.4), alliance flip, speed caps, logging goal vs. actual (49), testing on blocks/sim, what it can't fix (odometry drift) |

## Agent

One Sonnet agent. Folder `lessons/ch61-aiming-and-drive-to-pose/`, plus matching `examples/` and `exercises/` folders and
`review/ch61.html` (model on `review/ch60.html`). No narration. Exercises: Multiple Choice + Micro-Parsons per lesson, Coding where
plain Java / WPILib classes run on Piston (test each first; PIDController and the geometry classes run; kinematics doesn't).
Checks: `tools/check_lesson_review_consistency.py 61`; `tools/parsons_orders/ch41-58/parsons_orders.py check ch61-`;
`tools/verify_coding_exercises.py` (Piston `http://localhost:2000/api/v2/execute`; kills output >~1 KB), with realistic wrong
solutions. Sources: `../other-reference-repo/`, allwpilib class files as in earlier chapters, wpilib docs at `/tmp/claude-1000/wpidocs`
if present (read-only). Memory/safety rules as in the ch57-58 brief: never install or download dependencies, never commit.
Report: files, checker results, Piston results, unconfirmed facts, version-sensitive facts, docs errors, open questions for Joe.
