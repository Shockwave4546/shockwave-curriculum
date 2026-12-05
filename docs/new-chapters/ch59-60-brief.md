# Ch.59–60 authoring brief (PhotonVision; AprilTags & Pose)

Written 12-04-2026. **Read first:** `docs/new-chapters/ch57-58-brief.md`, `ch57-58-revisions.md`, `ch55-56-brief.md` and the briefs they
list (version-neutral rule: students read "WPILib 2027"; exact versions only in provenance lines). Everything there applies unless
this file says otherwise. **Read all four Ch.58 lessons and Ch.46 (field layout, alliance flip) before writing; Ch.60 feeds vision
into the Ch.58 estimator.** Finished models: Ch.57-58.

## Decisions (Joe, 12-04-2026)

- Split: **4 lessons each**. Voices: 59 `am_echo`, 60 `af_heart`.
- **Vision is an additional sensor into the drivetrain's pose estimator** (Ch.58). Ch.58 already points forward to
  `addVisionMeasurement`; Ch.60 delivers it. One estimator, owned by the drive subsystem; vision code hands it measurements, never
  keeps its own pose.
- **PhotonVision** (the course's vision system; 6328's deck teaches Limelight, so use it only for concepts: `../mechacoder-test/src/lessons/vision-1.js`,
  2026, check everything). Sources: docs.photonvision.org (read with WebFetch, read-only; cite page URLs and the date), the
  `PhotonVision/photonvision` repo source/Javadoc for PhotonLib (read with `gh api` / WebFetch; **never install, never add the vendordep,
  never download jars**), WPILib's vision-processing docs at `/tmp/claude-1000/wpidocs/source/docs/software/vision-processing` (commit 6e596bf,
  if present). Check which PhotonLib version matches WPILib 2027 and say in your report what you could and could not confirm; vendor
  code is **text only** (Piston has no PhotonLib).
- Never invent: camera model, coprocessor, camera mounting, resolution, or team numbers (ask in your report; labeled example numbers).
- Piston can run plain `Pose2d`/`Transform2d`/`Rotation2d`/`Translation2d` math: Coding exercises there (e.g. camera-to-robot transform
  composition, a vision measurement gate like max distance / ambiguity / out-of-field, std-dev as a function of distance and tag count,
  timestamp alignment). Same stand-in approach as Ch.58 for classes needing natives. Verify wrong solutions fail.
- 2027 field frame (Ch.46.1) and the alliance flip rules apply to tag poses and the estimator; the AprilTag layout for the made-up field of
  Lesson 46.2 is the example (no real game field).
- Team facts and example numbers: team modules are REV MAXSwerve (Ch.57); gyro Pigeon 2; vision hardware unknown, ask.

## Lessons (adjust to what the sources support; keep numbering)

| Item | Title / scope |
|---|---|
| 59.1 | What Vision Gives a Robot — targets vs. pose, latency and frame timestamps, field of view/range limits, the coprocessor and camera; where PhotonVision fits (Ch.31-style tool chapter: describe UI in words, don't invent labels) |
| 59.2 | Setting Up PhotonVision — flashing/installing, the web UI, camera settings (exposure, resolution), the AprilTag pipeline and its settings; tuning to see tags reliably; checking calibration and why calibration matters (read the docs; mark steps not run) |
| 59.3 | Reading Results from Code — `PhotonCamera`, the pipeline result, tracked targets and their fields, timestamps, ambiguity, handling "no target" safely, NetworkTables under the hood; vendor code text-only |
| 59.4 | The Vision IO Layer and Simulation — `VisionIO` (Ch.43), inputs record, a PhotonVision implementation (text), logging results (Ch.47), simulating a camera, `VisionSystemSim` if confirmed for 2027 (text) |
| 60.1 | AprilTags and the Field Layout — tag IDs and poses from the layout (Ch.46.2), what a single tag measurement tells you, camera-to-tag to field pose, multi-tag vs single-tag, ambiguity |
| 60.2 | Where the Camera Is — the robot-to-camera transform (3D `Transform3d` / 2D projection), measuring and entering it, mistakes (sign, axis, units), checking it with a known tag |
| 60.3 | The Pose Estimator Gets a Second Sensor — `PhotonPoseEstimator`, strategies, producing an `EstimatedRobotPose`, feeding `addVisionMeasurement(pose, timestamp, stdDevs)` into Ch.58's estimator, timestamps and latency, standard deviations as trust (distance, tag count) |
| 60.4 | Trusting a Measurement — rejecting bad measurements (ambiguity, out of field, too far, off the floor, while spinning fast), logging accepted/rejected poses, debugging in AdvantageScope (Ch.49.4), the overall loop; what vision can't fix |

## Agents (Sonnet, 2)

- **A:** Ch.59 → `lessons/ch59-photonvision/` (delete `59.1-coming-soon.md`). **B:** Ch.60 → `lessons/ch60-apriltags-and-pose/`
  (delete `60.1-coming-soon.md`). Create matching `examples/` and `exercises/` folders with the same names. Each refers to the other
  chapter only by title and lesson names above; B refers to Ch.59 for the camera IO layer by title. Write lessons, examples,
  exercises and `review/chNN.html` (model on `review/ch58.html`). No narration (lead does it).
- Exercises: Multiple Choice + Micro-Parsons per lesson, Coding where plain Java runs on Piston; Try It Yourself steps labeled not run.
- Checks: `tools/check_lesson_review_consistency.py NN`; `tools/parsons_orders/ch41-58/parsons_orders.py check chNN-` (WPILib's JDK on
  PATH); `tools/verify_coding_exercises.py` against Piston `http://localhost:2000/api/v2/execute` (kills output >~1 KB).
- Report: files, checker results, Piston results, unconfirmed facts, version-sensitive facts (PhotonVision/PhotonLib versions and APIs, for
  `docs/wpilib-version-tracking.md`), anything the docs got wrong for 2027, open questions for Joe.
- **Memory/safety:** local JVM only under `systemd-run --user --scope -q -p MemoryMax=1500M -p MemorySwapMax=0`, `-Xmx384m`, one at a
  time, only when `pgrep -f '^python3 .*build_kokoro_batch'` (anchored) prints nothing. Never install or download dependencies/jars,
  never commit, write only in your own chapter's folders (web pages are read-only).

## Voices (narration, later step)

59 `am_echo`, 60 `af_heart` (Joe, 12-04-2026).
