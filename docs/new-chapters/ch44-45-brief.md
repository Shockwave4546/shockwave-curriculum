# Ch.44–45 authoring brief (Robot Architecture: Subsystems II, Team Utilities I)

Written 12-01-2026. **Read first:** `docs/new-chapters/ch41-43-brief.md` and the briefs it lists (ch29-31 Part B and
Part C, ch32-33, ch34-40). Everything there applies unless this file says otherwise. Finished models: **Ch.43**
(`lessons/ch43-subsystems-io-layer/`, its examples, exercises, `review/ch43.html`) and Ch.37.

## Decisions (Joe, 12-01-2026)

- **Ch.44 builds on Ch.43's Elevator, Ch.45 on Ch.44.** Read Ch.43 (all four lessons) and Ch.36 (Tunables/Telemetry)
  first; refer back ("Lesson 43.4 built…") and spend the lesson on what's new. Same invented Elevator; other invented
  mechanisms are fine for examples. Team-specific values stay made-up and labeled as examples.
- **No AdvantageKit** (Ch.47). Tunable gains use WPILib 2027's built-in `Tunables` (Ch.36); telemetry uses `Telemetry`
  (Ch.36). Both need native libraries, so on Piston they are **text only**; Coding exercises use a plain-Java stand-in
  where needed (e.g. a `DoubleSupplier` for a gain) and the lesson says why.
- **Ch.45 is generic** (Joe chose not to base it on Shockwave's own repos): teach the pattern of a team utilities
  package and a central Constants class with WPILib 2027. Leave out 6328's Mac Mini web UI. 6328's
  `LoggedTunableNumber` idea (a tunable number that reports "has changed") is taught as a small class built on
  `Tunables`, not AdvantageKit.
- **Control code stays light.** Ch.44 uses `PIDController` and `ElevatorFeedforward` (both run on Piston, tested
  12-01-2026) to show *where* control lives in a subsystem; tuning theory waits for Control Theory (Ch.53–54) — say so.
  WPILib's simulators (`ElevatorSim`, `DCMotorSim`) don't run on Piston (native libraries): keep Ch.43's plain-physics
  sim IO for Coding; you may show `ElevatorSim` as text for a laptop simulation Try It, checked against the alpha-8
  source. From here on, sim/hardware parts belong in Try It Yourself on the student's laptop (see
  `docs/wpilib-version-tracking.md`, "Where Piston stops").
- **Memory:** run code on Piston (`http://localhost:2000/api/v2/execute`). A local JVM (e.g. the Micro-Parsons harness
  in `tools/parsons_orders/ch41-58/`) only under `systemd-run --user --scope -q -p MemoryMax=1500M -p
  MemorySwapMax=0`, `-Xmx384m`, one at a time, and **first check that no narration build is running**
  (`pgrep -f '^python3 .*build_kokoro_batch' (anchored: an unanchored pattern matches the checking shell itself)`); if one is, wait for it to finish.
- Agents never commit and never install anything. Write only in your own chapter's folders.

## The lessons

| Item | Title / scope |
|---|---|
| 44.1 | Control in the Loop — where control code lives in a Commands v3 subsystem (no `periodic()`; the side job from 43.1), a `PIDController` + `ElevatorFeedforward` inside the subsystem, commands set goals |
| 44.2 | Subsystem State — goals vs. measured state, an at-goal check, a small state enum (e.g. IDLE / MOVING / HOLDING / HOMING), keeping state in one place |
| 44.3 | Tunable Gains — changing gains without redeploying via `Tunables`; applying a change safely (only when it changes); turning tuning off for matches |
| 44.4 | Wired for Simulation, Telemetry and the Design Workflow — sim IO + `Telemetry` outputs for a subsystem, the order to design and test a new subsystem |
| 44.5 | Common Gotchas and the Pro Subsystem — the deck's gotchas checked for 2027, a full finished subsystem |
| 45.1 | Why Team Utilities? — shared helper code in a `util` package, what belongs there and what doesn't |
| 45.2 | Tunable Numbers — a small `TunableNumber` class on `Tunables` with `hasChanged`, a tuning-mode switch, using tunables responsibly |
| 45.3 | A Central Constants Class — nested classes per subsystem, units in names or `Measure` types (Ch.34), CAN IDs in one place (Ch.41.2) |
| 45.4 | Constants Best Practices and a Consistent Architecture — what's a constant vs. a tunable vs. config, per-robot values, one structure for every subsystem |

Sources (`../other-reference-repo/`): `wpilib/commands-v3/`, `wpilib/networktables/` (no Tunables/Telemetry pages captured: use Ch.36 lessons + the alpha-8 source),
`wpilib/command-based/`, `advantagekit/` (background only), `team-5817-training/` (state-based subsystems). Real
source: `/tmp/claude-1000/wpi-geo/alpha-8/` (WPILib alpha-8; `wpilibj`, `commandsv3`, `wpimath`; Tunables/Telemetry
may need `gh api` against `wpilibsuite/allwpilib` tag `v2027.0.0-alpha-8`). Team 6328 deck (read only; 2026 +
AdvantageKit, so check everything): `../mechacoder-test/src/lessons/subsystems-2.js` (44), `teamutils-1.js` (45).

## Agents (Sonnet, at most 2 at a time)

- **Agent A:** Ch.44 (`lessons/ch44-subsystems-ii-advanced/`, keep this existing folder name). **Agent B:** Ch.45 (`lessons/ch45-team-utilities-i/`, keep this existing folder name).
  Agent B: Ch.44 is being written at the same time — refer to it only by the lesson titles in the table above.
- Remove the chapter's `*-coming-soon.md` placeholder. Run the checkers from the ch29-31 brief. Report: files written,
  checker and Piston results, version-sensitive APIs, open questions for Joe.

## Voices (narration, later step)

44 `bm_fable`, 45 `af_jessica` (Joe, 12-01-2026).
