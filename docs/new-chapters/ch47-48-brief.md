# Ch.47–48 authoring brief (Debugging & Visualization: AdvantageKit AutoLogging, Log Replay)

Written 12-01-2026. **Read first:** `docs/new-chapters/ch44-45-brief.md` and the briefs it lists. Everything there
applies unless this file says otherwise. Finished models: **Ch.43–45** (lessons, examples, exercises, review pages).

## Decisions (Joe, 12-01-2026)

- **AdvantageKit 27.0.0-alpha-7** (10-23-2026; built for WPILib 2027 alpha-7; the course targets alpha-8). Every
  AdvantageKit call you show must exist in the source at `/tmp/claude-1000/akit27/` (tag `v27.0.0-alpha-7`; robot base
  classes `LoggedRobot` and `LoggedOpModeRobot` in `akit/src/main/java/org/littletonrobotics/junction/`; templates in
  `template_projects/sources/`). Version-sensitive APIs get a short version note and go in your report.
- **Ch.47 keeps its promise from Ch.43.1:** take the plain-Java IO layer from Ch.43–45 (the Elevator, its inputs
  class, IO interface, real/sim/fake IO, the Ch.44 control and Ch.45 tunables) and add AdvantageKit on top — `@AutoLog`
  inputs, `Logger.processInputs`, `Logger.recordOutput` / `@AutoLogOutput`, robot setup. Show exactly what changes and
  what stays the same. Read Ch.43, 44, 45 and Ch.36 (Telemetry) first and refer back. Explain how AdvantageKit relates
  to WPILib's own `Telemetry` (Ch.36) and when a team uses which, from the sources only.
- **Ch.48** builds on Ch.47: the three modes (real, sim, replay), wiring replay (the replay IO, log sources,
  replay-watch), the determinism rules (connect to Ch.44's "be deterministic" rule) and gotchas, the replay workflow.
- **AdvantageKit is text only on Piston** (not installed there, not approved, and it uses WPILib's native libraries
  for robot/log I/O). Coding exercises only for plain-Java logic that runs on Piston — e.g. a hand-written stand-in
  for what `@AutoLog` generates (`toLog`/`fromLog` over a simple map), or a determinism check (same inputs → same
  outputs) on the Ch.44 subsystem logic. If nothing fits a lesson, MC + Micro-Parsons only. Real logging and replay go
  in Try It Yourself on the student's laptop (simulation + AdvantageScope later in Ch.49), labeled as not run.
- Same invented Elevator; team values stay labeled examples; no Shockwave-repo specifics.
- **Memory:** as in the ch44-45 brief (Piston at `http://localhost:2000/api/v2/execute`; local JVM only under the
  systemd-run cap, `-Xmx384m`, one at a time, and only when `pgrep -f '^python3 .*build_kokoro_batch' (anchored: an unanchored pattern matches the checking shell itself)` shows nothing). Never
  install or download anything. Never commit. Write only in your own chapter's folders; remove the `*-coming-soon.md`
  placeholder (keep the existing folder name: check `ls lessons | grep ch47`).

## The lessons

| Item | Title / scope |
|---|---|
| 47.1 | Beyond Normal Logging — log every input, not just what you think matters; what AdvantageKit is; vs. WPILib `Telemetry` |
| 47.2 | The IO Boundary and `@AutoLog` — turning Ch.43's inputs class into an `@AutoLog` class, `Logger.processInputs`, what the generated code does |
| 47.3 | Logging Outputs — `Logger.recordOutput`, `@AutoLogOutput`, what to log (goals, states, setpoints) |
| 47.4 | Robot Setup — installing the vendordep (Dependency Manager, as Ch.42.1), the robot base class, receivers (log file, NetworkTables), the metadata, the data you get for free |
| 48.1 | The Promise of Replay and the Three Modes — real, sim, replay; choosing the IO per mode (extends Ch.43.4's construction choice) |
| 48.2 | Wiring Up Replay — the replay (empty) IO, the log source, writing a `_sim` log, replay-watch |
| 48.3 | The Determinism Rules and Replay Gotchas — no hidden inputs (clock, random, threads, uninitialized inputs), the common-issues pages |
| 48.4 | The Replay Workflow and a Case Study — reproduce, change, re-run, compare; "never say couldn't reproduce" |

Sources (`../other-reference-repo/`): **`advantagekit/v27-alpha-7/`** (29 pages, 2027 alpha docs — prefer these),
`advantagekit/` older folders (2026, background), `java-design-patterns/` (Ch.20 background). Real source:
`/tmp/claude-1000/akit27/` (reference only, never build it). Team 6328 deck (read only; 2026, CTRE, so check
everything): `../mechacoder-test/src/lessons/advkit-1.js` (47), `advkit-2.js` (48).

## Agents (Sonnet, at most 2 at a time)

- **Agent A:** Ch.47. **Agent B:** Ch.48 (written at the same time: refer to Ch.47 only by the lesson titles above,
  and use the same class names: `ElevatorIOInputs` with `@AutoLog` generating `ElevatorIOInputsAutoLogged`, as
  AdvantageKit's own docs name them — check the alpha-7 docs/templates and say in your report if they differ).
- Run the checkers from the ch29-31 brief; run the Micro-Parsons harness `tools/parsons_orders/ch41-58/` when the
  memory rule allows. Report: files written, checker and Piston results, version-sensitive APIs, open questions for Joe.

## Voices (narration, later step)

47 `am_echo`, 48 `af_heart` (Joe, 12-01-2026).
