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


MODULE = """import org.wpilib.math.geometry.Rotation2d;
import org.wpilib.math.kinematics.SwerveModuleVelocity;

SwerveModuleVelocity module =
    new SwerveModuleVelocity(2.0, Rotation2d.fromDegrees(90.0));

// fields: velocity (m/s), angle (Rotation2d)"""

KIN = """SwerveDriveKinematics kinematics = new SwerveDriveKinematics(
    new Translation2d(0.3, 0.3),     // front left
    new Translation2d(0.3, -0.3),    // front right
    new Translation2d(-0.3, 0.3),    // back left
    new Translation2d(-0.3, -0.3));  // back right"""

INV = """SwerveModuleVelocity[] modules =
    kinematics.toSwerveModuleVelocities(new ChassisVelocities(1.0, 0.0, 0.0));

// order: front left, front right, back left, back right"""

RULE = """// one module at (x, y), chassis (vx, vy, omega)
double moduleX = vx - omega * y;
double moduleY = vy + omega * x;

double speed = Math.hypot(moduleX, moduleY);
Rotation2d angle = new Rotation2d(moduleX, moduleY);"""

DESAT = """SwerveModuleVelocity[] wanted =
    kinematics.toSwerveModuleVelocities(new ChassisVelocities(2.0, 0.0, 3.0));
SwerveModuleVelocity[] limited =
    SwerveDriveKinematics.desaturateWheelVelocities(wanted, 1.5);

// wanted 1.42, 3.04, 1.42, 3.04  ->  limited 0.70, 1.50, 0.70, 1.50"""

OPT = """Rotation2d currentAngle = Rotation2d.fromDegrees(-89.0);
SwerveModuleVelocity optimized =
    new SwerveModuleVelocity(2.0, Rotation2d.fromDegrees(90.0)).optimize(currentAngle);

// -2.00 m/s @ -90 degrees: turns 1 degree, not 179"""

COS = """SwerveModuleVelocity ready = optimized.cosineScale(currentAngle);

// 170 deg target, -170 current: 2.00 -> 1.88 (20 deg error)
// 100 deg target,    0 current: -2.00 -> -0.35 (80 deg error)"""

CHAIN = """SwerveModuleVelocity[] wanted = kinematics.toSwerveModuleVelocities(chassisVelocities);
SwerveModuleVelocity[] limited =
    SwerveDriveKinematics.desaturateWheelVelocities(wanted, MAX_MODULE_SPEED);

for (int i = 0; i < 4; i++)
{
    Rotation2d current = moduleAngles[i];                    // read from the module
    commands[i] = limited[i].optimize(current).cosineScale(current);
}"""

BEATS = [
    {"screen": _title("Swerve Kinematics", "Module velocities, desaturate, optimize and cosine scale"),
     "speak": "Lesson fifty-six point one turned the motion of the whole robot into two wheel velocities. A swerve drive has more to say. Each module is a wheel that can also steer: it has a speed and an angle. With four modules that is eight numbers, and every one has to be chosen so the robot as a whole moves the way the driver asked. This lesson shows how W P I Lib twenty twenty-seven does that arithmetic, keeps the answers within what the motors can do, and stops modules turning further than they need to."},
    {"screen": _bul("The Road Ahead", ["The module velocity: speed and angle", "Where the modules are", "Chassis velocities to module velocities, and back", "Where the numbers come from", "Desaturate, optimize and cosine scale", "The whole chain"]),
     "speak": "Here is the plan. One module's command, which is a speed and an angle. Where the modules sit on the robot. The inverse kinematics call, and the simple rule behind it. Then three fixes that every swerve robot needs: desaturate, optimize, and cosine scale. We finish by putting the chain together. The motors and control loops that act on these numbers come in drivetrain two."},
    {"screen": _code("The Module Velocity", MODULE),
     "speak": "One module's command is a swerve module velocity. It has two public fields. Velocity is how fast the wheel's contact point moves, in meters per second. Angle is a rotation two D for the direction the wheel points. An angle of zero means the wheel points straight forward, and the angle grows counter-clockwise like every angle since lesson thirty-three point one, so ninety degrees points to the robot's left. The twenty twenty-six name was swerve module state."},
    {"screen": _bul("Negative Velocity Is Legal", ["Negative velocity: the wheel rolls BACKWARD relative to the way it points", "Angle 0 is forward; 90 degrees is left", "This matters in a moment, for optimize", "2026 SwerveModuleState is SwerveModuleVelocity in 2027, speedMetersPerSecond is velocity"]),
     "speak": "A negative velocity means the wheel rolls backward relative to the way it points. That fact matters in a moment, when we reach optimize. In W P I Lib twenty twenty-seven, the class is swerve module velocity and the field is called velocity, not speed meters per second."},
    {"screen": _bul("Where the Modules Are", ["Locations measured from the middle of the robot", "Robot's own frame: +x toward the front, +y toward the left", "Translation2d objects (Lesson 33.2)", "The kinematics knows nothing about the field", "Field frame comes in Lesson 56.3"]),
     "speak": "To work out each module's job, the kinematics must know where each module is, measured from the middle of the robot, in the robot's own frame. Plus x is toward the front, plus y is toward the left. The locations are translation two D objects. The robot's frame is all the kinematics uses. It knows nothing about the field, which only comes into the picture in lesson fifty-six point three."},
    {"screen": _bul("The Example Robot", ["Square, 0.6 m by 0.6 m between module centers (made up)", "Front left: (0.3, 0.3)", "Front right: (0.3, -0.3)", "Back left: (-0.3, 0.3)", "Back right: (-0.3, -0.3)"]),
     "speak": "For the example robot, a square point six meters by point six between module centers, which are made-up numbers, the modules sit point three meters from the center along each axis. Front left is point three, point three. Front right is point three, minus point three. Back left is minus point three, point three. And back right is minus point three, minus point three."},
    {"screen": _bul("Module Order: Decide Once", ["You give the locations in a fixed order", "Every array it returns follows the same order", "This chapter: front left, front right, back left, back right", "Use the same order in kinematics, module code and logging (Chapter 47)", "Real sizes, positions and order live in the constants (Lesson 45.3)"]),
     "speak": "You give the kinematics the locations in a fixed order, and every array it returns follows that same order. This chapter uses front left, front right, back left, back right. Decide the order once, and use it in the kinematics, in the code that owns the four modules, and in the logging. Index one means a different corner in a different order, and nothing says so. The real module positions are facts about the robot, so they go in the constants."},
    {"screen": _code("Swerve Drive Kinematics", KIN),
     "speak": "Here is the kinematics object. It takes four locations, one per module, in the order we just chose. The comments name each corner. Notice the signs: front is positive x, left is positive y, so front right has a negative y."},
    {"screen": _code("Inverse Kinematics", INV),
     "speak": "Inverse kinematics is one call, to swerve module velocities. The answer is an array, one swerve module velocity per module, in the same order as the locations. This call is text only in this course, because it uses a matrix library that the course's code checker does not have."},
    {"screen": _bul("Four Motions, Four Answers", ["Forward (1, 0, 0): every module 1.00 at 0 degrees", "Sideways left (0, 1, 0): every module 1.00 at 90 degrees", "Spin left (0, 0, 1): every module 0.42 at 135, 45, -135, -45 degrees", "Everything at once (1, 3, 1.5): each module has its own speed and angle"]),
     "speak": "Here are answers for a few motions of the example robot. Moving forward without turning is easy to see: every wheel does the same thing, one meter per second at zero degrees. Sideways to the left: every wheel at ninety degrees. Spinning in place is the interesting one: the four wheels point around a circle, each at right angles to the line from the center to that module, one thirty-five, forty-five, minus one thirty-five and minus forty-five degrees, all at point four two. With everything at once, each module gets its own speed and its own angle."},
    {"screen": _bul("Where the Numbers Come From", ["A module moves for two reasons: the robot translates, and the robot spins", "A spinning point moves sideways to the line from the center", "Speed there: omega times the distance from the center", "WPILib uses a matrix so it works for any number of modules"]),
     "speak": "The rule is short, and you can write it yourself. A module has two reasons to move. The whole robot translates, with V x and V y. And the whole robot spins, with omega. A point on a spinning robot moves sideways to the line from the center, with a velocity of omega times its distance from the center. WPILib's own class does this with a matrix, so that it works for any number of modules, but for each module it comes to the following."},
    {"screen": _code("The Rule for One Module", RULE),
     "speak": "The module's velocity vector has two parts. Module x is V x minus omega times y. Module y is V y plus omega times x. The module's speed is the length of that vector, and its angle is the direction of that vector. For the front left module at point three, point three and the chassis one, three, one point five, module x is point five five and module y is three point four five. That is a speed of three point four nine at eighty point nine degrees."},
    {"screen": _bul("Why the Coding Exercise Is One Module", ["SwerveDriveKinematics uses a matrix library", "The course's code checker does not have it", "The exercise writes the rule for ONE module", "The same arithmetic matched all four modules in all four rows"]),
     "speak": "This is why swerve drive kinematics is text only in this course. It uses a matrix library that the course's code checker does not have. So the coding exercise writes the rule for one module, and uses swerve module velocity for the rest. The same arithmetic matched the real class for all four modules in all four of the example motions."},
    {"screen": _bul("Stopped Wheels Keep Their Angles", ["Chassis velocity exactly (0, 0, 0): speed 0 and no angle at all", "The kinematics remembers each module's last angle", "After driving backward, a stop returned 0.00 at 180 degrees", "Deliberate: no wheel-grinding snap back to 0 at every stop"]),
     "speak": "With a chassis velocity of exactly zero, the rule gives a speed of zero and no angle at all. So swerve drive kinematics remembers the last angle of each module, and returns it with a speed of zero. After the robot had driven backward, a stop returned zero speed at one hundred eighty degrees. That is deliberate. If every module snapped back to zero degrees at each stop, the robot would grind its wheels around every time the driver let go."},
    {"screen": _bul("Module Velocities Back to the Robot", ["toChassisVelocities(modules...) goes the other way", "The four answers for (1, 3, 1.5) gave back (1, 3, 1.5)", "Measured speeds and angles become the robot's real motion", "Odometry builds on it"]),
     "speak": "To chassis velocities goes the other way. Feeding it the four answers for one, three, one point five gave back one, three, one point five. It is how measured wheel speeds and angles become the robot's real motion, and the odometry chapter builds on it."},
    {"screen": _bul("When the Motors Cannot Keep Up", ["Inverse kinematics knows nothing about motor limits", "Forward 2 m/s with a spin of 3 rad/s: two modules want 3.04 m/s", "Module limit: 1.5 m/s", "desaturateWheelVelocities scales ALL modules by the same factor", "The fastest equals the limit; the ratios are kept"]),
     "speak": "The inverse kinematics knows nothing about motor limits. Ask for forward two meters per second while spinning at three radians per second, and two modules want three point zero four. If the fastest a module can go is one point five, desaturate wheel velocities scales all of them by the same factor, so that the fastest equals the limit and the ratios between modules are kept."},
    {"screen": _code("desaturateWheelVelocities", DESAT),
     "speak": "The wanted speeds were one point four two and three point zero four, front and back. The limited speeds are point seven and one point five. The angles do not change; only the speeds are scaled, by one point five divided by three point zero four. Cutting each module to one point five separately would change the shape of the motion, and the robot would go somewhere different from where the driver pointed it."},
    {"screen": _bul("Two Details", ["The method is static: call it on the class", "It returns a NEW array; ignoring it throws the fix away", "Scaling also tilts the net direction a little when spinning and translating", "A longer overload takes the chassis velocities and separate limits", "You will not need it to get a robot driving"]),
     "speak": "Two details. The method is static, so you call it on the class, and it returns a new array. Ignoring the return value throws the fix away. Also, WPILib's documentation warns that scaling modules down tilts the robot's net direction a little when it is spinning and translating at once. A longer overload exists for teams that want to handle that. You will not need it to get a robot driving."},
    {"screen": _bul("Optimize: Never Turn More Than 90 Degrees", ["A wheel can drive in either direction", "At 0 degrees, command 2 m/s at 170 degrees", "Swing 170 degrees, or turn 10 degrees and roll BACKWARD", "The robot moves the same way", "optimize picks the shorter turn"]),
     "speak": "A wheel can drive in either direction. Suppose a module points at zero degrees and the command is two meters per second at one hundred seventy degrees. It could swing one hundred seventy degrees, or it could turn only ten degrees, to minus ten, and roll backward at two meters per second. The robot moves the same way. Optimize picks the shorter turn."},
    {"screen": _code("optimize", OPT),
     "speak": "If the target angle is more than ninety degrees away from the current angle, optimize reverses the speed and adds one hundred eighty degrees to the angle. Otherwise it changes nothing. Here the module is at minus eighty-nine and the target is ninety. The result is minus two meters per second at minus ninety degrees, so the module turns one degree, not one hundred seventy-nine."},
    {"screen": _bul("Optimize Results", ["90 target, -89 current: -2.00 @ -90 (turns 1 degree)", "170 target, -170 current: 2.00 @ 170 (only 20 apart across the wrap)", "100 target, 0 current: -2.00 @ -80", "-90 target, 80 current: -2.00 @ 90", "Never more than 90 degrees"]),
     "speak": "Here are four results for a command of two meters per second. Row one is the one we just saw. Row two shows that rotation two D knows one seventy and minus one seventy are neighbors, only twenty degrees apart, so nothing changes. Rows three and four both reverse the speed and add a half turn. With optimizing, a module never turns more than ninety degrees."},
    {"screen": _bul("Optimize Is an Instance Method", ["Instance method that returns a NEW SwerveModuleVelocity", "Old code: static SwerveModuleState.optimize(state, angle) does not exist in 2027", "Use the returned value, as with desaturate", "Steering controller: enableContinuousInput (Lesson 53.2)"]),
     "speak": "Optimize is an instance method that returns a new swerve module velocity. Older code calls a static optimize on swerve module state, and that does not exist in twenty twenty-seven. As with desaturate, use the returned value. And the feedback controller on the module's steering angle has to treat the angle as continuous, using enable continuous input from lesson fifty-three point two, for the ninety degree guarantee to hold. That controller belongs to drivetrain two."},
    {"screen": _bul("Cosine Scale", ["A module is rarely pointing exactly where it is told", "While it turns, a full-speed wheel pushes the robot SIDEWAYS", "cosineScale multiplies speed by the cosine of the angle error", "No error: full speed. 90 degrees of error: no speed", "Reduces skew when the robot changes direction"]),
     "speak": "A module is rarely pointing exactly where it is told. While it is still turning, a full-speed wheel pushes the robot sideways relative to the direction we asked for. Cosine scale multiplies the speed by the cosine of the angle error. No error means full speed. Ninety degrees of error means no speed. In between is a smooth curve. WPILib's documentation says this reduces the skew a swerve robot has when it changes direction."},
    {"screen": _code("cosineScale", COS),
     "speak": "The usual order is optimize first, then cosine scale with the same current angle. Some results: with a twenty degree error, two meters per second becomes one point eight eight. With a ten degree error, minus two becomes minus one point nine seven. With an eighty degree error, minus two becomes only minus point three five, because the wheel is nowhere near pointing the right way yet."},
    {"screen": _code("The Whole Chain", CHAIN),
     "speak": "Put together, one loop of swerve kinematics looks like this. Inverse kinematics gives the wanted velocities. Desaturate keeps them within the motor limit. Then for each module, read its current angle, optimize, and cosine scale with the same angle. Every step returns something new. Nothing is changed in place, so each result has to be passed to the next step."},
    {"screen": _bul("What Happens Next to Each Module", ["Each result is two commands for two motors", "velocity: to the DRIVE motor, converted to motor RPM as in Lesson 56.1", "angle: to the STEERING motor's position loop", "SPARK MAX: both are setSetpoint calls on the closed loop (text only)", "Belongs to Drivetrain II, not this lesson"]),
     "speak": "Each swerve module velocity that comes out of the chain is two commands for one module's two motors. The velocity goes to the drive motor, converted to motor R P M exactly as lesson fifty-six point one showed for a differential side. The angle goes to the steering motor's position loop. With the spark max, both are set setpoint calls on the closed loop. That code needs the REV library, so it is text only, and belongs to drivetrain two."},
    {"screen": _bul("Common Pitfalls (1)", ["Mixing up the module order", "Locations in the wrong frame or with wrong signs", "Throwing away the return of desaturateWheelVelocities or optimize", "Cutting each module to the limit separately"]),
     "speak": "Pitfalls. Mixing up the module order: arrays come back in the order the locations were given, and a different order in the kinematics, the module array and the logs swaps corners with no error. Putting locations in the wrong frame or with the wrong signs; a front right module at point three, point three makes the robot spin the wrong way. Throwing away what desaturate or optimize returns. And cutting each module to the limit separately."},
    {"screen": _bul("Common Pitfalls (2)", ["Clamping speed to 0 or more: a negative velocity is legal", "Skipping optimize: modules turn up to 180 degrees", "Using the 2026 static optimize or SwerveModuleState", "Expecting a stopped robot to give new angles"]),
     "speak": "More pitfalls. Forgetting that a negative velocity is legal. After optimize, a module often rolls backward on purpose, and code that clamps the speed to zero or more breaks it. Skipping optimize, so modules turn up to one hundred eighty degrees and the robot hesitates on every direction change. Using the twenty twenty-six names. And expecting a stopped robot to give new angles; it returns each module's last angle, which is a feature."},
    {"screen": _bul("Key Takeaways", ["SwerveModuleVelocity(velocity, angle): negative means backward, 0 means forward", "Module locations from the center, +x forward, +y left; arrays follow that order", "moduleX = vx - omega*y; moduleY = vy + omega*x", "A stopped chassis keeps each module's last angle", "desaturateWheelVelocities: same factor for all, new array", "optimize and cosineScale: both return new objects"]),
     "speak": "Takeaways. A swerve module velocity is one module's command: meters per second, negative meaning backward, and an angle where zero means pointing forward. The kinematics takes module locations from the robot's center, and returns arrays in that same order. For one module, module x is V x minus omega times y, and module y is V y plus omega times x. A stopped chassis keeps each module's last angle. Desaturate scales all modules by one factor. Optimize and cosine scale both return new objects."},
    {"screen": _bul("Try It Yourself", ["Your robot project, in simulation, scratch changes only", "Print the four modules for (1.0, 0.0, 0.0): about 1.00 at 0 degrees", "Then (0.0, 0.0, 1.0): about 0.42 at 135, 45, -135, -45", "Then (2.0, 0.0, 3.0), and desaturate to 1.5", "Optimize a 90 degree command from -89: about -2.00 at -90", "A stop right after the spin keeps the angles; delete your lines"]),
     "speak": "The lesson page has steps to try, in simulation. Print the four modules for one, zero, zero and expect about one meter per second at zero degrees. Then try the spin. Then two, zero, three, and desaturate to one point five; the largest speed should be one point five. Optimize a ninety degree command from minus eighty-nine. And print a stop right after the spin, to see the angles kept. Delete your lines afterward and do not commit them."},
]
