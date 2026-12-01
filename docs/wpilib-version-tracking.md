# WPILib version tracking

What the course shows that the code checker (Piston) can't run yet. Re-check this list every time WPILib publishes a
new 2027 release or Piston's WPILib jars are updated.

## Current versions (as of 11-30-2026)

- **Newest WPILib release:** 2027.0.0-alpha-8 (10-30-2026). Lessons for Ch.29+ target alpha-8.
- **Checker (Piston, local and the Azure VM):** alpha-7 jars, in the Java package's `wpilib/` folder. **Held on alpha-7
  by Joe (11-30-2026)** until he reviews the new chapters. Coding exercises use only calls that behave the same in both.
- **Course content:** Ch.25 was written from allwpilib `main` (09-2026); everything it uses is in alpha-8.

## In alpha-8 (shown in lessons) but not in the checker's alpha-7

| API | Used in | Coding exercises use instead |
|---|---|---|
| `whenExited(...)`, `Command.onExit()` (Commands v3) | Lessons 25.2, 25.3, 25.7, 37.1 (mentioned 37.3, 37.4); Examples 25.2, 25.6, 25.7; Exercise 25.2 (Micro-Parsons) | `whenCanceled(...)` / `onCancel()`; the 25.2 Micro-Parsons checks (`tools/parsons_orders/ch19-28/`) swap in `whenCanceled` |
| `SchedulerEvent.ForkFailure` | Lesson 37.4 (event table) | — |
| `Mechanism.controllableDuringDisabled()`, `Scheduler.ScheduleResult.RequiresUnsafeMechanisms` | Lesson 37.4 (troubleshooting) | — |
| Robot-mode scopes (autonomous, teleop, utility; triggers made in one kept alive) | Lesson 38.3 | — |
| Disabled-robot rules: commands needing a mechanism that isn't `controllableDuringDisabled()` are refused / canceled on disable, its default command isn't queued | Lessons 38.4, 37.4 | — |
| `ScheduleResult.RequiresUnsafeMechanisms`, `ScheduleResult.runId()` | Lessons 38.2, 38.4, 37.4 | — |

## Updating Piston to alpha-8 (when Joe says so)

1. Re-run `tools/piston/install-wpilib-jars.sh` with `WPILIB_VERSION="2027.0.0-alpha-8"`.
2. **`command3-test-support` must change:** alpha-8 replaced `OpModeFetcher` with `RobotStateFetcher`, so `TestSupport`
   won't compile. Alpha-8 also refuses to schedule commands on mechanisms while the robot is disabled, so `TestSupport`
   must report "enabled" (or test mechanisms override `controllableDuringDisabled()`).
3. Alpha-8 emits a `Canceled` event for a command canceled while still queued (alpha-7 doesn't); Ch.37.4's scenarios
   avoid this case, re-check them.
4. Re-run every Coding exercise (`tools/verify_coding_exercises.py`) and the Micro-Parsons checks; remove the
   `whenCanceled` swap; update the version notes in Lesson 25.2 and this file.
