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

## Vendor libraries shown as text (Ch.41-43, written 12-01-2026)

Not on Piston (not approved there, and they need native libraries). Re-check these when REV/CTRE publish builds for
WPILib alpha-8 or later, or a 2027 beta.

- **REVLib 2027.0.0-alpha-9** (REV built it for WPILib **alpha-7**; lessons target alpha-8). Shown in 41.3-41.5,
  42.1-42.4, 43.2-43.3. Version-sensitive: `SparkMax/SparkFlex(CANPort, id, MotorType)`; no position/velocity
  conversion factors (motor rotations, RPM); reads return `Signal<Double>` (`get`, `isValid`); `setThrottle`/`getThrottle`;
  `configure(config, ResetMode, PersistMode)`; `SparkClosedLoopController.setSetpoint(...)` (no `setReference`);
  `feedForward.kS/kV/kA/kG`, `maxMotion.*`; `AbsoluteEncoderConfig.zeroOffset` in [0,1), `rangeOffset` new,
  `zeroCentered` deprecated; `Presets.REV_ThroughBoreEncoder`/`V2`; `SparkMaxConfig.Presets` current limits;
  `SignalsConfig` periods. 2027 vendordep URL not yet found (lessons don't give one).
- **Phoenix 6 26.70.0-alpha-2** (Pigeon 2, 42.4): `new Pigeon2(id, CANBus)`, `new CANBus(CANPort)`, `getYaw()` as
  `StatusSignal<Angle>`, `setYaw`, `optimizeBusUtilization`.
- **WPILib alpha-8 hardware APIs** (41.2, 41.5): `RobotController.getCANStatus(CANPort)`, `setBrownoutVoltages`,
  `PowerDistribution(CANPort, ...)`, `CANPort.CAN_S0..S4 / CAN_D0..D19`.
- `DCMotorSim` needs EJML, which isn't on Piston: Ch.43's sim IO uses plain physics instead.

## Where Piston stops (Joe, 12-01-2026)

Tested 12-01-2026: adding EJML 0.46.0 (WPILib alpha-8's pinned version) is **not enough** for WPILib's simulators
(`ElevatorSim`, `DCMotorSim` need `wpiHaljni`) or state-space discretization (`wpimathjni`) — both need the native
libraries (see above). Without EJML, `PIDController`, `ElevatorFeedforward` and `TrapezoidProfile` already run on
Piston. **Decision: EJML not added.** From the later chapters on (simulation, AdvantageKit, Control Theory beyond
PID/feedforward/profiles, vision, autos), some code has to be run **on real hardware, or in WPILib simulation /
AdvantageKit sim mode on the student's own laptop** — Piston only checks the plain-Java parts. Those chapters say so
and use "Try It Yourself" steps for the sim/hardware parts. Revisit with the Debian 13 Piston rebuild.

## Ch.44-45 notes (12-01-2026)

- `Tunables.addDouble` / `TunableDouble` actually load on Piston (tunables jar), but with no NetworkTables backend each
  `addDouble` prints a ~1.4 KB stack-trace warning; two in one run overflow Piston's output limit (signal 6). Coding
  exercises use a `DoubleSupplier` stand-in (`TunableDouble` implements it). `TunableBase.hasChanged()` is reset only by
  backends, so 45.2's `TunableNumber` keeps its own last-seen value.
- `ElevatorFeedforward.calculate(currentVelocity, nextVelocity)` (two-argument) changed meaning vs. 2026
  `(velocity, acceleration)`: old code compiles but is wrong (44.1, 44.5). `ArmFeedforward.calculate(position, velocity)`.
- Text only (natives): `Telemetry.log`, `Mechanism2d` (still `org.wpilib.smartdashboard`, now `TelemetryLoggable`),
  `ElevatorSim`, `RobotState.isFMSAttached()`. `TunableRegistry.update()` runs after `robotPeriodic()` in `OpModeRobot`.

## AdvantageKit 27.0.0-alpha-7 (Ch.47-48, written 12-01-2026; text only)

Built for WPILib alpha-7 (`wpilibYear 2027_alpha7`; artifacts `akit-java`, `akit-wpilibio`, `akit-autolog`). Not yet
tested by anyone here with WPILib alpha-8 or with Commands v3 + `LoggedOpModeRobot`. Version-sensitive: `LoggedOpModeRobot`
(timing keys under `LoggedOpModeRobot/`), `Logger.start/recordMetadata/addDataReceiver/processInputs/recordOutput/
setReplaySource/hasReplaySource`, `@AutoLog`/`@AutoLogOutput` (`AutoLogOutputManager.addPackage`), `LoggedNetworkNumber`
(logs under `NetworkInputs`), `LoggedPowerDistribution.getInstance(bus, id, ModuleType.REV)` (3 args; null until
configured), `WPILOGWriter` (robot default `/U/logs`, waits 15 s for a drive), `WPILOGReader`, `LogFileUtil.findReplayLog/
addPathSuffix`, `ReplayWatch` / `replayWatch` task. WPILib 2027 `Tunables`/`Selectable` are NOT logged or replayed by
AdvantageKit (only `LoggedNetwork*`). AdvantageKit's 2026 docs are wrong on several of these (see Ch.47-48 provenance).

## 2027 field coordinate system (Ch.33.1, 33.3, Ch.46; 12-01-2026)

Lessons teach the 2027 standard: origin at field center, +X toward the blue alliance wall (allwpilib PR #9590, merged
11-07-2026, **after alpha-8**; `main` at a341871). Piston's alpha-8 `org.wpilib.fields.Field` still uses the old
blue-wall-corner origin (`OriginPosition` has no `FIELD_CENTER`), so `Field`/layout loading in Ch.46 is text only,
checked against `main`. WPILib's `coordinate-system.rst` docs page still shows the old system. Re-check when the next
WPILib release ships. Also used: `MatchState.getAlliance()` (Optional<Alliance> RED/BLUE), `Fields.DEFAULT_FIELD`,
`Field.loadField/loadFromFile/getTagPose/setOrigin`.

## Alpha caveats moved out of student text (alpha-wording sweep, 12-01-2026)

Students now read "WPILib 2027" only (Lesson 31.1 has the one course-wide versions note). Mentor-facing caveats removed
from lessons, kept here to re-check at the release:

- Commands v3 is new for 2027 and was still changing in the alphas: scopes and robot-mode scopes (Sep 2026, 25.3, 38.3),
  `multiPress` (May 2026) and `ifTrue` (Sep 2026) (25.6), the `CommandGamepad` face-button rename (May 2026, 25.6),
  the `OpModeRobot` template (since Jun 2026, 25.7, 31.1), the built-in `StateMachine` (25.5, "still settling").
- `whenExited` / `onExit()` arrived in alpha-8 (10-30-2026); older 2027 alphas only had `whenCanceled(...)` (25.2).
  38.3 / 38.4 still mention "earlier 2027 previews" where students may meet older code.
- `Tunables` / `Telemetry` (36.3) were alpha APIs that may shift.
- 31.1 used to say WPILib 2027 alpha-8 (10-30-2026) needs Systemcore image 14+ and **FIRST Driver Station alpha 7 or
  newer**; students now read "the 2027 FIRST Driver Station". Re-check the Driver Station requirement at release.
- Vendor versions students no longer see (42.1, 42.4, 47.1, 47.4, 48.1): REVLib 2027.0.0-alpha-9 (built for WPILib
  alpha-7), Phoenix 6 26.70.0-alpha-2 (Pigeon 2 constructor from that version), AdvantageKit 27.0.0-alpha-7 (10-23-2026,
  `wpilibYear 2027_alpha7`; not tested with alpha-8 here). Lessons now say "the 2027 version the Dependency Manager
  lists; ask a mentor if it isn't listed". As of 12-01-2026 the Dependency Manager has nothing for WPILib alpha-8.
  Vendordep displays in 42.1/47.4 now show `"wpilibYear": "2027"` (the expected release value).

## AdvantageScope 27.0.0-beta-1 (Ch.49-50, written 12-03-2026; text only)

First 2027 beta (11-25-2026); students read "AdvantageScope 2027". Defaults and labels were taken from its docs and
`en-US.yaml`, never run. Re-check at the stable release: default robot address `robot.local` (simulator `127.0.0.1`);
"Robot Log Path" default `/U/logs` (Systemcore `DataLogManager` writes `/home/systemcore/logs`, so confirm which path
"Download Logs..." should use); "Center/Red (Systemcore)" is the default coordinate system for 2027 fields (older
fields: "Blue Wall", with a "Legacy Coordinate System" alert); `SwerveModuleState` renamed `SwerveModuleVelocity`;
field tabs accept only struct pose types; tuning mode "NetworkTables (AdvantageKit)" only sees `/AdvantageKit/` and
`/Tuning/` (WPILib `Tunables` need plain "NetworkTables" mode); playback speeds 25%-800%; Lite in the Driver Station has
only Line Graph, Table, Console, Statistics, Joysticks; custom-asset folder prefixes `Field2d_`, `Field3d_`, `Robot_`,
`Joystick_`, model files `model.glb`/`model_N.glb`, config keys `rotations`, `position`, `cameras`, `components`
(`zeroedRotations`, `zeroedPosition`), `disableSimplification`, `isFTC`, `coordinateSystem` (`center-red`, `wall-blue`);
asset reload about every 5 s; Lite address `http://localhost:6768/ascope`. Unconfirmed in the app: developer-console menu
label, Lite asset-zip layout, exact click path for the Component object type, several icon names.
