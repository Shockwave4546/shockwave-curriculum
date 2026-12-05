import html as _h

EYEBROW = "Ch. 56 &middot; Drivetrain I"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


CHASSIS = """import org.wpilib.math.kinematics.ChassisVelocities;

ChassisVelocities velocities = new ChassisVelocities(2.0, 0.0, 1.0);
System.out.println(velocities);

// ChassisVelocities(Vx: 2.00 m/s, Vy: 0.00 m/s, Omega: 1.00 rad/s)"""

DIFF = """DifferentialDriveKinematics kinematics = new DifferentialDriveKinematics(0.6);

DifferentialDriveWheelVelocities wheels =
    kinematics.toWheelVelocities(new ChassisVelocities(2.0, 0.0, 1.0));

System.out.println(wheels.left + " " + wheels.right);   // 1.7 2.3

// left  = vx - (trackWidth / 2) * omega
// right = vx + (trackWidth / 2) * omega"""

BACK = """ChassisVelocities robot =
    kinematics.toChassisVelocities(new DifferentialDriveWheelVelocities(2.0, 3.0));

// ChassisVelocities(Vx: 2.50 m/s, Vy: 0.00 m/s, Omega: 1.67 rad/s)"""

DESAT = """DifferentialDriveWheelVelocities wanted =
    kinematics.toWheelVelocities(new ChassisVelocities(3.0, 0.0, 2.0));
// left 2.4, right 3.6: the right side is above the 3.0 limit

DifferentialDriveWheelVelocities limited = wanted.desaturate(3.0);
// left 2.0, right 3.0   (a NEW object; wanted is unchanged)"""

SPARK = """private static final double WHEEL_DIAMETER_METERS = 0.1;   // example
private static final double GEAR_RATIO = 8.0;              // example

private void setLeftVelocity(double metersPerSecond)
{
    double wheelRpm = metersPerSecond / (Math.PI * WHEEL_DIAMETER_METERS) * 60.0;
    leftLoop.setSetpoint(wheelRpm * GEAR_RATIO, ControlType.kVelocity);
}"""

ARCADE = """double maxSpeed = 3.0;   // example, meters per second
double maxTurn = 4.0;    // example, radians per second

ChassisVelocities velocities =
    new ChassisVelocities(forward * maxSpeed, 0.0, rotation * maxTurn);
DifferentialDriveWheelVelocities wheels =
    kinematics.toWheelVelocities(velocities).desaturate(maxSpeed);"""

BEATS = [
    {"screen": _title("Chassis Velocities and a Differential Intro", "One language for the whole robot, and the simplest drivetrain"),
     "speak": "A drivetrain has one job: take a wish like, move the robot this way, and turn it into what every wheel must do. Those are different things. The driver thinks about the whole robot: forward at two meters per second while turning left. The motors only know about wheels. The geometry in between is called kinematics: how a shape moves, with only distances, angles and speeds in it, and no forces."},
    {"screen": _bul("The Road Ahead", ["ChassisVelocities: one language for the robot", "The names that changed in WPILib 2027", "Holonomic and non-holonomic", "Differential kinematics, both directions", "Desaturate, and a wheel velocity to a motor", "Arcade drive from the sticks"]),
     "speak": "Here is the plan. One small class that describes the motion of the whole robot. The names that changed in W P I Lib twenty twenty-seven. Which drivetrains can move sideways. Differential kinematics in both directions. What to do when a wheel cannot go that fast, and how a wheel velocity reaches a motor. And last, arcade drive from the joysticks."},
    {"screen": _bul("Where This Fits", ["First of three drivetrain chapters", "This chapter: kinematics and the driver's controls", "Next: Drivetrain II, the swerve subsystem, with motors and sensors", "Then: odometry and pose estimation", "Main path is swerve (Lesson 56.2); this lesson uses two wheels", "All numbers are made-up examples"]),
     "speak": "This is the first of three drivetrain chapters. This one covers the kinematics and the driver's controls. Drivetrain two puts the motors and sensors around them, and the odometry chapter adds keeping track of where the robot is. The main path is swerve, in lesson fifty-six point two. This lesson starts with a differential drive, because it shows every idea with only two wheels. Every number here is an example, not a value from a real robot."},
    {"screen": _bul("ChassisVelocities", ["vx: forward, meters per second", "vy: left, meters per second", "omega: counter-clockwise spin, radians per second", "Robot's own axes: X forward, Y left (Lesson 33.1)", "Robot-relative: forward is where the front points right now"]),
     "speak": "WPILib describes how a chassis moves with one small class, called chassis velocities. It holds three numbers. V x is the velocity along the robot's X axis, forward, in meters per second. V y is along the Y axis, to the left, in meters per second. And omega is the spin around the middle of the robot, in radians per second, counter-clockwise positive. These are the robot's own axes from lesson thirty-three point one. Robot-relative means forward is whichever way the front points right now."},
    {"screen": _code("Making One", CHASSIS),
     "speak": "In code there is a constructor that takes all three numbers. Two, zero, one means two meters per second forward, no sideways motion, and a spin of one radian per second to the left, about fifty-seven degrees per second. Remember: omega is in radians per second, not degrees. Math dot to radians, and the conversions from lesson thirty-four point two, are how you get there from degrees."},
    {"screen": _bul("Names That Changed in WPILib 2027", ["ChassisSpeeds is now ChassisVelocities", "vxMetersPerSecond and friends are now vx, vy, omega", "DifferentialDriveWheelSpeeds is now DifferentialDriveWheelVelocities (left, right)", "toWheelSpeeds / toChassisSpeeds are now toWheelVelocities / toChassisVelocities", "SwerveModuleState becomes SwerveModuleVelocity (Lesson 56.2)"]),
     "speak": "Older code, tutorials and forum posts, from twenty twenty-six and earlier, use different names for the same ideas. Chassis speeds is now chassis velocities. The long field names are now just v x, v y and omega. Differential drive wheel speeds is now differential drive wheel velocities, with fields left and right. To wheel speeds and to chassis speeds became to wheel velocities and to chassis velocities. Swerve module state becomes swerve module velocity, in the next lesson."},
    {"screen": _bul("Why Velocity, and What To Do", ["Speed became velocity: these numbers have a direction, a sign", "A snippet that imports ChassisSpeeds does not compile in 2027", "That error is the sign to look for the new name", "Field-relative: also renamed (Lesson 56.3)"]),
     "speak": "The word speed became velocity because these numbers have a direction, a sign, and not just a size. A snippet that imports chassis speeds does not compile in W P I Lib twenty twenty-seven. When you see that error, it is your sign to look for the new name. The field-relative conversion was renamed too, and lesson fifty-six point three shows it."},
    {"screen": _bul("Holonomic and Non-Holonomic", ["Swerve can slide sideways: uses vx, vy and omega", "Holonomic: moves in any direction, whichever way it faces", "Differential: all wheels point forward, so forward, backward and spin only", "Non-holonomic: vy is always 0"]),
     "speak": "Look at the V y field again. A swerve drive can slide sideways, so it can use all three numbers at once. It is called holonomic: it can move in any direction regardless of which way it faces. A differential drive has wheels on the left and right that all point forward. It can go forward and backward and spin, but it cannot slide sideways. It is non-holonomic, and its V y is always zero."},
    {"screen": _bul("The Silent Ignore", ["WPILib's docs: a non-holonomic drivetrain should never have a sideways component", "The code does not complain if you give it one", "On the checker: (3.0, 1.0, 2.0) and (3.0, 0.0, 2.0) gave the same wheels, 2.4 and 3.6 m/s", "The sideways 1.0 was thrown away without a message"]),
     "speak": "WPILib's own documentation says a strictly non-holonomic drivetrain should never have a sideways component. But the code does not complain if you give it one. On the course's code checker, three, one, two and three, zero, two gave exactly the same wheel velocities, two point four and three point six meters per second. The sideways one was silently thrown away, so no error will ever warn you."},
    {"screen": _bul("Differential Kinematics", ["Turns by running the two sides at different speeds", "Right faster than left: curves to the left", "Only one measurement needed: the track width", "Track width: distance between left wheels and right wheels", "DifferentialDriveKinematics(trackWidth), in meters"]),
     "speak": "A differential drive turns by running its two sides at different speeds. The right side faster than the left makes the robot curve to the left. The only measurement the geometry needs is the track width, the distance between the left wheels and the right wheels. The class is differential drive kinematics, and its constructor takes the track width in meters. Point six meters here is a made-up example, not your team's robot."},
    {"screen": _code("Inverse Kinematics: Robot to Wheels", DIFF),
     "speak": "The method to wheel velocities is inverse kinematics: from the robot's motion to the wheels. It is two lines of arithmetic, shown in the comments. Each side runs at the forward velocity, then the spin adds to one side and takes away from the other, by half the track width times the spin rate. With two meters per second, one radian per second, and a half track width of point three, left is one point seven and right is two point three."},
    {"screen": _bul("Three Motions", ["1.0 m/s, 0 rad/s: left 1.0, right 1.0, straight ahead", "2.0 m/s, 1.0 rad/s: left 1.7, right 2.3, curves left", "0 m/s, 3.333 rad/s: left -1.0, right 1.0, spins in place", "A spin in place needs the wheels to run in opposite directions"]),
     "speak": "Three examples. One meter per second and no spin gives one and one: straight ahead. Two meters per second with one radian per second gives one point seven and two point three: the robot curves left. And no forward velocity with about three point three radians per second gives minus one on the left and plus one on the right: the robot spins in place. A spin in place needs the two sides to run in opposite directions."},
    {"screen": _code("Forward Kinematics: Wheels to Robot", BACK),
     "speak": "The opposite direction is forward kinematics, from wheels to the robot, called to chassis velocities. Its source is also short: V x is the average of the two sides, and omega is the difference divided by the track width. Left at two and right at three gives an average of two point five forward, and one divided by point six, which is one point six seven radians per second of left turn."},
    {"screen": _bul("Why Both Directions", ["Robot to wheels: what to command", "Wheels to robot: how the robot actually moved, from encoders", "Lesson 56.2 shows the same pair for swerve", "Odometry builds on the wheels-to-robot direction"]),
     "speak": "You need both directions. Robot to wheels tells you what to command. Wheels to robot is how encoders tell the code how the robot actually moved. Lesson fifty-six point two shows the same pair of directions for swerve, and the odometry chapter builds on the wheels-to-robot direction."},
    {"screen": _bul("When a Wheel Cannot Go That Fast", ["Every motor has a top speed", "Ask for 3.0 m/s forward and 2.0 rad/s of spin, with wheels limited to 3.0", "Inverse kinematics gives left 2.4, right 3.6: over the limit", "It does not know about limits"]),
     "speak": "Every motor has a top speed. Suppose the driver asks for three meters per second forward and a hard spin of two radians per second, and the wheels can do at most three meters per second. The inverse kinematics does not know about limits. It gives left two point four and right three point six, and the right side is over the limit."},
    {"screen": _code("desaturate", DESAT),
     "speak": "If you simply cut the right side to three and left the left at two point four, the robot would turn less than requested, and the path would bend. The method desaturate instead scales both sides by the same factor, here three divided by three point six, so the ratio between them is kept: left two, right three. The robot does what the driver asked, just slower. If both sides are already within the limit, nothing changes."},
    {"screen": _bul("A Detail That Catches Everyone", ["desaturate returns a NEW object", "wanted stays exactly as it was", "wanted.desaturate(3.0); on its own line throws the fix away", "Use the returned value: limited = wanted.desaturate(3.0)"]),
     "speak": "One detail catches many people. Desaturate returns a new object and leaves the original as it was. Writing wanted dot desaturate on its own line, and then using wanted, throws the fix away. Always capture the returned value."},
    {"screen": _bul("A Wheel Velocity to a Motor", ["left and right are meters per second at the WHEEL", "The SPARK MAX velocity setpoint is the motor's RPM", "Divide by the wheel circumference, multiply by 60: wheel RPM", "Multiply by the gear ratio: motor RPM", "Text only: needs REVLib"]),
     "speak": "Left and right are in meters per second at the wheel. A motor controller wants something else, so one conversion stands between them. With the spark max, the velocity setpoint is in R P M of the motor. So the code turns meters per second into wheel turns per minute, by dividing by the wheel's circumference and multiplying by sixty, and then into motor R P M, by multiplying by the gear ratio."},
    {"screen": _code("The Conversion (text only)", SPARK),
     "speak": "Here is the left side. The wheel diameter and gear ratio are made-up examples. This code is text only, because it needs the REV library, and it was not run. Do that conversion in one place only, as lesson thirty-four point four said. The loop gains are in lessons forty-two point three and fifty-three point five. If the team ever changes controllers, check that vendor's documentation; the kinematics does not change."},
    {"screen": _code("Arcade Drive", ARCADE),
     "speak": "A differential robot is often driven with arcade drive: one stick forward and backward, another left and right. In kinematics terms that is nothing special, just a chassis velocities built from two stick values, then converted and desaturated. Forward and rotation are stick values from minus one to one. The same shape will drive a swerve robot in lesson fifty-six point four, with a different kinematics class on the end. That is why the one language idea is worth learning first."},
    {"screen": _bul("Where the Numbers Come From", ["Max speed and track width are facts about YOUR robot", "They live in the constants (Lesson 45.3)", "Max speed: measured or calculated from motors and gearing (Lesson 53.4)", "Track width: a tape measure"]),
     "speak": "Where the max speed and the track width come from is a fact about your robot, so they live in the constants, from lesson forty-five point three. They are not guessed. The max speed comes from measuring, or calculating, what the motors and gearing can do, as in lesson fifty-three point four's feedforward. The track width comes from a tape measure."},
    {"screen": _bul("Common Pitfalls (1)", ["Giving omega in degrees per second", "Expecting vy to work on a differential drive", "Throwing away the result of desaturate", "Cutting each wheel to the limit by itself"]),
     "speak": "Pitfalls. Giving omega in degrees per second: a spin of ninety passes as ninety radians per second, more than fourteen turns every second. Expecting V y to work on a differential drive; it is silently ignored. Throwing away the result of desaturate. And cutting each wheel to the limit by itself, which changes the ratio between them, so the robot turns differently from what was asked."},
    {"screen": _bul("Common Pitfalls (2)", ["Using the wrong sign for turning", "Using 2026 names like ChassisSpeeds", "Sending meters per second straight to a SPARK", "Guessing the track width"]),
     "speak": "More pitfalls. The wrong sign for turning: counter-clockwise is positive, so a positive omega makes the right side faster. Using twenty twenty-six names, which do not exist in W P I Lib twenty twenty-seven. Sending meters per second straight to a spark, which makes the wheel run wrong by the whole gear and wheel factor. And guessing the track width, which makes every turn too big or too small by the same fraction."},
    {"screen": _bul("Key Takeaways", ["Kinematics: robot motion to wheel motion, geometry only", "ChassisVelocities(vx, vy, omega): forward, left, counter-clockwise", "Differential drive is non-holonomic: vy is 0 and is silently ignored", "left = vx minus half track times omega; right = vx plus half track times omega", "desaturate keeps the ratio and returns a new object", "Convert wheel velocity once before a motor controller"]),
     "speak": "Takeaways. Kinematics converts between the motion of the whole robot and each wheel, using only geometry. Chassis velocities holds forward, left and counter-clockwise spin. A differential drive cannot move sideways, so V y is zero and anything else is silently ignored. Left is V x minus half the track width times omega, and right is V x plus it. Desaturate scales both sides by the same factor and returns a new object. And a wheel velocity must be converted once before it reaches a motor controller. The twenty twenty-seven names say velocities, not speeds."},
    {"screen": _bul("Try It Yourself", ["Your robot project, in simulation, scratch changes only", "Print wheels for (2.0, 0.0, 1.0): expect 1.7 and 2.3", "Try (0.0, 0.0, 3.333): a spin in place", "Convert back with toChassisVelocities", "Try (3.0, 0.0, 2.0) with and without desaturate(3.0)", "Add a vy of 1.0 and see nothing change; delete your lines"]),
     "speak": "The lesson page has steps to try, in simulation. They were not run when the lesson was written, so tell a mentor if a name differs. Print the wheel velocities for two, zero, one and expect one point seven and two point three. Try a spin in place. Convert back with to chassis velocities. Try three, zero, two with and without desaturate. Then add a sideways one and see that nothing changes. Delete your lines when you are done, and do not commit them."},
]
