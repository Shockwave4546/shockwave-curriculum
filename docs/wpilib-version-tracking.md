# WPILib version tracking

What the course shows that the code checker (Piston) can't run yet. Re-check this list every time WPILib publishes a
new 2027 release or Piston's WPILib jars are updated.

## Current versions (as of 12-01-2026)

- **Newest WPILib release:** 2027.0.0-alpha-8 (10-30-2026). Lessons target alpha-8.
- **Checker (Piston on the Azure VM):** **alpha-8 since 12-01-2026** (jars in the Java package's `wpilib/` folder, installed by
  `tools/piston/install-wpilib-jars.sh`; `command3-test-support` rewritten for alpha-8's `RobotStateFetcher` and reports an
  enabled, teleoperated robot). All 82 Coding-exercise files passed on alpha-8 before the switch. Alpha-7 jars kept at
  `/var/lib/piston/wpilib-alpha7-jars` and in `/var/backups/piston-wpilib-alpha7-*.tar.gz`; a side-by-side test package
  `java 25.0.8` (alpha-8 + native libraries) is also installed for the native-libraries project below.
- **Laptop's local Piston:** alpha-8 since 12-01-2026 (82/82 Coding files pass). Alpha-7 jars kept at
  `~/piston-data/wpilib-alpha7-jars`.
- Exercises written for alpha-7 used `whenCanceled` instead of `whenExited`; both work now. The 25.2 Micro-Parsons
  check's `whenCanceled` swap (`tools/parsons_orders/ch19-28/`) is no longer needed.

## Native libraries (NetworkTables, Alerts, controllers, HAL) — separate project (Joe, 12-01-2026)

WPILib's Java classes for NetworkTables (`ntcorejni`), `Alert` (`wpiutiljni`), HAL/controllers (`wpiHaljni`) and
tunables/telemetry need WPILib's Linux x86-64 native libraries (`*-cpp-<ver>-linuxx86-64.zip` on WPILib's Maven). With
them on `java.library.path`, all of these run headless (tested on the laptop 12-01-2026: NetworkTables pub/sub, an Alert,
`CommandXboxController`). **They don't load on Piston**: its container is Debian 10 (glibc 2.28); the alpha-8 natives
need glibc up to 2.38 and libstdc++ `GLIBCXX_3.4.31` (Ubuntu 24.04 / Debian 13 level). Plan, later: rebuild the Piston
container on a newer base (Debian 13), test on the laptop, swap in on the VM with a rollback. Then add real Coding
exercises to Ch.36, 40.1 and 39.2 (controllers).
