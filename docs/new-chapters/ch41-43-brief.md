# Ch.41–43 authoring brief (Hardware: Ch.41–42; Robot Architecture: Ch.43)

Written 12-01-2026. **Read first:** `docs/new-chapters/ch29-31-brief.md` (Part B: lesson/example/exercise/review format,
content rules, verification; Part C: narration), `docs/new-chapters/ch32-33-brief.md` (WPILib 2027 naming, Coding
exercises on Piston, Try It Yourself) and `docs/new-chapters/ch34-40-brief.md` ("Found while writing Ch.34–36": no
SmartDashboard/Sendable, Tunables/Telemetry, Timer on Piston, NetworkTables doesn't run on Piston). Those rules apply
here except where this file says otherwise. Finished models: Ch.33 and Ch.37 (lessons, examples, exercises, review page).

## Decisions (Joe, 12-01-2026)

- **Shockwave's hardware:** motors are **REV only** (SPARK MAX / SPARK Flex with NEO / NEO Vortex). Other devices:
  **REV Power Distribution Hub**, **REV Through Bore Encoder**, **CTRE Pigeon 2** gyro. Teach these. Mention CTRE
  TalonFX/CANcoder/CANivore and the PDP at most in one sentence ("other teams use…"); don't teach them.
- **REVLib 2027.0.0-alpha-9** (newest; REV built it for WPILib 2027 alpha-7). **Phoenix 6 `26.70.0-alpha-2`** for the
  Pigeon 2 (the 2027-alpha track). Both use `org.wpilib` imports. REV changed its API in the 2027 alphas (e.g. the
  position/velocity conversion factors are gone; SPARK constructors take a CAN bus id): **every REVLib/Phoenix call you
  show must exist in the alpha source** below — REV's docs pages describe REVLib 2026. Any REV-specific behavior that
  could change before the season gets a short version note in the lesson; list every such API in your report (the lead
  adds rows to `docs/wpilib-version-tracking.md`).
- **Vendor code is text only.** REVLib and Phoenix 6 are not on Piston (not approved, and both need native libraries
  Piston can't load). Ch.42 is MC + Micro-Parsons only. Ch.41 may have Coding exercises only for plain-Java/WPILib-math
  logic (e.g. encoder offset/wrap math, current-limit reasoning as code) that runs on Piston — don't repeat Ch.34.3's
  gear-ratio conversions.
- **Ch.43 builds on Ch.20, it doesn't repeat it.** Read `lessons/ch20-the-io-layer-pattern/20-the-io-layer-pattern.md`
  first; Ch.20 taught the idea (three layers, choosing the implementation at construction, inputs object, ports and
  adapters). Ch.43 builds a full, real subsystem with it. **Plain Java IO interfaces and an inputs class — no
  AdvantageKit** (Joe: AdvantageKit and `@AutoLog` come in Ch.47, which will show them on top of this same shape; say so
  in one sentence in 43.1). The real IO (SPARK MAX) is text; the fake/sim IO and the subsystem logic are plain Java and
  get **Piston-checked Coding exercises** (e.g. write a fake IO, test the subsystem through it; Commands v3 via the Ch.25
  headless scheduler setup, `docs/exercise-authoring-conventions.md`, "Ch.25: the real Commands v3 scheduler,
  headless"). Test feasibility first: WPILib's `org.wpilib.simulation` classes (e.g. `DCMotorSim`) may need the HAL
  native library and not run on Piston — if so, the sim IO uses a few lines of plain physics instead, and say so.
- **Piston runs WPILib alpha-8** (VM and the laptop's local Piston, since 12-01-2026). Use the laptop's local Piston at
  `http://localhost:2000/api/v2/execute` (no tunnel needed): `python3 tools/verify_coding_exercises.py`. Run any JVM
  locally only under `systemd-run --user --scope -q -p MemoryMax=1500M -p MemorySwapMax=0`, one at a time, `-Xmx384m`.
- Try It Yourself, 90-word narration beats, one code block per screen box, no backslash/backtick/`${` in screens: as
  before. Mentors approve and merge pull requests. Dates MM-DD-YYYY. Agents never commit and never install anything.

## The lessons

| Item | Title / scope |
|---|---|
| 41.1 | The CAN Bus — what CAN is, wiring (daisy chain, termination, twisted pair), what's on Shockwave's bus, the controller's CAN buses (check the 2027 docs for SystemCore vs roboRIO) |
| 41.2 | Device IDs and a Healthy Bus — unique IDs per device type, setting IDs (REV Hardware Client, Phoenix Tuner X for the Pigeon), bus utilization, status-frame rates, symptoms of a sick bus |
| 41.3 | Encoders: Relative vs. Absolute — NEO's built-in encoder, the Through Bore (relative + absolute outputs, wired to the SPARK), when each is right |
| 41.4 | Offsets and Zeroing — absolute offsets, wrap-around, zeroing a relative encoder at a known position, gyro yaw reset (Pigeon 2) |
| 41.5 | Power: Current Limits, Brownouts and the PDH — battery, breakers, smart/secondary current limits on a SPARK, brownout behavior, reading PDH currents |
| 41.6 | The Bring-Up Checklist and Respecting the Physics — first power-on order, checking direction/IDs/encoders before closed loop, safety |
| 42.1 | What Vendordeps Are — the vendordep JSON, installing REVLib and Phoenix 6, matching versions to WPILib, alpha caveats |
| 42.2 | Configuring a SPARK — `SparkMaxConfig`/`SparkFlexConfig`, `configure(...)` with reset/persist modes, idle mode, inversion, current limits, followers; what changed in 2027 |
| 42.3 | Open-Loop and Closed-Loop Control — duty cycle vs. voltage, the closed-loop controller, PID slots, feedforward, MAXMotion (brief; Ch.53–54 go deeper) |
| 42.4 | Reading Sensor Data and the Pigeon 2 — encoder position/velocity, units (connect to Ch.34), the Pigeon 2's yaw as a Phoenix 6 status signal, REV Hardware Client and Tuner X for checking devices |
| 43.1 | From Pattern to Subsystem — recap Ch.20 in a paragraph, the architecture overview (subsystem, IO interface, inputs, implementations), what this chapter builds |
| 43.2 | Defining the IO Interface and the Real Implementation — `ElevatorIO` (or similar), the inputs class, the SPARK MAX implementation (text) |
| 43.3 | The Simulation Implementation and Vendor Independence — a sim/fake IO, swapping vendors without touching the subsystem |
| 43.4 | Adding a New Subsystem and Choosing the Right IO — the step-by-step, choosing real/sim at construction, the IO-layer golden rules |

Sources (`../other-reference-repo/`): `wpilib/hardware/` (WPILIB 29, 2027 docs), `rev-docs/` (REV 63; describes REVLib
**2026** — check against alpha-9), `ctre-phoenix6/` (CTRE 64), `wpilib/command-based/` and `advantagekit/` for Ch.43
background, Ch.20's lesson. Real API source (reference only, never compile or run it):
`/tmp/claude-1000/src41/revlib/` (REVLib-java 2027.0.0-alpha-9 sources), `/tmp/claude-1000/src41/phoenix6/` (Phoenix 6
wpiapi-java 26.70.0-alpha-2 sources), `/tmp/claude-1000/wpi-geo/alpha-8/` (WPILib alpha-8). Team 6328 deck files (read
only; CTRE + 2026, so check everything): `../mechacoder-test/src/lessons/hardware-1.js` (41), `vendorlibs-1.js` (42, its
TalonFX content becomes SPARK content), `subsystems-1.js` (43).

## Agents (Sonnet, at most 2 at a time)

- **Agent A:** Ch.41 + Ch.42 (`lessons/ch41-hardware-fundamentals/`, `lessons/ch42-vendor-libraries-rev-spark/`).
- **Agent B:** Ch.43 (`lessons/ch43-subsystems-io-layer/`).
- Write only inside your own chapters' folders (lessons, examples, exercises, `review/chNN.html`); don't touch shared
  files (OUTLINE.md, builders, tracking docs) — list needed changes in your report. Run the checkers from the ch29-31
  brief on every file. Report: files written, checker results, Piston results, every version-sensitive API, open
  questions for Joe.

## Voices (narration, later step, after Joe picks)

41 `af_heart`, 42 `am_puck`, 43 `bf_emma` (Joe, 12-01-2026).
