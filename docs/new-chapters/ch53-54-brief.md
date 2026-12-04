# Ch.53–54 authoring brief (Control Fundamentals; Motion Profiles)

Written 12-03-2026. **Read first:** `docs/new-chapters/ch51-52-brief.md`, `ch49-50-brief.md`, `ch46-brief.md` (the
**version-neutral wording rule**: students read "WPILib 2027" — never "alpha", "beta", build numbers; exact versions only
in provenance lines) and the briefs they list. Everything there applies unless this file says otherwise. Finished
models: Ch.46–52, and Ch.33–35 (WPILib math/timers), Ch.42 (SPARK).

## Decisions (Joe, 12-03-2026)

- **Both approaches, but start with and focus on the WPILib classes — especially in the exercises:** `PIDController`,
  `SimpleMotorFeedforward`, `ElevatorFeedforward`, `ArmFeedforward`, `TrapezoidProfile`, `ProfiledPIDController`
  (check each exists and its 2027 package/signature in the allwpilib alpha-8 jars with `javap`, as Ch.51–52 did;
  Piston's jars: see the tracking doc). Test first whether each runs on Piston; those that do (pure Java in wpimath)
  get real **Coding exercises** driven by a small made-up plant simulation that you write in plain Java (a mass on a
  spring, an elevator with gravity, a flywheel), with hidden tests that fail realistic wrong solutions.
- **Controller-side closed loop (SPARK onboard PID/feedforward, REVLib 2027):** taught in its own lesson as the second
  approach (what it is, why teams use it, how it differs: where the loop runs, update rate, units, no exercise on it).
  **Say plainly in that lesson: there are no exercises here because this code needs the real vendor libraries, which
  our practice tools can't run; students practice it on the real practice/learning robot** (a "Try It Yourself on the
  practice robot" with steps labeled not run). Use Ch.42's REV material and `../other-reference-repo/rev-docs/`.
- Voices: 53 `am_echo`, 54 `af_heart`.
- Sources: 6328 decks `../mechacoder-test/src/lessons/control-1.js` (53) and `control-2.js` (54) — 2026 decks, verify
  every claim. WPILib's control-system pages are mostly NOT in `../other-reference-repo/` (see its README, `wpilib/`);
  you may read the wpilib-docs copy at `/tmp/claude-1000/wpidocs` if it still exists (cite its commit), or the allwpilib
  source/Javadoc. Never invent UI labels; never state a number you didn't check.
- Team facts (which gains we use, which mechanisms) are never invented; labeled examples with made-up numbers, ask in report.
- Students know: Ch.33–35 (geometry, units, timers), Ch.37–39 (commands/triggers), Ch.43–45 (subsystems, constants),
  Ch.47–52 (logging, AdvantageScope, debugging: tuning via `/Tuning/...` per Lessons 45.2/47.2/49.5). Refer back.

## The lessons (adjust to what the sources support; keep numbering consistent)

| Item | Title / scope |
|---|---|
| 53.1 | Why Feedback? — open loop vs closed loop, error, setpoint vs measurement, the simple "bang-bang" and proportional ideas |
| 53.2 | PID — P, I, D in plain terms, `PIDController` in code (`calculate`, tolerance, `enableContinuousInput`, I-zone/windup), units |
| 53.3 | Tuning a PID Controller — a safe procedure (P first, then D, I last), reading the response in AdvantageScope (Ch.49), tuning via `/Tuning` values |
| 53.4 | Feedforward — kS, kV, kA, kG from physics, `SimpleMotorFeedforward`/`ElevatorFeedforward`/`ArmFeedforward`, drivetrain parameters, feedforward + PID together |
| 53.5 | Closed Loop on the Motor Controller (SPARK) — second approach, no exercises, practice-robot Try It |
| 54.1 | Beyond Raw PID — why a step setpoint is violent; the trapezoid profile (max velocity, max acceleration) |
| 54.2 | Profiles in Code — `TrapezoidProfile` (calculate, states, goal), `ProfiledPIDController` |
| 54.3 | The Complete Package — profile + feedforward + feedback for an elevator/arm as a subsystem (ties to Ch.43–44 IO layer) |
| 54.4 | Tuning, Gotchas and System Identification — order of tuning, common mistakes, what SysId does (text; labels only if in sources) |

## Agents (Sonnet, at most 2)

- **Agent A:** Ch.53 (`lessons/ch53-control-fundamentals/`). **Agent B:** Ch.54 (`lessons/ch54-motion-profiles/`). Keep
  existing folder names; remove each `*-coming-soon.md`. Each refers to the other chapter only by the titles above.
  Write lessons, examples, exercises and `review/chNN.html`. Narration scripts are a later step.
- Checks: `tools/check_lesson_review_consistency.py NN`; `tools/parsons_orders/ch41-58/parsons_orders.py check chNN-`;
  Coding exercises via `tools/verify_coding_exercises.py` (Piston `http://localhost:2000/api/v2/execute`; Piston kills
  runs that print more than ~1 KB; no WPILib native libraries). Report: files, checker results, Piston results (which
  classes ran there), unconfirmed facts, version-sensitive facts (for `docs/wpilib-version-tracking.md`), deck errors
  for 2027, open questions for Joe.
- **Memory / safety:** local JVM only under `systemd-run --user --scope -q -p MemoryMax=1500M -p MemorySwapMax=0`,
  `-Xmx384m`, one at a time, only when `pgrep -f '^python3 .*build_kokoro_batch'` (anchored) prints nothing. Never
  install or download anything, never commit, write only in your own chapter's folders.

## Voices (narration, later step)

53 `am_echo`, 54 `af_heart` (Joe, 12-03-2026).
