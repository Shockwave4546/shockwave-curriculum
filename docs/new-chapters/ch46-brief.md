# Ch.46 authoring brief (Robot Architecture: Field Constants) + the 33.1 field-origin fix

Written 12-01-2026. **Read first:** `docs/new-chapters/ch44-45-brief.md` and the briefs it lists. Everything there
applies unless this file says otherwise. Finished models: Ch.43–45 and Ch.33 (geometry, which this builds on).

## Decisions (Joe, 12-01-2026)

- **Version-neutral wording (new course rule).** Lesson, example, exercise and review text says "WPILib 2027" (and
  "REVLib 2027", "AdvantageKit 2027") — **never "alpha", "alpha 8", build numbers or "the alpha-8 source"** in what
  students read. Exact versions go only in the provenance lines ("Derived from…", `outlineRef`) and in
  `docs/wpilib-version-tracking.md` (list them in your report). Caveats that only matter while WPILib is in alpha go in
  your report, not the lesson.
- **The 2027 field coordinate system** (WPILib PR #9590, merged 11-07-2026, after the current alpha; it will be in the
  next release; the 2027+ game manuals adopt it): **origin at the center of the field, on the floor; +X points toward
  the blue alliance wall; +Y points left when facing +X; +Z up; counter-clockwise positive; heading 0 faces +X.** This is
  rotated 180° from 2026 and earlier (origin at the blue wall's right corner, +X away from blue). Teach the 2027
  system as *the* system; mention the old one only so students can read older code, tutorials and logs (and warn that
  poses published to dashboards don't say which system they use). Sources: `Pose2d` class doc and
  `fields/src/main/java/org/wpilib/fields/Field.java` on `wpilibsuite/allwpilib` **`main`** (read with `gh api
  repos/wpilibsuite/allwpilib/contents/<path>?ref=main`), PR #9590 description (`gh pr view 9590 --repo
  wpilibsuite/allwpilib`). The captured `coordinate-system.rst` docs page still shows the old system — say so in your
  report, don't follow it.
- **A small made-up field** (Joe): invent a simple field (e.g. 16 m × 8 m, a few AprilTags with round-number poses, a
  couple of scoring spots), labeled as an example, in the 2027 coordinate system. No real game, no 2026 field.
- **Alliance flip with a center origin** is simple math: for a *rotated* field (red's side is blue's side turned 180°),
  `(x, y, θ) → (−x, −y, θ + 180°)`; for a *mirrored* field, `(x, y, θ) → (−x, y, 180° − θ)`. Check both by running them
  on Piston with `Pose2d`/`Translation2d`/`Rotation2d` (those run there). Note: Piston's jars are the current alpha, whose
  `Field` class still uses the old origin — so `Field`/AprilTag-layout loading code is **text only** (checked against
  `main`), and Coding exercises use plain `Pose2d` math and your own small tag table.
- Asking the Driver Station for the alliance needs native libraries: text only (verify the 2027 call name in source,
  e.g. `MatchState.getAlliance()` from the docs' snippet — confirm it exists on `main`). Re-check the alliance, don't
  read it once (Ch.33.1 already says this).

## The lessons

| Item | Title / scope |
|---|---|
| 46.1 | Why Centralize Field Geometry? and the 2027 Field Coordinate System — one source of truth; center origin, axes, what changed from 2026 |
| 46.2 | The AprilTag Field Layout — what a layout is (tag ID → 3D pose), WPILib's `Field` class and layout files, `getTagPose`, origin options; the made-up field's tags |
| 46.3 | Grouping and Using Field Constants — a `FieldConstants` class (nested groups, units from Ch.34, derived values), using it from subsystems and commands (Ch.45 constants rules) |
| 46.4 | The Alliance Flip — rotated vs. mirrored fields, flipping poses with a center origin, when to flip (once per use, not stored), checking the alliance safely |

## Also: fix Lesson 33.1 "Where the Field Origin Goes"

`lessons/ch33-wpilib-geometry/33.1-the-field-coordinate-system-and-rotation2d.md` still describes the 2026-era choices
("always blue origin" / alliance-relative). Rewrite that section (and its key takeaway line, plus the matching parts of
`review/ch33.html`, `examples/ch33-*/33.1-*`, `exercises/ch33-*/33.1-*` if they mention it) to the 2027 standard in a
short paragraph, pointing forward to Ch.46.4 for the flip. Keep the review page consistent
(`tools/check_lesson_review_consistency.py 33`). In your report, list every narration beat in
`narrated-lessons/_build/ch33/lesson_33_1.py` whose screen or speak text you changed (you may edit those beats; the lead
re-voices them).

## Agent

One Sonnet agent: Ch.46 (`lessons/ch46-field-constants/`, keep the folder name; remove `46.1-coming-soon.md`) plus the
33.1 fix. Memory rules as in the ch44-45 brief (check `pgrep -f '^python3 .*build_kokoro_batch'`, anchored). Never
install or download anything; never commit. Report: files written/changed, checker and Piston results, version-sensitive
APIs (for the tracking doc), open questions for Joe.

## Voices (narration, later step)

46 `am_puck` (Joe, 12-01-2026).
