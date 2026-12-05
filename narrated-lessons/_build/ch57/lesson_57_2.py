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


CONT = """turnFeedback.enableContinuousInput(-Math.PI, Math.PI);

// measurement 170 degrees, setpoint -170 degrees
// no continuous input:  -47.47 V   (the wrong direction)
// continuous input:     +2.79 V    (20 degrees the short way)"""

UNITS = """double metersPerSecond = inputs.driveVelocityRadPerSec * WHEEL_RADIUS_METERS;

private static final double DRIVE_KS_VOLTS = 0.1;
private static final double DRIVE_KV_VOLTS_PER_MPS = 2.49;
private static final double DRIVE_KP_VOLTS_PER_MPS = 0.4;
private static final double TURN_KP_VOLTS_PER_RAD = 8.0;"""

OPT = """Rotation2d current = getAngle();
SwerveModuleVelocity ready = wanted.optimize(current).cosineScale(current);"""

MOD1 = """private final PIDController turnFeedback = new PIDController(TURN_KP_VOLTS_PER_RAD, 0.0, 0.0);
private final PIDController driveFeedback = new PIDController(DRIVE_KP_VOLTS_PER_MPS, 0.0, 0.0);
private final SimpleMotorFeedforward driveFeedforward =
    new SimpleMotorFeedforward(DRIVE_KS_VOLTS, DRIVE_KV_VOLTS_PER_MPS);

public Module(int index, ModuleIO io)
{
    this.index = index;
    this.io = io;
    turnFeedback.enableContinuousInput(-Math.PI, Math.PI);
}

// Once per loop, from the drivetrain's refresh job
public void periodic()
{
    io.updateInputs(inputs);
    Logger.processInputs("Drive/Module" + index, inputs);
}"""

MOD2 = """public SwerveModuleVelocity runSetpoint(SwerveModuleVelocity wanted)
{
    Rotation2d current = getAngle();
    SwerveModuleVelocity ready = wanted.optimize(current).cosineScale(current);

    double turnVolts = turnFeedback.calculate(current.getRadians(), ready.angle.getRadians());
    double driveVolts = driveFeedforward.calculate(ready.velocity)
        + driveFeedback.calculate(getVelocityMetersPerSecond(), ready.velocity);
    send(driveVolts, turnVolts);

    return ready;
}"""

MOD3 = """// The one private door to the IO: never above the battery, never when a sensor is missing
private void send(double driveVolts, double turnVolts)
{
    double drive = Math.clamp(driveVolts, -MAX_VOLTS, MAX_VOLTS);
    double turn = Math.clamp(turnVolts, -MAX_VOLTS, MAX_VOLTS);

    if (!inputs.driveConnected || !inputs.turnConnected)
    {
        drive = 0.0;
        turn = 0.0;
    }
    io.setDriveVoltage(drive);
    io.setTurnVoltage(turn);
}"""

TRY = """Module module = new Module(0, new ModuleIOSim(Math.toRadians(170.0)));

Scheduler.getDefault().addPeriodic(module::periodic);
Scheduler.getDefault().addPeriodic(() ->
    module.runSetpoint(new SwerveModuleVelocity(1.0, Rotation2d.fromDegrees(-170.0))));
Scheduler.getDefault().addPeriodic(() ->
    System.out.println(module.getAngle().getDegrees() + " " + module.getVelocityMetersPerSecond()));"""

BEATS = [
    {"screen": _title("Controlling One Module", "A brain on top of the hardware: a speed and an angle in, two voltages out"),
     "speak": "Lesson fifty-seven point one gave one module a hardware boundary: it reports its angle and its wheel, and it accepts two voltages. This lesson puts a brain on top of it. The brain takes one swerve module velocity from lesson fifty-six point two, a speed and an angle, and turns it into those two voltages. It is a plain class named Module. By the end, one module can be told one meter per second at ninety degrees, and will get there, whichever way it was pointing."},
    {"screen": _bul("The Road Ahead", ["Two loops, two motors", "The turn loop and the circle", "The drive loop and units", "optimize and cosineScale first", "The Module class", "Watching it work, and the tuning order"]),
     "speak": "Here is the plan. Two loops, one for each motor. The turn loop, and the fact that an angle is a circle. The drive loop, and its units. Optimize and cosine scale, which come before the loops. The whole Module class. And then a run of it, and the order in which to tune. Nothing here is a new control idea. It is two loops you have already met, each placed where its measurement lives, with the module logic from lesson fifty-six point two placed in front of them."},
    {"screen": _bul("Two Loops, Two Motors", ["Turn loop: a position loop on the steering angle", "Measurement: turnPositionRad. Setpoint: the command's angle", "Feedback only: a PID with only a P (Lesson 53.2)", "Drive loop: a velocity loop on the wheel's speed", "Feedforward plus a little feedback (Lesson 53.4)", "A steering angle has no steady voltage, so feedback does the whole job"]),
     "speak": "A module needs two separate controllers, one for each motor. The turn loop controls the steering angle. Its measurement is the turn position from the absolute encoder, its setpoint is the command's angle, and its control law is feedback only, a P I D with only a P, from lesson fifty-three point two. The drive loop controls the wheel's speed. Its measurement is the drive velocity times the wheel radius, its setpoint is the command's velocity, and its control law is feedforward plus a little feedback, from lesson fifty-three point four. The turn loop is a position loop and the drive loop is a velocity loop. Lesson fifty-five point one explained that the second kind lives on feedforward: a spinning wheel needs a steady voltage just to keep its speed, and feedback only trims what is left. A steering angle has no such steady voltage. Once the wheel points the right way, the motor needs almost nothing, so feedback does the whole job."},
    {"screen": _bul("The Turn Loop", ["PIDController with only a P term", "Error in radians, output in volts: kP is volts per radian", "Example kP: 8.0", "Half a radian of error, about 29 degrees, asks for 4 volts"]),
     "speak": "The turn loop is a P I D controller with only a P term. The error is in radians and the output is in volts, so k P is volts per radian. With the example value of eight, an error of half a radian, about twenty-nine degrees, asks for four volts."},
    {"screen": _code("The Angle Is a Circle", CONT),
     "speak": "The new part is that the angle is a circle, exactly the trap lesson fifty-seven point one ended on. Suppose the wheel points at one hundred seventy degrees and the target is minus one hundred seventy. They are only twenty degrees apart. An ordinary controller sees an error of minus three hundred forty degrees and drives the wrong way round. Enable continuous input fixes it, by telling the controller that the two ends of the range are the same point. On a laptop, the same call to calculate gave very different answers. Without continuous input: minus forty-seven point four seven volts, which the robot would clamp to minus twelve, and in the wrong direction. With continuous input from minus pi to pi: plus two point seven nine volts, twenty degrees the short way."},
    {"screen": _bul("Continuous Input: Limits and Inputs", ["Without it, a wheel spins nearly a full turn the wrong way", "It happens whenever a command crosses the wrap point: often in a swerve", "Enable it only on something that really can turn without limit", "A module can. An arm cannot.", "Rotation2d already wraps into minus 180 to 180 degrees (Lesson 33.1)"]),
     "speak": "The first row is a wheel that spins nearly a full turn the wrong way, and does it whenever a command crosses the wrap point, which in a swerve is often. WPILib's guide adds a warning that applies the other way too: only enable continuous input on something that really can turn without limit. A module can. An arm cannot. The numbers passed to calculate are the angle's radians, from the module's own angle, and the setpoint's radians, both from Rotation2d. A Rotation2d has already wrapped its angle into minus one eighty to one eighty degrees, which is the same range as the controller."},
    {"screen": _bul("The Drive Loop and Units", ["Works in the same units as the command: meters per second", "The IO reports wheel radians per second", "Convert at the door, once: radians per second times wheel radius", "Rim speed is radius times angular speed (Lesson 34.3)", "Wheel radius: 0.0381 meters, the team's 3 inch wheel (Lesson 57.1)"]),
     "speak": "The drive loop works in the same units as the command: meters per second. The I O reports wheel radians per second, so the Module converts at the door, once, multiplying by the wheel radius. A point on the rim of a wheel moves at the radius times the angular speed, the same relation as lesson thirty-four point three. The wheel radius is the team's three inch wheel, from lesson fifty-seven point one: zero point zero seven six two meters across, so zero point zero three eight one. The line is the same as wheel turns times the circumference, because one turn is two pi radians and rolls pi times zero point zero seven six two meters. A wrong radius scales every speed the module believes it has, and every distance it reports, so check it against the real wheel. After this one line, nothing in the module thinks about radians again."},
    {"screen": _code("The Drive Loop's Gains", UNITS),
     "speak": "The control law is lesson fifty-three point four's. The feedforward gives the voltage the wheel needs to hold the wanted speed, and a little feedback trims the error. Simple motor feedforward takes k S of zero point one volts and k V of two point four nine volts per meter per second. As lesson fifty-three point four said, k V has the units of whatever speed you choose, so the same wheel in radians per second would have a different number. Two point four nine is the simulation's zero point zero nine five volts per radian per second, divided by the wheel radius, zero point zero three eight one meters, so the simulation matches. A smaller wheel needs more volts per meter per second for the same speed, which is why a k V cannot be copied between wheel sizes. The feedback is a P I D on the speed with an example k P of zero point four volts per meter per second, a small trim: a one meter per second error adds zero point four volts."},
    {"screen": _bul("Feedforward Does Most of the Work", ["Top speed 4.5 m/s: kS plus kV times 4.5 is about 11.3 volts", "Feedback only closes the small gap", "All four gains here are examples", "Your team's own kS and kV are measured on the real module (Lesson 54.4)", "They live in the constants"]),
     "speak": "At the real robot's top speed the feedforward alone is most of the voltage: k S plus k V times four point five meters per second is about eleven point three volts, and the feedback only closes the small gap. All four gains here are examples. Your team's own k S and k V are measured on the real module, as in lesson fifty-four point four, and live in the constants."},
    {"screen": _code("Before the Loops: optimize and cosineScale", OPT),
     "speak": "The command that arrives at the module is the output of the kinematics and of desaturation, from lesson fifty-six point two. It is not yet the command the loops should follow, because what the wheel should do depends on where it points right now. Lesson fifty-six point two explained both calls. Optimize flips the speed and adds one hundred eighty degrees when the turn would be more than ninety degrees. Cosine scale multiplies the speed by the cosine of the angle error, so the wheel does not drive hard in the wrong direction while it is still turning. Both return new objects, so the module follows ready, never wanted. And the same current angle goes into both."},
    {"screen": _code("The Module Class: Setup and Reading", MOD1),
     "speak": "Here is the Module class, in pieces. It does not know what a controller vendor is, only the module I O interface. It makes two P I D controllers and a feedforward. The constructor takes an index and the I O, and turns on continuous input for the turn loop. Periodic reads: it updates the inputs and logs them. Reading happens once per loop, whether anyone is commanding the module or not, so the logs and the measured states are always fresh."},
    {"screen": _code("The Module Class: runSetpoint", MOD2),
     "speak": "Run setpoint controls. It reads the current angle once, builds ready with optimize and cosine scale, then works out the turn volts from the turn feedback, and the drive volts as the feedforward of the ready velocity plus the drive feedback on the measured speed. It sends both voltages and returns ready. The drivetrain logs that next to what was asked for, and the difference between the two is the clearest picture of what optimize and cosine scale did."},
    {"screen": _code("The Module Class: One Private Door", MOD3),
     "speak": "Send is the one private door to the I O. It limits both voltages to the battery, plus or minus twelve volts, and it sends zero to both motors when either sensor is missing. A steering loop with no angle reading is dangerous, as lesson forty-one point six said, and a drive loop with no speed reading is blind. The structure is the same as lesson fifty-five point four's flywheel, one level down."},
    {"screen": _bul("What the Module Exposes", ["getPosition(): a distance and an angle, a SwerveModulePosition", "getVelocity(): a speed and an angle, a SwerveModuleVelocity", "Measured values, for logging and odometry", "WPILib 2026 named the field distanceMeters; 2027 names it distance", "Nothing in the class names a vendor: real IO, simulation or a test fake"]),
     "speak": "The module also exposes its measured position and velocity: a distance and an angle, and a speed and an angle. Swerve module position is the class WPILib's odometry takes, and the odometry chapter uses it. This lesson only produces it. In WPILib twenty twenty-six the field was named distance meters; in twenty twenty-seven it is named distance. And nothing in the class names a vendor, so it runs on the real I O, on the simulation and on a test fake."},
    {"screen": _bul("Watching It Work: Three Cases", ["1 m/s at 90 degrees from 0: speed used starts at 0.00, reaches 1.00 by loop 10", "1 m/s at minus 170 from 170: angle goes 170, minus 174.1, settles at minus 170", "1 m/s at 170 from 0: speed used minus 0.98 at minus 10 degrees, settles at minus 10", "Each row is a loop of 20 ms; from a laptop run"]),
     "speak": "Here is one module in the simulation of lesson fifty-seven point one, with this Module, from a run on a laptop. Each row is a loop of twenty milliseconds, and the command is one meter per second. First case, ninety degrees from a start of zero. At loop zero the error is ninety degrees, so the speed the module used is zero. By loop five the angle is seventy-one point three degrees and the used speed is zero point nine five. By loop ten it is eighty-six point two and one point zero zero, and by loop thirty it has settled at ninety. Second case, minus one hundred seventy from a start of one seventy. At loop zero the error is twenty degrees, and the cosine of twenty degrees is about zero point nine four, so the module used zero point nine four. By loop five the angle is minus one seventy-four point one, and by loop twenty it has settled at minus one seventy. Third case, one hundred seventy degrees from a start of zero. At loop zero the module used minus zero point nine eight, at minus ten degrees, and it settled at minus ten degrees with a speed of minus one."},
    {"screen": _bul("Reading the Three Cases", ["First: cosineScale. The module barely drives while it steers", "Second: continuous input. 170 through 180 to minus 174: a 20 degree turn, never the long way", "Third: optimize. The wheel turns only 10 degrees, to minus 10, and rolls backward", "A negative speed is legal (Lesson 56.2): nothing may clamp it to zero"]),
     "speak": "Read the three cases as three of the tools. The first is cosine scale. For the first loops the module barely drives, and the wheel's speed comes in as the angle lines up, so the robot is not pushed sideways while the module steers. The second is continuous input. The wheel goes from one seventy through one eighty to minus one seventy-four and settles at minus one seventy, a twenty degree turn. It never swings the long way round. The third is optimize. The command is one seventy degrees, but the wheel turns only ten degrees, to minus ten, and rolls backward at one meter per second, which pushes the robot the same way. Notice the negative speed. It is legal, from lesson fifty-six point two, so nothing may clamp it to zero."},
    {"screen": _bul("Tuning Order", ["Robot on blocks (Lesson 41.6)", "1. Turn loop first: small kP, a step of a few degrees, then larger; also across the wrap point", "2. Drive loop next: measure kS and kV, let feedforward do most of it, then a small kP", "3. Only then both at once, then the floor at low speed", "Loops can also run on the controller (Lesson 53.5): only the IO changes"]),
     "speak": "Tune in the order in which each loop depends on the last, with the robot on blocks. Turn loop first. It needs no wheel speed and no floor. Start with a small k P and command a step of a few degrees, then a larger one. Watch the angle and the command together, as in lesson forty-nine point two. If the wheel overshoots and rings, lower the gain. If it creeps, raise it. Check a step across the wrap point too, from one seventy to minus one seventy and back. Drive loop next. Command a speed and watch the wheel's speed. Measure k S and k V first and let feedforward do most of the work, then add the small k P. Only then both at once, with a heading that changes, and finally on the floor at low speed. The loops can also run on the controller itself, as lesson fifty-three point five explained for a flywheel. Then only the I O changes, and the Module passes its targets down. This chapter keeps the loops in the robot's code because that is where you can see them, log them and test them."},
    {"screen": _bul("Common Pitfalls (1)", ["Leaving continuous input off", "Enabling continuous input with the wrong range", "Following wanted instead of ready", "Passing different current angles to optimize and cosineScale", "Clamping the drive speed to zero or more"]),
     "speak": "Pitfalls. Leaving continuous input off. The module works until a command crosses the wrap point, and then a wheel spins the long way round. The bug looks random until you plot the angle. Enabling continuous input with the wrong range: it is minus pi to pi for radians, and degrees in a radians controller makes the same point wrong. Following wanted instead of ready. Passing different current angles to optimize and cosine scale: read the angle once and use it for both. And clamping the drive speed to zero or more, when after optimize a negative speed is normal."},
    {"screen": _bul("Common Pitfalls (2)", ["Mixing meters and radians", "Using the gains of one wheel for another", "Tuning both loops at once", "Letting a missing sensor keep driving"]),
     "speak": "More pitfalls. Mixing meters and radians. The measurement and the setpoint of the drive loop must both be in meters per second, and a mismatch looks like a bad gain. Using the gains of one wheel for another: k V depends on the wheel radius and the gearing, so a different wheel or ratio needs a measured k V. Tuning both loops at once, when a turn loop that rings looks like a drive problem, and the reverse. And letting a missing sensor keep driving. If either sensor is disconnected, send zero to both motors."},
    {"screen": _bul("Key Takeaways", ["A Module ties the IO to a setpoint: a turn position loop and a drive velocity loop", "Turn loop: P-only, volts per radian, continuous input from minus pi to pi", "Drive loop: meters per second, SimpleMotorFeedforward(kS, kV) plus a small P", "Follow wanted.optimize(current).cosineScale(current); both return new objects", "periodic() reads; runSetpoint() controls and returns what it used; one private send()", "Tune the turn loop first, then the drive loop, on blocks"]),
     "speak": "Takeaways. A Module ties the I O to a setpoint with two loops: a turn position loop and a drive velocity loop. The turn loop is a P-only controller in volts per radian with continuous input from minus pi to pi, so it always takes the short way round. The drive loop works in meters per second, the I O's radians per second times the wheel radius, with simple motor feedforward plus a small P. Before the loops, the module follows optimize then cosine scale, and both return new objects. Periodic reads once per loop. Run setpoint controls when a command asks, returns what it really used, and goes through one private send that limits the voltage and zeroes both motors if a sensor is missing. The module exposes its measured position and velocity for logging and odometry. And tune the turn loop first, then the drive loop, with the robot on blocks."},
    {"screen": _code("Try It Yourself: The Code", TRY),
     "speak": "The lesson page has steps for your laptop, in simulation, using the plain Java files from lesson fifty-seven point one and this lesson. They were not run in your project when the lesson was written, so tell a mentor if a name differs. Add the Module file next to the other two. In the constructor of your Robot class, make a module that starts at one seventy degrees. Give the scheduler two jobs, in this order: the module's periodic, then a run setpoint of one meter per second at minus one seventy degrees. Add a third job that prints the angle and the speed. It needs three imports, listed on the lesson page."},
    {"screen": _bul("Try It Yourself: Steps", ["Simulate, click Teleoperated: angle 170 through 180 to about minus 174, settles at minus 170", "Comment out enableContinuousInput: the angle travels the long way round", "Command 1.0 at 170 degrees from a start of 0: negative speed, settles at about minus 10", "DRIVE_KP to 0.0: speed still settles almost exactly, only more slowly", "Delete the added lines"]),
     "speak": "Run simulation and click Teleoperated. You should see the angle go from one seventy through one eighty to about minus one seventy-four and settle at minus one seventy, with the speed rising toward one. Step two: comment out the enable continuous input line and run again. The angle should now travel the long way round, through ninety, zero and minus ninety, before reaching minus one seventy. Put the line back. Step three: change the command to one meter per second at one hundred seventy degrees, with a starting angle of zero. You should see a negative speed and an angle that settles at about minus ten. Step four: change the drive k P to zero. The speed should still settle almost exactly on the command, only more slowly, because the feedforward does most of the work. Put it back, and delete the added lines when you are done."},
]
