import html as _h

EYEBROW = "Ch. 61 &middot; Aiming &amp; Drive-to-Pose"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


THREE = """double vx = xController.calculate(pose.getX(), goal.getX());
double vy = yController.calculate(pose.getY(), goal.getY());
double omega = headingController.calculate(
    pose.getRotation().getRadians(), goal.getRotation().getRadians());"""

CONVERT = """ChassisVelocities robotRelative =
    new ChassisVelocities(vx, vy, omega).toRobotRelative(pose.getRotation());"""

CLAMP = """double speed = Math.hypot(vx, vy);
if (speed > MAX_SPEED)
{
    vx *= MAX_SPEED / speed;
    vy *= MAX_SPEED / speed;
}"""

FIELDS = """public class DriveToPose
{
    private static final double MAX_SPEED_METERS_PER_SECOND = 2.0;        // example caps, below teleop
    private static final double MAX_ACCEL_METERS_PER_SECOND_SQUARED = 2.0;
    private static final double MAX_OMEGA_RADIANS_PER_SECOND = 4.0;
    private static final double POSITION_TOLERANCE_METERS = 0.05;
    private static final double HEADING_TOLERANCE_RADIANS = Math.toRadians(2.0);

    private final ProfiledPIDController distance = new ProfiledPIDController(2.0, 0.0, 0.0,
        new TrapezoidProfile.Constraints(MAX_SPEED_METERS_PER_SECOND, MAX_ACCEL_METERS_PER_SECOND_SQUARED));
    private final PIDController heading = new PIDController(4.0, 0.0, 0.0);

    public DriveToPose()
    {
        heading.enableContinuousInput(-Math.PI, Math.PI);
    }"""

RESET = """    // Once, when the move starts
    public void reset(Pose2d robot, Pose2d goal, ChassisVelocities fieldVelocity)
    {
        Translation2d toGoal = goal.getTranslation().minus(robot.getTranslation());
        double meters = toGoal.getNorm();
        double closingSpeed = meters > 1e-6
            ? (fieldVelocity.vx * toGoal.getX() + fieldVelocity.vy * toGoal.getY()) / meters
            : 0.0;
        distance.reset(meters, -closingSpeed);   // the distance shrinks, so its rate is negative
        heading.reset();
    }"""

CALC_A = """    // Once per loop: the robot-relative velocities to send to the drive
    public ChassisVelocities calculate(Pose2d robot, Pose2d goal)
    {
        Translation2d toGoal = goal.getTranslation().minus(robot.getTranslation());
        double meters = toGoal.getNorm();

        double correction = distance.calculate(meters, 0.0);       // we want zero distance left
        double speed = -(distance.getSetpoint().velocity + correction);
        speed = Math.clamp(speed, -MAX_SPEED_METERS_PER_SECOND, MAX_SPEED_METERS_PER_SECOND);"""

CALC_B = """        double vx = meters > 1e-6 ? speed * toGoal.getX() / meters : 0.0;
        double vy = meters > 1e-6 ? speed * toGoal.getY() / meters : 0.0;

        double omega = Math.clamp(
            heading.calculate(robot.getRotation().getRadians(), goal.getRotation().getRadians()),
            -MAX_OMEGA_RADIANS_PER_SECOND, MAX_OMEGA_RADIANS_PER_SECOND);

        return new ChassisVelocities(vx, vy, omega).toRobotRelative(robot.getRotation());
    }"""

AT_GOAL = """    public boolean atGoal(Pose2d robot, Pose2d goal)
    {
        double meters = robot.getTranslation().getDistance(goal.getTranslation());
        double headingError = robot.getRotation().minus(goal.getRotation()).getRadians();
        return meters < POSITION_TOLERANCE_METERS && Math.abs(headingError) < HEADING_TOLERANCE_RADIANS;
    }
}"""

BEATS = [
    {"screen": _title("Driving to a Pose", "Controlling X, Y and heading together"),
     "speak": "Heading lock controls one number, the spin. Drive-to-pose controls all three: it moves the robot to a goal pose, a place and a heading, using the estimated pose of chapter fifty-eight as the measurement. A driver can use it to finish the last meter to a pickup spot exactly. This lesson builds the math. Lesson sixty-one point four turns it into a command that is safe to put on a button."},
    {"screen": _bul("The Road Ahead", ["Three errors, three controllers", "From field to robot", "Speed limits", "Profiles", "No holonomic drive controller in WPILib 2027", "The DriveToPose class", "Tolerances"]),
     "speak": "Here is the plan. Three errors and three controllers. From field to robot. Speed limits. Profiles. The missing holonomic drive controller in W P I Lib twenty twenty-seven. The Drive To Pose class. And tolerances."},
    {"screen": _bul("Three Errors, Three Controllers", ["Goal and measurement are poses in the field frame, so the errors are too", "goal X - robot X: becomes vx, field-relative, m/s", "goal Y - robot Y: becomes vy, field-relative, m/s", "goal heading - robot heading (continuous input): becomes omega, rad/s"]),
     "speak": "The goal and the measurement are poses in the field frame, so the errors are too. The goal X minus the robot X becomes v x, a field-relative velocity in meters per second. The goal Y minus the robot Y becomes v y, also field-relative. And the goal heading minus the robot heading, with continuous input, becomes omega, in radians per second."},
    {"screen": _code("The Shortest Version", THREE),
     "speak": "The shortest version is three P controllers. The X controller calculates v x from the robot's X and the goal's X. The Y controller does the same for v y. The heading controller calculates omega from the two headings in radians. That third one is lesson sixty-one point one's."},
    {"screen": _code("From Field to Robot", CONVERT),
     "speak": "These velocities are field-relative, and run velocity takes robot-relative ones, as in lesson fifty-seven point three. So convert with the robot's heading: make chassis velocities from v x, v y and omega, then call to robot relative with the pose's rotation."},
    {"screen": _bul("No Alliance Sign Flip Here", ["Lesson 56.3's flip turns a driver's stick into a field direction", "These velocities come from field positions: already field directions", "The alliance matters only for the GOAL, flipped before it gets here"]),
     "speak": "There is no alliance sign flip here. Lesson fifty-six point three's flip turns a driver's stick into a field direction. These velocities were computed from field positions, and are already field directions. The alliance matters only for the goal, which is flipped before it gets here."},
    {"screen": _code("Speed Limits: Clamp the Vector", CLAMP),
     "speak": "Speed limits. A three meter error with k P of two asks for six meters per second, which is not a polite request near people or walls. Clamp it, and clamp the vector, not each axis, for the reason lesson fifty-six point four gave about sticks. Take the speed as the hypotenuse of v x and v y. If it is above the maximum speed, scale both v x and v y by the maximum speed over the speed."},
    {"screen": _bul("Axis Clamp vs Vector Clamp", ["Made-up move (0, 0) to (3, 1), 2 m/s limit", "Each axis clamped: reached 2.47 m/s and wandered 0.33 m off the straight line", "Vector clamped: held 2.00 m/s and stayed on the line"]),
     "speak": "In a made-up simulation of a move from zero, zero to three, one, with a two meters per second limit, clamping each axis on its own let the robot reach two point four seven meters per second and wander zero point three three meters off the straight line. Clamping the vector held two point zero zero meters per second and stayed on the line."},
    {"screen": _bul("Profiles", ["A P controller starts with its biggest output: a step in speed the wheels may not follow (Lesson 54.1)", "A trapezoid profile limits acceleration as well", "ProfiledPIDController (Lesson 54.2): its output is only the correction", "For a velocity command, add getSetpoint().velocity as a feedforward"]),
     "speak": "Profiles. A P controller starts with its biggest output, a step in speed that the wheels may not follow. A trapezoid profile limits acceleration as well. A profiled P I D controller has a built-in profile, and its output is only the correction. For a velocity command you must add the profile's planned velocity, get setpoint dot velocity, as a feedforward."},
    {"screen": _bul("Which Design?", ["One profile for X and one for Y: each plans on its own, they finish at different times, the path BENDS", "On the same move: 0.50 m off the straight line", "Cleaner for a straight move: profile the DISTANCE to the goal", "Point the resulting speed along the line to the goal"]),
     "speak": "The tempting design is one profiled controller for X and one for Y. It works, but each profile plans on its own, so the two finish at different times and the path bends: on the same move, zero point five zero meters off the straight line. The cleaner design for a straight move is to profile the distance to the goal, and point the resulting speed along the line to the goal."},
    {"screen": _bul("Four Designs: Made-Up Move (0, 0) to (3, 1)", ["P on X and Y, axes clamped: peak 2.47 m/s, 0.33 m off, 126 loops", "P on X and Y, vector clamped: 2.00 m/s, 0.00 m off, 130 loops", "A profile on X and one on Y: 2.24 m/s, 0.50 m off, 118 loops", "One profile on the distance: 2.10 m/s, 0.00 m off, 122 loops", "Loops = until it holds within 5 cm"]),
     "speak": "Here are four designs on that made-up move, giving the peak speed, the farthest distance off the line, and the loops until it holds within five centimeters. P on X and Y with each axis clamped: two point four seven meters per second, zero point three three meters off, one hundred twenty-six loops. P with the vector clamped: two point zero zero, nothing off the line, one hundred thirty loops. A profile on X and one on Y: two point two four, zero point five zero meters off, one hundred eighteen loops. And one profile on the distance: two point one zero, nothing off the line, one hundred twenty-two loops."},
    {"screen": _bul("About Those Numbers", ["Profiled runs include the planned-velocity feedforward; limits 2 m/s and 2 m/s&sup2;", "Without the feedforward, the distance version took 180 loops: the correction did all the work", "The 2.10 m/s peak is the correction added on top of the plan", "So the class clamps the final speed"]),
     "speak": "The profiled runs include the planned-velocity feedforward, with limits of two meters per second and two meters per second squared. Without the feedforward, the distance version took one hundred eighty loops, because the correction had to do all the work. The two point one zero peak comes from the correction added on top of the plan, which is why the class we are about to read clamps the final speed."},
    {"screen": _bul("No Holonomic Drive Controller in 2027", ["Older tutorials use HolonomicDriveController (it existed in 2026)", "It bundled the X, Y and heading controllers", "WPILib 2027 does not have it, and no replacement class takes its place in the controller package", "Build drive-to-pose from the parts you already know", "The 2027 HolonomicTrajectory classes are path following: \"Autonomous II\""]),
     "speak": "Older tutorials use holonomic drive controller, a class that bundled the X, Y and heading controllers. It existed in twenty twenty-six. W P I Lib twenty twenty-seven does not have it, and no replacement class takes its place in the controller package. You build drive-to-pose from the parts you already know, as here. The holonomic trajectory classes in twenty twenty-seven belong to path following, in Autonomous two."},
    {"screen": _code("DriveToPose: Constants and Controllers", FIELDS),
     "speak": "Here is the whole thing as one plain Java class. It has no hardware in it, so it runs on the course's code checker and in a unit test. First the example caps, below teleop: two meters per second, two meters per second squared, and four radians per second. The tolerances are zero point zero five meters, and two degrees in radians. There is a profiled controller for the distance, with a k P of two and trapezoid constraints from the speed and acceleration caps, and a plain controller for the heading, with a k P of four. The constructor turns on continuous input for the heading."},
    {"screen": _code("DriveToPose: reset", RESET),
     "speak": "Reset is called once, when the move starts, with the robot pose, the goal and the field-relative velocity. It takes the vector to the goal and its length in meters. The closing speed is the robot's velocity along the line to the goal, or zero if the distance is tiny. Then it resets the distance profile with the distance now and minus the closing speed, because the distance shrinks, so its rate is negative. It resets the heading controller too."},
    {"screen": _code("DriveToPose: calculate (1)", CALC_A),
     "speak": "Calculate is called once per loop and returns the robot-relative velocities to send to the drive. It finds the vector and distance to the goal. The correction comes from the distance controller, with a goal of zero distance left. The speed is minus the sum of the profile's setpoint velocity and the correction, and then it is clamped to the speed cap."},
    {"screen": _code("DriveToPose: calculate (2)", CALC_B),
     "speak": "The speed is pointed along the line to the goal to give v x and v y, or zero if the distance is tiny. Omega is the heading controller's output, clamped to the omega cap. The result is converted to robot-relative with the robot's heading."},
    {"screen": _code("DriveToPose: atGoal", AT_GOAL),
     "speak": "At goal takes the distance from the robot to the goal, and the heading error from subtracting the two rotations. It is true when the distance is under the position tolerance and the size of the heading error is under the heading tolerance."},
    {"screen": _bul("Reading It", ["reset sets the profile to the truth (Lesson 54.2): distance left now, and how fast it is shrinking", "The velocity passed in must be field-relative: getChassisVelocities().toFieldRelative(heading)", "The profile's goal is zero distance: its speed is negative, hence the minus sign", "At the goal the distance has no direction: no translation is sent", "atGoal checks the real pose, not the plan: 5 cm and 2 degrees; Rotation2d.minus wraps"]),
     "speak": "Reading it. Reset sets the profile to the truth, so a robot that starts moving does not get a plan that thinks it is standing still. The velocity passed in must be field-relative: get chassis velocities, converted with to field relative and the heading. The profile's goal is zero distance, and its speed is negative while the distance shrinks, hence the minus sign. At the goal, the distance is tiny and has no direction, so the code sends no translation there. And at goal checks the real pose, not the profile's plan: within five centimeters and two degrees. Rotation two D minus wraps, so the heading check works across the plus or minus one hundred eighty line."},
    {"screen": _bul("The Made-Up Run", ["Each actual velocity moves a quarter of the way to the command per loop", "Start (4.0, -1.0) facing 90 degrees; goal: example pickup (6.5, -3.5) facing 180 degrees", "Peak speed 2.00 m/s, never off the straight line", "Inside tolerance for 10 loops in a row after 132 loops (2.6 seconds)"]),
     "speak": "The class was run on the course's code checker with a made-up drivetrain, where each actual velocity moves a quarter of the way to the command per loop. Starting at four, minus one, facing ninety degrees, and driving to the example pickup pose at six point five, minus three point five, facing one hundred eighty degrees, the peak speed was two point zero zero meters per second, the robot was never off the straight line, and it was inside the tolerance for ten loops in a row after one hundred thirty-two loops, two point six seconds."},
    {"screen": _bul("Tolerances", ["Choose tolerances your robot can really reach", "Odometry noise, wheel slip and vision corrections move the estimate by centimeters: 1 mm never succeeds", "Use distance as one number (a circle), not X and Y separately (a square, larger on the diagonal)", "Require a few loops in a row inside tolerance"]),
     "speak": "Tolerances. Choose tolerances your robot can really reach. Odometry noise, wheel slip and the vision corrections all move the estimate by centimeters, so a one millimeter tolerance never succeeds. Use the distance as one number, a circle, not X and Y separately, a square that is larger on the diagonal. And require a few loops in a row inside the tolerance before calling it done, so a robot that passes through the goal at speed does not count."},
    {"screen": _bul("Common Pitfalls (1)", ["Forgetting toRobotRelative: perfect at heading 0, wrong everywhere else", "Flipping the velocities for the alliance: only the goal is flipped", "Clamping X and Y separately", "Using ProfiledPIDController's output alone as a velocity"]),
     "speak": "Pitfalls. Forgetting to robot relative: at heading zero it looks perfect, and at any other heading the robot drives the wrong way. Flipping the velocities for the alliance: only the goal is flipped, and these velocities are already field directions. Clamping X and Y separately: the path bends, and the diagonal is faster than the limit. And using a profiled controller's output alone as a velocity. It is only the correction, so add the setpoint's velocity."},
    {"screen": _bul("Common Pitfalls (2)", ["Not resetting the profile", "Passing robot-relative velocity to reset", "No continuous input on the heading", "A tolerance too small for the sensors"]),
     "speak": "More pitfalls. Not resetting the profile: it plans from the wrong place and the wrong speed. Passing robot-relative velocity to reset: the closing speed comes out wrong whenever the heading is not zero. No continuous input on the heading: the robot spins the long way. And a tolerance too small for the sensors: the command never finishes."},
    {"screen": _bul("Key Takeaways", ["Estimated pose is the measurement; drive X, Y and heading toward a goal pose", "Compute field-relative velocities, then toRobotRelative with the current heading", "Limit speed as a vector; use a profile to limit acceleration", "ProfiledPIDController gives a correction: add the setpoint velocity; reset with current distance and speed", "Profiling the distance keeps the path straight", "No HolonomicDriveController in 2027; use realistic tolerances"]),
     "speak": "Takeaways. Drive-to-pose uses the estimated pose as the measurement and drives X, Y and heading toward a goal pose. Compute field-relative velocities, then convert to robot-relative with the current heading. Limit the speed as a vector, and use a profile to limit acceleration. A profiled controller gives a correction, so add the setpoint velocity, and reset it with the current distance and speed. Profiling the distance to the goal keeps the path straight. And W P I Lib twenty twenty-seven has no holonomic drive controller, so assemble the pieces yourself, with realistic tolerances."},
    {"screen": _bul("Try It Yourself", ["In simulation; do not commit these changes", "1. Add DriveToPose.java with its imports", "2. reset with (4.0, -1.0, 90 degrees), goal (6.5, -3.5, 180 degrees), zero velocities; print one calculate", "3. omega is the 4.0 limit; vx and vy are small", "4. Change the heading to 0 degrees and compare vx and vy", "5. controller.atGoal(goal, goal) prints true", "6. Delete the added lines"]),
     "speak": "The lesson page has steps to try in simulation. The class itself was run on the course's code checker, but these steps were not run in a project, so tell a mentor if a name differs, and do not commit these changes. One: add the Drive To Pose file to your project, with its imports. Two: in the Robot constructor, build one, call reset with a pose at four, minus one, facing ninety degrees, the goal at six point five, minus three point five, facing one hundred eighty degrees, and zero chassis velocities, then print one calculate of the same pose and goal. Three: run Simulate Robot Code. The first omega should be the four radians per second limit, and v x and v y should be small, because the profile has only just started speeding up. Four: change the robot's heading to zero degrees and compare v x and v y. The same field motion has different robot-relative numbers. Five: print at goal with the goal as both arguments. It should be true. Six: delete the added lines when you are done."},
]
