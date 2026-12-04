import html as _h

EYEBROW = "Ch. 57 &middot; Drivetrain II"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


GYRO = """public interface GyroIO
{
    @AutoLog
    public static class GyroIOInputs
    {
        public boolean connected = false;
        public double yawPositionRad = 0.0;
        public double yawVelocityRadPerSec = 0.0;
    }

    void updateInputs(GyroIOInputs inputs);
}"""

GYROSIM = """public class GyroIOSim implements GyroIO
{
    private double yawPositionRad = 0.0;
    private double yawVelocityRadPerSec = 0.0;

    // Simulation only, not part of GyroIO
    public void turn(double omegaRadPerSec, double seconds)
    {
        yawPositionRad += omegaRadPerSec * seconds;
        yawVelocityRadPerSec = omegaRadPerSec;
    }
}"""

DRIVE1 = """// Order everywhere: front left, front right, back left, back right (Lesson 56.2)
private static final Translation2d[] MODULE_LOCATIONS = {
    new Translation2d(0.3, 0.3),
    new Translation2d(0.3, -0.3),
    new Translation2d(-0.3, 0.3),
    new Translation2d(-0.3, -0.3)
};
private static final double MAX_MODULE_SPEED_METERS_PER_SECOND = 4.5;

private final SwerveDriveKinematics kinematics = new SwerveDriveKinematics(MODULE_LOCATIONS);
private final Module[] modules = new Module[4];"""

DRIVE2 = """Scheduler.getDefault().addPeriodic(() -> {
    gyroIO.updateInputs(gyroInputs);
    Logger.processInputs("Drive/Gyro", gyroInputs);
    for (Module module : modules)
    {
        module.periodic();
    }
    Logger.recordOutput("SwerveStates/Measured", getModuleVelocities());
    Logger.recordOutput("SwerveChassisSpeeds/Measured", getChassisVelocities());
});
setDefaultCommand(stopCommand());"""

HEAD = """public Rotation2d heading()
{
    Rotation2d away = AllianceFlip.isRed() ? Rotation2d.ZERO : Rotation2d.PI;
    return new Rotation2d(gyroInputs.yawPositionRad).minus(yawAtZero).plus(away);
}

public void zeroHeading()
{
    yawAtZero = new Rotation2d(gyroInputs.yawPositionRad);
}"""

RUNV = """public void runVelocity(ChassisVelocities robotRelative)
{
    SwerveModuleVelocity[] wanted = kinematics.toSwerveModuleVelocities(robotRelative);
    SwerveModuleVelocity[] limited =
        SwerveDriveKinematics.desaturateWheelVelocities(wanted, MAX_MODULE_SPEED_METERS_PER_SECOND);

    SwerveModuleVelocity[] used = new SwerveModuleVelocity[4];
    for (int i = 0; i < 4; i++)
    {
        used[i] = modules[i].runSetpoint(limited[i]);
    }
    Logger.recordOutput("SwerveStates/Setpoints", limited);
    Logger.recordOutput("SwerveStates/SetpointsOptimized", used);
    Logger.recordOutput("SwerveChassisSpeeds/Setpoints", robotRelative);
}"""

XCODE = """xAngles[i] = new Rotation2d(MODULE_LOCATIONS[i].getX(), MODULE_LOCATIONS[i].getY());

public void stopWithX()
{
    for (int i = 0; i < 4; i++)
    {
        wanted[i] = new SwerveModuleVelocity(0.0, xAngles[i]);
        used[i] = modules[i].runSetpoint(wanted[i]);
    }
}

public Command stopCommand()
{
    return runRepeatedly(() -> runVelocity(new ChassisVelocities()))
        .withPriority(Command.LOWEST_PRIORITY)
        .named("Stop Drive");
}

public Command xCommand()
{
    return runRepeatedly(this::stopWithX).named("Stop With X");
}"""

TRY = """GyroIOSim gyro = new GyroIOSim();
Drive drive = new Drive(gyro, new ModuleIOSim(0.0), new ModuleIOSim(0.0),
    new ModuleIOSim(0.0), new ModuleIOSim(0.0));

driver.a().whileTrue(drive.xCommand());"""

BEATS = [
    {"screen": _title("The Drive Subsystem", "Four modules, the kinematics, the gyro and the logs in one place"),
     "speak": "One module can now follow a command. This lesson builds the part that owns four of them: the Drive subsystem. It takes chassis velocities for the whole robot, runs lesson fifty-six point two's chain, kinematics and then desaturation, and hands one command to each module. It also owns the gyro, the logs, and the stopping behaviors. The driver's stick and the first drive are lesson fifty-seven point four."},
    {"screen": _bul("The Road Ahead", ["The files, and the layers", "The gyro behind an interface", "The Drive class", "The chain, in numbers", "Logging: what to record", "Stopping: zero speed and the X"]),
     "speak": "Here is the plan. The files, and the layers they form. The gyro behind an interface. The Drive class. The chain, in numbers. What to log. And two kinds of stop: zero speed, and the X."},
    {"screen": _bul("The Layers", ["Bottom: hardware, behind IO interfaces (Lesson 57.1)", "Above it: one Module per wheel (Lesson 57.2)", "Above that: Drive, the only class that knows there are four modules", "Everything above talks to Drive and nothing else", "The driver's command, autonomous, later the pose estimator"]),
     "speak": "Think of the layers as a stack. At the bottom is hardware, behind I O interfaces. Above it, one Module per wheel. Above that, this subsystem, which is the only class that knows there are four modules, where they are, and what the robot as a whole is doing. Everything above it, the driver's command, autonomous, and later the pose estimator, talks to Drive and nothing else."},
    {"screen": _bul("The Files", ["GyroIO and GyroIOSim: the heading, behind an interface (plain Java)", "ModuleIO, ModuleIOSim, ModuleIOSparkMax: one module's hardware", "Simulation runs on a laptop; the real class does not", "Module: one module's two loops (runs on a laptop)", "Drive: four modules, the kinematics, the gyro, the logs"]),
     "speak": "The files. Gyro I O and Gyro I O sim hold the robot's heading behind an interface, in plain Java that runs on a laptop. Module I O, its simulation and its real implementation are one module's hardware, from lesson fifty-seven point one. The simulation runs on a laptop, and the real class does not. Module is one module's two loops, and it runs on a laptop. And Drive holds four modules, the kinematics, the gyro and the logs, and runs on a laptop with the simulation I O."},
    {"screen": _code("The Gyro Behind an Interface", GYRO),
     "speak": "The subsystem needs one fact from the gyro: the robot's heading, from lesson fifty-six point three. The gyro is a sensor, so it gets the same treatment as a motor: an I O interface, with the real device behind one implementation and a simulation behind another. The team's gyro is a C T R E Pigeon 2. The team may change gyros later, and the interface hides which one is in use. The inputs are a connected flag, the yaw position in radians, and the yaw velocity in radians per second. The yaw is continuous, counter-clockwise positive, as in lesson forty-one point four: three full turns read about eighteen point eight five, not zero, and Rotation2d wraps it when it is used."},
    {"screen": _code("The Simulated Gyro", GYROSIM),
     "speak": "The simulation is a few lines. A simulated gyro has nothing to measure, so it needs to be told how the robot turned. Turn is an extra method of this class only, like lose R P M in lesson fifty-five point four. Lesson fifty-seven point four calls it with the spin that the wheels produced. The real implementation, for the team's Pigeon 2, reads the gyro as lesson forty-two point four did, and fills the same three fields. It needs the vendor's library, so it is not written here. If the team changes gyros, only that class changes, and the Drive never does."},
    {"screen": _code("The Drive Class: Layout", DRIVE1),
     "speak": "Now the Drive class, in pieces. The module order is front left, front right, back left, back right, as in lesson fifty-six point two. The locations are zero point three meters from the center, a made-up zero point six meter square. The module speed limit is four point five meters per second, an example. The kinematics is built from the locations, and there is one array of four modules."},
    {"screen": _code("The Drive Class: The Refresh Job", DRIVE2),
     "speak": "The constructor adds a refresh job through the scheduler's add periodic. Each loop it updates the gyro inputs and logs them, calls periodic on every module, and records the measured module velocities and the measured chassis velocities. Then it sets the default command to stop. That follows lesson forty-three point one: the refresh job reads and records and controls nothing. Control happens inside commands, and a lowest-priority default command, the stop command, covers the times when nothing else does. Lesson fifty-seven point four replaces that default with the driver's command."},
    {"screen": _code("heading() and zeroHeading()", HEAD),
     "speak": "Heading is lesson fifty-six point three. It is the gyro's reading since the last zero, plus the direction away from the driver for the current alliance: zero for red, a half turn for blue. Zero heading is what the driver's button calls. It stores the current yaw as the new zero. The alliance is asked every loop and never stored. Alliance flip is the class from lesson forty-six point four. It reads the Driver Station, so it is text only here, and the examples below use a stand-in that always says red."},
    {"screen": _code("runVelocity: the Whole Chain", RUNV),
     "speak": "Run velocity is the whole chain of lesson fifty-six point two. It takes robot-relative velocities in. To swerve module velocities is the inverse kinematics. Desaturate wheel velocities scales all four by the same factor if any module would exceed the limit. Then each module runs its setpoint, and the module does optimize and cosine scale itself, because only it knows its own angle. Each module's run setpoint returns the command it really used, so the subsystem can log what was asked and what was done side by side."},
    {"screen": _bul("One Order, Everywhere", ["Kinematics locations, the four IO objects, the modules array, every logged array", "Index 1 means front right in all of them", "Decided once, used everywhere (Lesson 56.2)", "Locations: 0.3 meters from the center, a made-up 0.6 meter square"]),
     "speak": "The module order is the order in the locations array, and it is also the order of the four I O objects the constructor takes, of the modules array, and of every array that is logged. It is the one decision made once and used everywhere. Index one means front right in all of them. The locations are zero point three meters from the center, a made-up zero point six meter square."},
    {"screen": _bul("The Chain, in Numbers", ["Driver asks 4.0 m/s forward and a spin of 6.0 rad/s; module limit 4.5 m/s", "Wanted: front left 2.84 at 39 degrees, front right 6.07 at 17", "Wanted: back left 2.84 at minus 39, back right 6.07 at minus 17", "Limited: 2.11 and 4.50, angles unchanged", "Scale factor: 4.5 over 6.07 is 0.74"]),
     "speak": "Here is run velocity on a hard request, from a laptop run of the real kinematics. The driver asks for four meters per second forward and a spin of six radians per second, and the example module limit is four point five. The inverse kinematics wants two point eight four meters per second at thirty-nine degrees for front left, six point zero seven at seventeen degrees for front right, two point eight four at minus thirty-nine for back left, and six point zero seven at minus seventeen for back right. After desaturation, the limited commands are two point one one and four point five zero, with the same angles. The two right-hand modules asked for six point zero seven, more than four point five, so every module was scaled by four point five divided by six point zero seven, which is zero point seven four."},
    {"screen": _bul("Why the Same Factor", ["Angles did not change; ratios between modules did not change", "The robot travels the same shape of motion, only slower", "Cut each module to 4.5 on its own: the two slow ones would not be cut at all", "The robot would go somewhere different from where the driver pointed"]),
     "speak": "The angles did not change and the ratios between modules did not change. The robot still travels the same shape of motion, only slower. If each module had been cut to four point five on its own, the two slow ones would not have been cut at all, and the robot would have gone somewhere different from where the driver pointed it."},
    {"screen": _bul("Logging: What to Record", ["Drive/Gyro and Drive/Module0 to Drive/Module3: what the hardware reported", "SwerveStates/Measured and SwerveChassisSpeeds/Measured", "SwerveStates/Setpoints: what kinematics asked for, after desaturation", "SwerveStates/SetpointsOptimized: what each module really followed", "SwerveChassisSpeeds/Setpoints: what the driver or autonomous asked for"]),
     "speak": "Three groups of data get logged, as in lessons forty-seven point two and forty-seven point three. The inputs, from process inputs: Drive slash Gyro, and Drive slash Module zero to Module three, what the hardware reported. Swerve states Measured is the four modules' measured speed and angle, and swerve chassis speeds Measured is the robot's measured motion, worked out from the wheels. Swerve states Setpoints is what the kinematics asked for, after desaturation. Swerve states Setpoints Optimized is what each module really followed, after optimize and cosine scale. And swerve chassis speeds Setpoints is what the driver, or autonomous, asked for."},
    {"screen": _bul("Seeing It in AdvantageScope", ["The arrays are SwerveModuleVelocity; the single values are ChassisVelocities", "The Swerve tab draws them as arrows on a diagram of the robot", "Plot Setpoints against Measured for one module's speed and angle (Lesson 49.2)", "A module that lags, overshoots or rings shows in one picture", "It is how Lesson 57.2's gains get tuned"]),
     "speak": "The two arrays are of swerve module velocity, and the two single values are chassis velocities. AdvantageScope's Swerve tab reads exactly those types, and draws them as arrows on a diagram of the robot, with the robot's rotation if you give it one. WPILib's classes support the struct format that AdvantageKit and AdvantageScope read, so one line of record output should be all it takes. Lesson forty-nine point two's graph puts the setpoint and the measured value on one plot, and the same works here. Plot setpoints against measured for one module's speed and one module's angle. A module that lags, overshoots or rings shows in one picture, and it is how lesson fifty-seven point two's gains get tuned."},
    {"screen": _bul("The Measured Chassis Velocity", ["getChassisVelocities() runs the kinematics backward (Lesson 56.2)", "Four measured modules in; the robot's real vx, vy and omega out", "What the robot actually did, as opposed to what it was told", "Odometry and pose estimation builds on exactly this direction"]),
     "speak": "The measured chassis velocity is worth a second look. Get chassis velocities runs the kinematics backward, as in lesson fifty-six point two: four measured modules in, the robot's real V x, V y and omega out. It is what the robot actually did, as opposed to what it was told. The odometry chapter builds on exactly this direction."},
    {"screen": _bul("Stopping: Zero Speed and the X", ["runVelocity(new ChassisVelocities()): asks for zero; the wheels keep their last angle", "Brake mode holds the robot against a gentle push; this is the default", "stopWithX(): each wheel points along the line from the center to its module", "Any push has some part across a wheel's rolling direction", "What a robot does while waiting to be scored on, or while a defender leans on it"]),
     "speak": "There are two different stops, and they do different jobs. Run velocity with an empty chassis velocities asks for zero. Lesson fifty-six point two showed that a stopped chassis returns each module's last angle with a speed of zero, so the wheels stay where they were, and the drive motors, in brake mode, hold the robot against a gentle push. This is the default. Stop with X turns every wheel so that it points along the line from the center of the robot to that module, forming an X. A wheel can only roll along the direction it points, so with all four pointing at the center, any push on the robot has some part across at least one wheel's rolling direction. The robot resists being pushed or spun. It is what a robot does while it waits to be scored on, or while a defender leans on it."},
    {"screen": _code("The X and the Stop Commands", XCODE),
     "speak": "The X angles come from the module locations themselves: the direction of the vector from the center to the module, built with new Rotation2d of x and y. For the example layout, in order, that gives forty-five degrees, minus forty-five, one thirty-five and minus one thirty-five. In WPILib twenty twenty-seven, Translation2d get angle returns an Optional, because the angle of a zero vector does not exist. Building the Rotation2d from the two components avoids that for a module that is not at the center. Stop with X gives every module a zero-speed command at its X angle. The stop command repeats run velocity with nothing, at the lowest priority. The X command repeats stop with X."},
    {"screen": _bul("The X and optimize", ["Each module still runs optimize: no wheel turns more than 90 degrees", "Front left 45: turns 45. Front right minus 45: turns 45", "Back left 135 becomes minus 45; back right minus 135 becomes 45", "The wheel's line is the same either way", "A laptop run settled at 45, minus 45, minus 45 and 45, with zero speed"]),
     "speak": "Each module still runs optimize, so a wheel never turns more than ninety degrees to get into the X. Starting from forward, front left goes to forty-five and front right to minus forty-five, each turning forty-five degrees. The back wheels are told one thirty-five and minus one thirty-five, which is more than ninety degrees away from zero, so optimize points them at minus forty-five and forty-five instead and reverses their zero speed. The wheel's line is the same either way. A laptop run of the simulation settled in exactly that X: forty-five, minus forty-five, minus forty-five and forty-five, with zero speed."},
    {"screen": _bul("Holding the X", ["Do not hold an X forever without a reason", "The wheels are in brake mode and fight any push", "A driver pushing the stick during an X needs the X to end first", "Lesson 57.4 puts it on a held button: release, and the default takes over"]),
     "speak": "A robot should not hold an X forever without a reason. The wheels are in brake mode and fight any push, so a driver who pushes the stick while an X is held needs the X command to end first. Lesson fifty-seven point four puts it on a button that is held, so releasing the button ends it and the default command takes over."},
    {"screen": _bul("Common Pitfalls (1)", ["A different module order in different places", "Desaturating after the modules have been commanded", "Cutting each module to the limit separately", "Throwing away the return of desaturateWheelVelocities or runSetpoint", "Logging only what was asked for"]),
     "speak": "Pitfalls. A different module order in different places. Nothing reports the mix-up, and modules swap corners. Desaturating after the modules have been commanded: desaturation changes the four commands together, so it has to come before any module acts. Cutting each module to the limit separately, which changes the ratios between modules and so the direction of travel. Throwing away the return of desaturate wheel velocities or run setpoint. The first returns a new array, and the second is what to log. And logging only what was asked for. The setpoint with no measurement cannot show a lagging module."},
    {"screen": _bul("Common Pitfalls (2)", ["Putting a decision in the IO", "Storing the alliance", "Giving the drive a default command that moves it", "Holding the X while trying to drive", "Using getAngle() on a Translation2d as if it returned a Rotation2d"]),
     "speak": "More pitfalls. Putting a decision in the I O. A clamp or a ready check in the real class would be missing from the simulation and from tests, so the I O converts and reports. Storing the alliance, when heading and the driver's command ask each loop. Giving the drive a default command that moves it. The default should stop the robot, so a robot with no driver does nothing. Holding the X while trying to drive, because the X owns the drivetrain and the driver's command waits until it ends. And using get angle on a Translation2d as if it returned a Rotation2d. In twenty twenty-seven it returns an Optional."},
    {"screen": _bul("Key Takeaways", ["Drive owns four Modules, the kinematics and the gyro", "The gyro sits behind its own IO: continuous yaw in radians, a simulation that is told how the robot turned", "runVelocity: toSwerveModuleVelocities, desaturate, each module's command", "Desaturation scales all four by the same factor: same angles, same ratios, only slower", "Log inputs, measured, setpoint and optimized velocities; plot setpoint against measurement", "Two stops: zero speed, and the X built with new Rotation2d(x, y)"]),
     "speak": "Takeaways. The Drive subsystem owns four Modules, the kinematics and the gyro, and is the only class that knows there are four modules and where they are. The gyro sits behind its own I O interface, with continuous yaw in radians and a simulation that is told how the robot turned. Run velocity takes robot-relative velocities, converts them, desaturates them, and gives each module its command. Desaturation scales all four by the same factor, so angles and ratios stay the same and the robot only goes slower. Log the inputs, then the measured, setpoint and optimized module velocities and the chassis velocities, and plot a setpoint against its measurement. The measured chassis velocity is the kinematics run backward on the measured modules. Stopping has two forms: zero speed, where the wheels keep their angles, and the X. And the refresh job reads and records every loop, commands control, and a lowest-priority default command stops the robot."},
    {"screen": _code("Try It Yourself: The Code", TRY),
     "speak": "The lesson page has steps for your laptop, in simulation, using the plain Java files from lessons fifty-seven point one and fifty-seven point two and this one. They were not run in your project when the lesson was written, so tell a mentor if a name differs. Add the gyro files and the Drive file next to the module files. You need the lesson forty-six point four alliance flip class too. If your project does not have it yet, write a two-line stand-in that returns true from is red. Then create the subsystem with simulated I O, keeping the gyro in a variable, and hold the X with a button in the simulation."},
    {"screen": _bul("Try It Yourself: Steps", ["Print the limited wheels for (4.0, 0.0, 6.0) with limit 4.5: expect 4.5; without desaturate, about 6.07", "Hold the X button, open the log, add SwerveStates/Measured to the Swerve tab", "The four wheels settle into an X; release returns to the default stop", "Plot Setpoints and SetpointsOptimized for back left: 135 against minus 45", "Undo with git restore, or delete the added files"]),
     "speak": "Step three: print what the wheels would be told, without any hardware, for four, zero, six with a limit of four point five. You should see four point five. Remove the desaturate call and you should see about six point zero seven. Step four: run simulation, click Teleoperated, hold the button, and open the log in AdvantageScope. Add swerve states Measured to the Swerve tab. You should see the four wheels settle into an X, and return to the default stop when the button is released. Step five: plot setpoints and setpoints optimized for the back left module during that test. They should differ in the angle and the sign: the optimized one points at minus forty-five degrees, where the setpoint says one thirty-five. Last, undo your changes with git restore, from lesson thirty point four, or delete the added files."},
]
