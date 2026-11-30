# Ch.32–33 authoring brief (Unit Testing + WPILib Geometry)

Written 11-30-2026. **Read `docs/new-chapters/ch29-31-brief.md` first**: its Part B (lesson/example/exercise/review
format, content rules, verification) and Part C (narration scripts) apply here unchanged, except where this file
says otherwise. Ch.29–31 (`lessons/ch29-*` … `review/ch31.html`) are finished examples of the format, including the
`## Try It Yourself` section and how it sits in the review page.

## Decisions (Joe, 11-30-2026)

- **WPILib 2027** (alpha 8 for lessons). Java packages are `org.wpilib.*` (e.g. `org.wpilib.math.geometry`).
  2027 renamed constants: `Rotation2d.ZERO` (2026 code says `kZero`), `Translation2d.ZERO`, `Rotation2d.CCW_90DEG`, etc.
  Show the 2027 name; mention the 2026 name once as "older code/6328's deck say `kZero`".
- **Try It Yourself** stays (Ch.29–31 convention): concrete steps on their laptop, e.g. in a WPILib project.
- **Narration voices:** Ch.32 `af_jessica`, Ch.33 `bm_fable`. Max 90 words of speak text per beat. One lesson code
  block per `<pre class="code"><code>` box. No backslash, backtick or `${` in screens (see
  `docs/kokoro-tts-process.md`, "Screen gotchas").
- **Mentors approve and merge** pull requests (if PRs come up).

## The lessons

| Item | Title / scope |
|---|---|
| 32.1 | Why Test? — what a unit test is, why robot teams test, anatomy of a JUnit 5 test (`@Test`, `assertEquals(expected, actual)`, the `delta` tolerance for doubles) |
| 32.2 | Running Tests — `WPILib: Test Robot Code` (Command Palette), `./gradlew test`, reading PASSED/FAILED, the HTML report at `build/reports/tests/test/index.html`; the assertion toolbox (`assertTrue/False`, `assertNotNull`, `assertThrows`, …) |
| 32.3 | Testing Pure Logic — start with plain methods (math, unit conversions, state logic); a clean slate per test (`@BeforeEach`/`@AfterEach`) |
| 32.4 | Testing Subsystems — the Ch.20 IO layer: give the subsystem a fake IO and test its logic; WPILib's simulation approach from the captured page; what to test and what to skip; a short note that teams can run tests automatically on every pull request |
| 33.1 | The Field Coordinate System and `Rotation2d` — WPILib's coordinate system (+X forward, +Y left, counter-clockwise positive, angle 0 = facing +X), `Rotation2d` (`fromDegrees`, `getDegrees`, `plus`, `minus`, wrapping) |
| 33.2 | `Translation2d` — a position/vector in meters: `plus`, `minus`, `times`, `rotateBy`, `getNorm`, `getDistance`, `getAngle` |
| 33.3 | `Pose2d` — position + heading; field frame vs. robot frame; `relativeTo` |
| 33.4 | `Transform2d` and Moving Between Frames — `transformBy`, `Pose2d.plus`, a camera-to-target example, `inverse()` |

Deck sources (Team 6328, read only): `../mechacoder-test/src/lessons/general-2.js` (Ch.32), `wpilib-geo.js` (Ch.33).
Captured sources (`../other-reference-repo/`): `wpilib/unit-testing/` (WPILIB 22.1), `junit/` (JUNIT 62.1–62.2, JUnit
5.10.1 = the 2027 template's version), `wpilib/geometry/` (WPILIB 23.1–23.4). Real 2027 alpha-8 source for checking
any API name: `/tmp/claude-1000/wpi-geo/alpha-8/wpimath/src/main/java/org/wpilib/math/` (sparse checkout; if it's
gone, use `gh api repos/wpilibsuite/allwpilib/contents/<path>?ref=v2027.0.0-alpha-8`).

## Exercises

- **Ch.32:** MC + Micro-Parsons (a Parsons can be a small JUnit test class in order). No Coding sections: Piston has
  no JUnit. Java code in lessons must still compile in principle — check every JUnit name against the captured guide.
- **Ch.33:** MC + Micro-Parsons, **plus a `## Coding` section where it fits** (likely 33.2–33.4; skip 33.1 if it doesn't
  fit). Follow the Coding format and grading rules in `docs/exercise-authoring-conventions.md` ("Coding exercises")
  and the format/verification parts of `docs/coding-exercises/brief.md` (ignore its group assignments). Only use
  geometry calls that exist in alpha 7 too (the geometry package is identical in alpha 7 and 8, so this is automatic;
  just don't use anything outside `org.wpilib.math.geometry` without checking). Each Coding exercise needs at least
  one realistic wrong solution that fails a hidden test.
- **Verifying Coding exercises:** the lead keeps an SSH tunnel to the Piston VM open on `localhost:2001`. Run
  `PISTON_URL=http://localhost:2001/api/v2/execute python3 tools/verify_coding_exercises.py exercises/ch33-*/33.N-*.md`
  (and `--solution-file wrong.java` for the wrong solution). Version stays `"25.0.1"` (Piston's Java package label).
  Keep runs few and sequential: it's the live Piston.

## Process

Part B (lessons, examples, exercises, review page) first; the lead reviews; then Part C (narration scripts) as a
separate step. Agents never commit, never run npm/builds/dev servers, install nothing, and edit only their chapter.
