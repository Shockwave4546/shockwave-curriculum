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

## Ch.51–52 (Troubleshooting) — version-sensitive facts (12-03-2026)

Checked against allwpilib `v2027.0.0-alpha-8` class files / Javadoc unless noted; re-check at release.

- **Error reporting:** `org.wpilib.driverstation.DriverStationErrors` has `reportError`, `reportWarning` (String, boolean) and `reportCrash`; `DriverStation` has no such statics (the 2026 `DriverStation.reportError` name is not used in lessons).
- **Overrun reporting:** `Watchdog` prints "Watchdog not fed within %.6fs"; `IterativeRobotBase` (TimedRobot) prints "Loop time of 0.02s overrun"; `OpModeRobot` sets a MEDIUM Alert with id `opmode-loop-overrun` instead. Epoch (Tracer) lines print as tab, name, ": %.6fs"; each epoch is the time since the previous one, kept in a HashMap (order not guaranteed). Epoch names seen: `robotPeriodic()`, `teleopPeriodic()`, `TunableRegistry.update()`, `driverStationConnected()`, `opMode.disabledPeriodic()`.
- **Framework messages:** "Unhandled exception: ...", "Unhandled exception instantiating robot ...", "The robot program quit unexpectedly...".
- **Also used:** `RobotController.isBrownedOut/getBatteryVoltage/setBrownoutVoltages`, `Timer.getMonotonicTimestamp`, `TimedRobot.DEFAULT_PERIOD = 0.02`, `org.wpilib.hardware.hal.util.AllocationException`.
- **CAN:** `RobotController.getCANStatus(CANPort)` with `percentBusUtilization`, `busOffCount`, `txFullCount`, `receiveErrorCount`, `transmitErrorCount`; `CANPort` in `org.wpilib.hardware.bus`. The range/scale of `percentBusUtilization` on a Systemcore is undocumented (lessons call it a percentage).
- **Simulation:** `SimHooks.pauseTiming/resumeTiming/isTimingPaused/stepTiming`, `RoboRioSim.setVInVoltage`, `BatterySim.calculateDefaultBatteryLoadedVoltage`. Debug configurations in the project template `.vscode/launch.json`: "WPILib Desktop Debug", "WPILib Systemcore Debug" (read from `vscode-wpilib-2027.0.0-alpha-8.vsix`, not installed). VS Code commands "WPILib: Test Robot Code", "WPILib: Debug Robot Code". `simulateJava` no longer exists.
- **REVLib 2027 source:** `REVLibError` codes `kDuplicateCANId`, `kCANDisconnected`, `kInvalidCANId`; `SparkBase.configure/getFaults/getLastError`, `Faults.can`, `Signal.isValid/getError/get`; the sim class is `SparkSimFaultManager(SparkMax)` with `setFaults(Faults)` (REV's page calls it `SimFaultManager`).
- **AdvantageKit:** `Logger.recordOutput(String, double)` and `(String, int)` exist (27.0.0-alpha-7).
- **2026 → 2027 deck corrections:** `Alert.AlertType.ERROR` gone; `setSmartCurrentLimit(40)` is now a config option; Driver Station tabs are Operation, Gamepad, Settings, Reporting (no "CAN" or "USB" tab, no F1; Left Control shortcut); Pigeon 2 blinking red ≠ all-devices "no CAN"; device number is 6 bits (0–63).
- **Not confirmed (ask a mentor / test on hardware):** RioLog on Systemcore; Systemcore brownout thresholds and LED patterns; REV Hardware Client 2 control names and whole-bus scanning on Systemcore; Driver Station Reporting tab layout; what the Sim GUI prints for an overrun; whether an overrun warning follows a long breakpoint pause (source reading only).
- **WPILib pages not in `other-reference-repo`** (read from a temporary copy at wpilib-docs commit 6e596bf): `reading-stacktraces`, `debugging-robot-program`, `java-gc`, `creating-robot-program`, `robot-telemetry-with-annotations`. Capture them if durability matters.
- **Lesson 41.2 corrected 12-03-2026:** no longer says the Driver Station's CAN/Power tab shows utilization.

## Ch.53–54 (Control Fundamentals, Motion Profiles) — version-sensitive facts (12-03-2026)

Read in allwpilib `v2027.0.0-alpha-8` sources/jars (REVLib 2027 alpha-9 for 53.5); re-check at release.

- **Feedforward:** `SimpleMotorFeedforward` and `ElevatorFeedforward` two-argument `calculate` is (current velocity, next velocity), NOT (velocity, acceleration) (`ElevatorFeedforward(0.1, 0.5, 12.0).calculate(0.2, 0.3)` = 4.2 V; old meaning 3.0 V). wpilib-docs `feedforward.rst` (commit 6e596bf) still shows the old form. `ArmFeedforward` two-arg is (position, velocity); the three-arg form needs `wpimathjni` (fails on Piston when kA ≥ 0.1). Constructor order `(kS, kV, kA)` simple, `(kS, kG, kV, kA)` elevator/arm; negative kV/kA throw. `ElevatorFeedforward.maxAchievableVelocity(volts, accel)` / `maxAchievableAcceleration(volts, velocity)`.
- **PIDController:** only the constructor rejects negative gains; default tolerance 0.05 (strict compare); `atSetpoint()` false until `calculate` runs; integrator range ±1.0 on output contribution; first `calculate` has derivative kick; getters `getError()`, `getErrorDerivative()` (docs still say `getPositionError()`).
- **Packages:** `org.wpilib.math.util.MathUtil`; `org.wpilib.math.filter.SlewRateLimiter` (needs natives, text only).
- **TrapezoidProfile:** `TrapezoidProfile(constraints)`; `calculate(t, current, goal)` returns a new `State`; `duration()` is 0.0 until first `calculate`; constraints must be positive. `ExponentialProfile` exists (not taught).
- **ProfiledPIDController:** setpoint starts at State(0,0); default position tolerance 0.05; `calculate` steps by `getPeriod()` (0.02) not real time; `atGoal()` false until first `calculate`; `reset` is the usual first bug.
- **SysId 2027:** `org.wpilib.command3.sysid.SysIdRoutine` with `Config.defaults()`, `Config.useDataLog`, `SysIdMechanism`, `Direction.FORWARD` (defaults 1 V/s ramp, 7 V step, 10 s timeout); Commands v2 class remains in `org.wpilib.command2.sysid`. `SysIdRoutine`/`SysIdRoutineLog` need `wpiHaljni` (compiled, not run on Piston). SysId tool labels confirmed from the binary: Log Loader, "Open data log file...", Data Selector, Test State, Override Units, Analysis Type, Velocity Threshold, Window Size, Loop Type; docs names "Gain Settings Preset", "Max Acceptable Control Effort", "Diagnostics" differ in the tool ("Gain Preset", "Max Control Effort", "Diagnostic Plots"); Load button from docs only.
- **REVLib 2027 (53.5):** signal default periods: encoder position/velocity 20 ms, applied output 10 ms, closed-loop setpoint / at-setpoint / I-accumulator 20 ms; `kV` not applied in position mode; `kG`/`kCos` only in position and MAXMotion position modes; four-argument `setSetpoint` takes feedforward volts; output range [-1, 1]. SPARK gain units come from REV's units page (REVLib 2026) — verify. Internal loop rate and `FeedForwardConfig.kCosRatio` formula are undocumented.
- **Deck (2026) errors:** `SysIdRoutine.Direction.kForward`, `new SysIdRoutine.Config()`/`Mechanism` (v2 forms), `MathUtil` old package, `motor.set(...)` duty-cycle semantics; deck omits `ProfiledPIDController.reset`; "SysId tool or AdvantageScope" fit is wrong (AdvantageScope doesn't fit).
- **Not confirmed:** SysId fit rules of thumb (r² > ~0.9, acceleration r² 0.2–0.5, ReCalc) from wpilib-docs copy only; Data Log Tool and SysId start paths; every Try It on the practice robot (not run).

## Ch.55–56 (Flywheel & State Coordination; Drivetrain I) — version-sensitive facts (12-04-2026)

Read in allwpilib `v2027.0.0-alpha-8` sources/class files and REVLib 2027 alpha-9 source; re-check at release.

- **2027 renames (Ch.56):** `ChassisSpeeds` → `ChassisVelocities` (`vx`, `vy`, `omega`); `SwerveModuleState` → `SwerveModuleVelocity` (`velocity`); `DifferentialDriveWheelSpeeds` → `DifferentialDriveWheelVelocities` (`left`, `right`); `toWheelSpeeds`/`toSwerveModuleStates`/`desaturateWheelSpeeds` → `toWheelVelocities`/`toSwerveModuleVelocities`/`desaturateWheelVelocities`. `fromFieldRelativeSpeeds` is gone: use `toRobotRelative` / `toFieldRelative`. `optimize` is an instance method returning a new object; `cosineScale` is a new instance method; `desaturate*` return new objects. `MathUtil` is `org.wpilib.math.util.MathUtil`. wpilib-docs kinematics pages (commit 6e596bf) still mix old and new names.
- **Heading wording:** `toRobotRelative`/`toFieldRelative` Javadoc still says heading zero faces "directly away from your alliance station wall" (older per-alliance wording); the 2027 frame (Lesson 46.1) has heading 0 = +X for both alliances. Not checked against allwpilib `main`.
- **Piston limits:** `SwerveDriveKinematics` (incl. `desaturateWheelVelocities`) needs EJML (`NoClassDefFoundError: org/ejml/simple/ConstMatrix`): text only; the 56.2 exercise uses plain Java checked against the real class locally. `SlewRateLimiter` needs `wpiutiljni` (text only; 3-arg constructor takes the falling limit as a negative number). `Debouncer` needs `MathSharedStore` set up on Piston (exercises provide a `FakeClock`). `BangBangController` does not exist in the 2027 jars.
- **Behavior:** differential kinematics silently ignores `vy`; a stopped swerve chassis returns each module's last angle at speed 0; `PIDController` default tolerance 0.05 means 0.05 RPM on a flywheel (set it explicitly); `Debouncer` `RISING` passes a drop to false immediately, window counted from the last baseline-side sample.
- **Commands v3 used:** `Command.withTimeout(Time)`, `Trigger.whileTrue`, `Scheduler.schedule/cancel`, `Command.noRequirements(...).named(...)`, `Mechanism.runRepeatedly`.
- **REVLib 2027 alpha-9 (text only):** `SparkMax(CANPort, int, MotorType)`, `IdleMode.kCoast`, `smartCurrentLimit(int)`, `getVelocity` as `Signal<Double>` in RPM, `setVoltage`, `getClosedLoopController()`, `closedLoop.pid`, `setSetpoint(double, ControlType.kVelocity[, ClosedLoopSlot.kSlot0, double])`. Not stated in source: SPARK velocity averaging/filtering and onboard loop rate.
- **Unconfirmed:** which alliance driver faces which direction (derived from 46.1 + general layout); `XboxController` deadband setters vs `CommandXboxController.getHID()` (returns `CommandGenericHID`).
- **Decisions:** Ch.55 flywheel kept in RPM (Joe, 12-04-2026) although 34.4 teaches SI/Units through the IO layer; ready tolerance, debounce window, 0–12 V clamp and every plant constant are labeled examples.

## Ch.57-58 (Drivetrain II, Odometry & Pose Estimation) — 12-04-2026

Sources: allwpilib `v2027.0.0-alpha-8` class files, REVLib `2027.0.0-alpha-9`, AdvantageKit Spark swerve template (v27-alpha-7 capture).

**Version-sensitive APIs used**
- `SwerveModulePosition(distance, angle)`: fields `distance`, `angle` (2026: `distanceMeters`; the rename is from memory, not source-checked).
- Odometry/estimator: `getPose()` (no `getPoseMeters`); `resetPosition(gyro, positions, pose)`, `resetPose`, `resetTranslation`, `resetRotation`; estimator `getEstimatedPosition`, `update`, `updateWithTime`, `addVisionMeasurement(pose, ts[, stdDevs])`, `setVisionMeasurementStdDevs`, `sampleAt` (Optional).
- `VecBuilder` in `org.wpilib.math.linalg`; `Rotation2d.ZERO`/`PI` (no `kZero`); `Pose2d.ZERO`.
- `Translation2d.getAngle()` returns `Optional<Rotation2d>` (X-stop uses `new Rotation2d(x, y)`).
- `SwerveDriveKinematics.desaturateWheelVelocities` is static; `SwerveModuleVelocity` has struct/proto support.
- `CommandXboxController.menu()`/`view()` exist, no `start()`; `Mechanism.setDefaultCommand` can replace an earlier default.
- REVLib 2027: `SparkMax(CANPort, id, MotorType)`; `getAbsoluteEncoder()`, `AbsoluteEncoderConfig.Presets.REV_ThroughBoreEncoderV2` + `zeroOffset` [0,1); `RelativeEncoder` reads return `Signal` in motor rotations/RPM; `inverted(...)` on the absolute encoder (REVLib note says brushed-mode only; AK template uses it; lesson relies on the direction check).

**Piston limits**: ran `Pose2d`, `Transform2d`, `Twist2d`, `Rotation2d`, `SwerveModulePosition`, `SwerveModuleVelocity`, `DifferentialDriveOdometry`, `PIDController`, `SimpleMotorFeedforward`, `ChassisVelocities`, `MathUtil`. NOT: `SwerveDriveKinematics`, `SwerveDriveOdometry`, `SwerveDrivePoseEstimator`, `VecBuilder` (EJML). Real swerve classes were run on a laptop-side JVM (alpha-8 jars + EJML + natives, capped). A Debian 13 + natives Piston rebuild would unlock real swerve exercises.

**Unconfirmed**: estimator trust gain `σ_state/(σ_state+σ_vision)` per axis and default std devs (0.1 state / 0.9 vision) are inferred from runs, not source; absolute-encoder position unit (fraction of a turn) inferred from `zeroOffset` range; AdvantageKit `recordOutput` of `SwerveModuleVelocity[]` not run; 58.4 drift/sampling statements come from docs/template.

**Docs wrong for 2027**: WPILib `swerve-drive-odometry.rst` (`getPoseMeters`, 0° faces opponent station, start pose (5.0, 13.5) in old frame); `state-space-pose-estimators.rst` links a 2024 release; WPILib swerve pages show 2026 names; REV docs describe REVLib 2026; AdvantageKit template uses `SwerveModuleState`, `ChassisSpeeds`, `CANSparkMax`, on-controller loops and software offsets.

**Open for Joe**: gyro product + who writes `GyroIOReal`; module hardware, ratios, wheel size, CAN IDs, limits, gains; encoder preset; zero-heading via `resetRotation` (58.3) vs the 56.3/57.3 software offset; reset pose at auto start; controller layout (menu = zero heading, X = X-stop); alignment procedure/forward end.

**Ch.57-58 revision (Joe's answers, 12-04-2026)**: team modules are REV MAXSwerve, 14T pinion, reduction (45 x 22)/(14 x 15) = 4.7143:1, wheel 3 in (0.0762 m diameter), per REVrobotics/MAXSwerve-Java-Template `Constants.java` (checked 12-04-2026). CAN IDs: drive 11-14, turn 21-24 (pairing order FL, FR, BL, BR is the example's). Gyro: CTRE Pigeon 2 (may move to Pigeon 3; no code written). Start pose: set once at robot init, robot placed at the known start (no reset at auto start). Button label: Zero Heading. Ch.57 sim drive kV changed 0.12 -> 0.095 V per rad/s (module kV 2.49 V per m/s). Unverified: `ModuleIOSparkMax` not recompiled after the ratio edit; NEO/NEO 550/encoder hardware named as examples pending mentor confirmation; NEO free speed not stated.

## Ch.59-60 (PhotonVision; AprilTags & Pose) — 12-04-2026

Sources: PhotonVision repo `main` (commit 592690a, 12-02-2026; docs read as page sources via `gh api`, not docs.photonvision.org), PhotonLib source, allwpilib alpha-8 `PoseEstimator`, AdvantageKit 2027 vision template, WPILib docs commit 6e596bf. All PhotonLib code is text only.

**PhotonLib 2027**: newest 2027 tag `v2027.0.0-alpha-2` (05-27-2026) was built for WPILib alpha-6 (uses `AprilTagFieldLayout`, `org.wpilib.driverstation.Alert`); `main` uses `org.wpilib.fields.Field`, `org.wpilib.util.Alert`, `org.wpilib.math.linalg.Matrix` (matches allwpilib `main`, not alpha-8). No published PhotonLib confirmed to match alpha-8; a mentor must pick a release and check the coprocessor image. Lessons say "PhotonLib 2027" and use `Field`.
- APIs read: `PhotonCamera(String)`, `getAllUnreadResults()` (once per loop), `isConnected()`; `getLatestResult()` deprecated for removal; `PhotonPipelineResult` (`hasTargets`, `getTargets`, `getBestTarget` null if none, `getTimestampSeconds`, `getMultiTagResult` Optional); `PhotonTrackedTarget` (`getYaw` left positive per javadoc, `getPitch`, `getArea`, `getFiducialId`, `getPoseAmbiguity` -1 invalid, `getBestCameraToTarget`, `getAlternateCameraToTarget`); `PhotonPoseEstimator(Field, Transform3d)` with `estimateCoprocMultiTagPose` / `estimateLowestAmbiguityPose`, returning `Optional<EstimatedRobotPose>` (`estimatedPose`, `timestampSeconds`, `targetsUsed`, `strategy`); 2026 strategy-in-constructor form and `update(result)` removed in 2027; `VisionSystemSim`, `PhotonCameraSim` (short constructors load the default official field: pass the layout), `SimCameraProperties`.
- WPILib estimator keeps 1.5 s of history and silently drops older vision measurements. Camera tilted up has negative pitch (checked on Piston).

**Docs wrong/inconsistent for 2027**: multi-tag page says result is "on the BLUE ALLIANCE wall by convention" (2026 frame; whether PhotonVision uses the center origin is unconfirmed: lessons say check one tag by hand); coordinate-systems page says tag Y right vs javadoc/getting-target-data Y left (lessons avoid it); yaw sign contradicts between pages (javadoc: left positive); "camera to robot transform" wording but code wants robot-to-camera; getting-target-data still teaches `getLatestResult()`; calibration image counts disagree; several examples target the 2026 game; poseest example still imports `AprilTagFieldLayout`; AdvantageKit template field-bounds test assumes a corner origin (60.4 teaches `|x| > length/2`); hardware page's "5-10 amps" claim not repeated.

**Unconfirmed**: UI labels (docs pages only, Try It steps not run); AdvantageKit logging of `Transform3d` (stored as `Pose3d`); `Alert` 3-argument constructor from Lesson 51.3.

**Open for Joe**: camera model/coprocessor/mounts/resolution/names; robot origin for `robotToCamera` (floor under the drivetrain center used; PhotonVision says robot center); which field layout events use and whether the coprocessor uses center origin and the same file as robot code; gate thresholds (ambiguity 0.2, 4 m, 0.5 m height, 2 rad/s, std dev baselines 0.02 m / 0.06 rad from AdvantageKit's template) are labeled examples; PhotonLib already in the practice robot project?; top speed for latency examples; `Scheduler.addPeriodic` with a plain `Vision` class instead of a `Mechanism`.

## Ch.61 (Aiming & Drive-to-Pose) — 12-05-2026
- `HolonomicDriveController` exists in 2026 (`v2026.1.1`) but not in the alpha-8 jar or allwpilib `main` (head 55cd855); no replacement class found.
- `PIDController` and `ProfiledPIDController` (`reset(position, velocity)`, `enableContinuousInput`, `getSetpoint().velocity`) run on Piston; with continuous input, `ProfiledPIDController.calculate` changes the goal state object it holds.
- Used: `PoseEstimator.sampleAt(double)` -> `Optional<Pose2d>`; `Translation2d.getAngle()` -> `Optional`; `ChassisVelocities.toRobotRelative`/`toFieldRelative` (public `vx`,`vy`,`omega`); Commands v3 builder `until`, `whenExited`, `named`; `CommandXboxController.leftBumper/rightBumper/rightTrigger`.
- Unconfirmed: PhotonLib yaw sign/timestamps; behavior on blocks is reasoned, not observed; `whenExited` on `until` end read from source, not run; v3 methods compiled against stand-ins, not run; simulation tables use a made-up drivetrain model.
- AdvantageKit `joystickDriveAtAngle` template still uses 2026 names (provenance only).
- Open for Joe: mechanism facing side; example gains/limits (heading kP 4, drive-to-pose kP 2, 2.0 m/s, 5 cm / 2 deg for 10 loops); vision freshness gate 2.0 s and 3.0 m max; override threshold 0.3; example buttons (right bumper heading lock, right trigger aim, left bumper drive to pose); 0.25 s stale camera aim.

## Autonomous readiness check — 12-05-2026
- PathPlanner (mjansen4857/pathplanner): latest release v2026.1.2; no 2027 release. Branch `2027` (last commit 10-04-2026) builds against WPILib 2027.0.0-alpha-7 and `AutoBuilder.java` imports Commands **v2** (`org.wpilib.command2`); the course teaches Commands v3. Blocker/decision for Ch.63 (superseded 12-06-2026: Ch.63 teaches Choreo, see the section at the end of this file).
- Choreo: pre-release v2027.0.0-alpha-3 (09-13-2026); its Commands v3 / WPILib alpha-8 support not checked.

## Ch.62 (Autonomous I) — 12-05-2026 (read in alpha-8 source)
- `OpMode` lifecycle; `OpModeRobot` recreates the opmode after a disable; command scope is tied to the selected opmode's ID; disabling cancels only commands that need mechanisms plus their root command (a merely waiting routine survives a disable); `await` after `withTimeout` still reports success; conflicting commands in a group throw `IllegalArgumentException`; `Selectable.getSelected()` falls back to the default.
- Unconfirmed: autonomous period length (left unstated), field behavior between auto and teleop, default-selected opmode. Not run: opmodes, `Selectable`/`Tunables`, logging, Try It steps, hardware/sim. Piston: routine timings 8.16 s / 9.56 s / 3.00 s.
- 6328 deck is 2026-style (`autonomousInit`, `SendableChooser`, Commands v2 groups, odometry reset at auto start, unverified 15 s).
- Follow-ups for Joe: Lesson 25.7 says auto needs no separate cancel (not true for disable with the same opmode selected); Lesson 57.4 sets the joystick default in `Robot` (also runs between auto steps; 62.1 recommends teleop opmode); Ch.61.4 drive-assist refuses goals over 3 m (start-to-pickup is 3.54 m; 62.2 uses its own command). Open: multi start-spot choice vs one-time pose set; alliance unknown at init; opmode-per-routine vs Selectable; safe fallback routine.

## Ch.38.5 (Op Modes) and consistency pass — 12-05-2026 (alpha-8 source and scheduler runs)
- A disable ends and discards the opmode object but the selected opmode ID is unchanged, so its scope stays active: a waiting routine survives, and constructor bindings accumulate (one press ran 4 times after 3 disable/enable cycles). Binding inside a command scheduled in `start()` and canceled in `end()` fixes both. Re-check on new releases.
- Run with a stand-in for opmode ID, enabled flag, clock and buttons (plain `Trigger`); NOT run with real controller triggers, in simulation or on a robot.
- FMS: match mode takes one auto and one teleop opmode (docs.wpilib.org OpModes, FIRST DS introduction); FIRST DS README still says no current FIRST FMS is supported. Not confirmed on hardware.
- `MatchState.getAlliance()` is empty until a station is reported; team rule is to assume Red 1.
- PhotonLib: newest numbered 2027 release targets alpha-6; only the dev snapshot builds against alpha-8 (needs CameraServer and AprilTag vendordeps). Not installed or run.
- Follow-ups from Ch.62 now handled: 25.7 warning, 57.4 default moved to teleop opmode, unknown alliance = Red 1.

## Ch.63 path tool: Choreo — 12-06-2026
- Decision (Joe): Ch.63 teaches **Choreo** (docs for the app itself are Choreo's own). Students use their own Ch.57-58 drivetrain.
- Write Ch.63 against today's code; do not wait for a release. ChoreoLib's Commands v3 build (`choreo.commands3`) is merged on Choreo's `main` but its Maven artifact is not published yet; until it is, projects compile it from source. Update the chapter if the API changes.
- Frame (revised 12-06-2026): Ch.63 teaches Choreo's current corner origin (mirror flip, `fieldLength - x`), with note blocks on the differences from the 2027 center frame; Joe expects Choreo's updated code to change this, so update the note blocks then. Recheck on release: the frame, `AutoFactory`/`AutoRoutine` names, and that a routine will not start until the alliance is known (it mirrors paths for red).
- Elastic gets an in-depth lesson in this chapter (Lessons 31.1/31.3/31.4/36.1 only mention it).
- Recheck Ch.63 code and the exact names when the release is published. Choreo is the current tool, not a permanent one: if the team changes tools, add chapters or sections (more options) or rewrite them (full switch).
