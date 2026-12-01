# Ch.34–40 authoring brief (the WPILib section: Units, Timers, NetworkTables, Commands, Scheduler, Triggers, Alerts)

Written 11-30-2026. **Read first:** `docs/new-chapters/ch29-31-brief.md` (Part B: lesson/example/exercise/review format,
content rules, verification; Part C: narration) and `docs/new-chapters/ch32-33-brief.md` (WPILib 2027 naming, Coding
exercises on Piston via the tunnel, Try It Yourself). Those rules apply here except where this file says otherwise.
Finished models: Ch.33 (`lessons/ch33-wpilib-geometry/` … `review/ch33.html`, Coding exercises in `exercises/ch33-*`).

## Decisions (Joe, 11-30-2026)

- WPILib **2027 alpha 8** in lessons (`org.wpilib.*`). Piston runs **alpha 7**; Coding exercises must compile and run on
  it. Alpha 7 vs 8: units (`wpiunits`) 2 files differ, NetworkTables 1, `wpilibj` 10, **Commands v3 19 files** (e.g.
  `OpModeFetcher` removed, robot-mode scopes added in alpha 8). Show alpha-8 APIs in lessons; Coding exercises use only
  calls that exist and behave the same in both. Any alpha-8-only API shown in a lesson gets a row in
  `docs/wpilib-version-tracking.md` (lead edits that file; list them in your report).
- **Coding exercises only where the code really runs on Piston.** Test feasibility first with one tiny program (e.g.
  `Timer` and NetworkTables need WPILib's native libraries, which may not load on Piston). If it can't run, the chapter
  is MC + Micro-Parsons only; say so in your report. Commands v3: see how Ch.25 runs the real scheduler headless
  (`docs/exercise-authoring-conventions.md`, "Ch.25: the real Commands v3 scheduler, headless") and reuse that setup.
- **Ch.37–39 build on Ch.25, they don't repeat it.** Read `lessons/ch25-command-based-programming/*.md` first; refer back
  to it ("Ch.25.3 introduced default commands; here…") and spend the lesson on what's new.
- Vendor libraries (CTRE Phoenix 6, REVLib) are **not** in Piston and not approved there: show vendor code as text only.
- Try It Yourself, 90-word narration beats, one code block per screen box, no backslash/backtick/`${` in screens: as before.
- Mentors approve and merge pull requests.
- **Found while writing Ch.34–36 (binding for the rest):** WPILib's captured docs and 6328's deck are often stale for 2027 —
  always trust the alpha-8 source. 2027 has **no `SmartDashboard`, `Sendable` or `SendableChooser`**: dashboard inputs are
  `org.wpilib.tunable.Tunables` / `Selectable` (under `/Tunables`), robot outputs `org.wpilib.telemetry.Telemetry` (under
  `/Telemetry`); autonomous is chosen with opmodes. `Timer.getFPGATimestamp()` is now `Timer.getTimestamp()`. The Commands v3
  template extends `OpModeRobot` (v2 template: `TimedRobot`). `Timer` runs on Piston only after
  `RobotController.setTimeSource(...)`; NetworkTables (ntcore JNI) and the tunables/telemetry modules don't run on Piston.

## The lessons

| Item | Title / scope |
|---|---|
| 34.1 | Why Units? — `Measure`, `Units.Meters`, `Seconds`, … (the Java units library), catching unit mix-ups |
| 34.2 | Converting Units — `of`, `in`, combining measures |
| 34.3 | Motor Rotations to Mechanism Distance — gear ratios, wheel circumference |
| 34.4 | RPM to Linear Velocity, and Units in Vendor Code — CTRE/REV patterns as text; the subsystem IO boundary (Ch.20) |
| 35.1 | The Non-Blocking Rule — the robot loop, why `Thread.sleep`/busy loops break things |
| 35.2 | The `Timer` Class — `start`, `get`, `hasElapsed`, `reset`, `restart`, FPGA/system time |
| 35.3 | Timing Patterns — periodic pulsing, a signal stable for N seconds |
| 35.4 | Scheduling Functions — `addPeriodic` and when to use what (Timer vs. scheduler vs. command waits) |
| 36.1 | What NetworkTables Is — cross-device communication, tables, topics, paths |
| 36.2 | Publishers and Subscribers |
| 36.3 | Dashboard Inputs, Choosers and Struct Topics |
| 36.4 | NetworkTables on the Network, and Best Practices |
| 37.1 | Creating Commands — the three ways (mechanism factories, `noRequirements`, implementing `Command`), lambdas |
| 37.2 | Compositions in Depth — sequence, parallel, race, deadline, `until`, timeouts |
| 37.3 | Building an Autonomous Routine from Smaller Commands |
| 37.4 | Command Telemetry and Troubleshooting |
| 38.1 | How the Scheduler Runs Commands — the loop, coroutines |
| 38.2 | Requirements, Priorities, Interruption and Default Commands in Depth |
| 38.3 | Scopes, including Robot-Mode Scopes (alpha 8) |
| 38.4 | Scheduler Gotchas |
| 39.1 | Triggers from Sensors and Suppliers |
| 39.2 | Joystick Axes as Triggers and the Xbox-Controller Helpers |
| 39.3 | Debouncing, Hysteresis and Combining Triggers |
| 40.1 | Alerts and Severity Levels |
| 40.2 | Alert Lifecycle, Changing Text, Groups and Best Practices |

Sources (`../other-reference-repo/wpilib/`): `units/` (WPILIB 24), `timing/` (25; the `Timer` class itself has no docs
page — use the alpha-8 source), `networktables/` (26), `commands-v3/` (27), `alerts/` (28). Real alpha-8 / alpha-7
source: `/tmp/claude-1000/wpi-geo/alpha-8/` and `/tmp/claude-1000/wpi-geo/alpha-7/` (sparse checkouts of
`wpimath`, `wpiunits`, `ntcore`, `commandsv3`, `wpilibj` `src/main/java`). Team 6328 deck files (read only, 2026 / Commands
v2, so check everything): `../mechacoder-test/src/lessons/wpilib-vendor.js` (34), `wpilib-timer.js` (35), `wpilib-nt.js`
(36), `wpilib-cmd.js` (37), `wpilib-sched.js` (38), `wpilib-trig.js` (39), `wpilib-alert.js` (40).

## Voices (narration, later step)

34 `am_echo`, 35 `af_heart`, 36 `am_puck`, 37 `bf_emma`, 38 `bm_fable`, 39 `af_jessica`, 40 `am_echo`.
