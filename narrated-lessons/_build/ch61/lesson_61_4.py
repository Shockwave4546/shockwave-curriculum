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


REFUSAL = """static String refusal(Pose2d robot, Pose2d goal, double visionAgeSeconds)
{
    if (visionAgeSeconds > MAX_VISION_AGE_SECONDS)
    {
        return "vision too old";
    }
    if (Math.abs(goal.getX()) > FIELD_LENGTH / 2.0 || Math.abs(goal.getY()) > FIELD_WIDTH / 2.0)
    {
        return "goal off the field";
    }
    if (robot.getTranslation().getDistance(goal.getTranslation()) > MAX_ASSIST_DISTANCE_METERS)
    {
        return "too far";
    }
    return "ok";
}"""

CMD_A = """public Command driveToPoseCommand(Pose2d blueGoal, BooleanSupplier driverOverride)
{
    DriveToPose controller = new DriveToPose();

    return run(coroutine -> {
        Pose2d goal = AllianceFlip.apply(blueGoal);           // the alliance, asked now
        String reason = refusal(getPose(), goal, Timer.getTimestamp() - lastVisionSeconds);
        Logger.recordOutput("DriveToPose/Goal", goal);
        Logger.recordOutput("DriveToPose/Start", reason);
        if (!reason.equals("ok"))
        {
            return;                                           // nothing moves
        }"""

CMD_B = """        controller.reset(getPose(), goal, getChassisVelocities().toFieldRelative(getPose().getRotation()));

        int loopsAtGoal = 0;
        while (loopsAtGoal < 10)                              // 0.2 s inside the tolerance
        {
            Pose2d pose = getPose();
            runVelocity(controller.calculate(pose, goal));
            loopsAtGoal = controller.atGoal(pose, goal) ? loopsAtGoal + 1 : 0;
            Logger.recordOutput("DriveToPose/DistanceLeft",
                pose.getTranslation().getDistance(goal.getTranslation()));
            coroutine.yield();
        }
    })
    .until(driverOverride)
    .whenExited(() -> runVelocity(new ChassisVelocities()))
    .named("Drive To Pose");
}"""

OVERRIDE = """BooleanSupplier override = () ->
    Math.hypot(driver.getLeftX(), driver.getLeftY()) > 0.3 || Math.abs(driver.getRightX()) > 0.3;

driver.leftBumper().whileTrue(drive.driveToPoseCommand(FieldConstants.Blue.PICKUP, override));"""

BEATS = [
    {"screen": _title("Making It Driver-Safe", "The command around the math"),
     "speak": "Lesson sixty-one point three wrote the math that drives to a pose. A robot that moves by itself while a person holds a controller needs more than math. This lesson is about the command around it: when it may start, how it ends, how the driver takes over, what to log, how to test it, and what it cannot fix. The limits here are made-up examples. Your mentors and drivers decide the real ones."},
    {"screen": _bul("The Road Ahead", ["Finish or hold", "Don't start on a bad pose", "The command", "Driver override", "Log goal and actual", "Testing it", "What it cannot fix"]),
     "speak": "Here is the plan. Finish or hold. Don't start on a bad pose. The command. Driver override. Logging the goal and the actual pose. Testing it. And what it cannot fix."},
    {"screen": _bul("Finish or Hold", ["Finishes: ends after several loops at the goal. Good for a one-time move", "Holds: ends only when canceled, keeps correcting. Good for staying on a spot while a mechanism works", "With whileTrue, either stops on release", "A finishing command that never reaches tolerance needs a timeout too (Lesson 37.2)", "This lesson's command FINISHES; to hold, remove the exit test"]),
     "speak": "A command that drives to a pose can end two ways, and the choice changes how the driver uses it. A finishing command ends when the robot has been at the goal for several loops. It is good for a one-time move, like go to the pickup and stop. A holding command ends only when canceled, and keeps correcting. It is good for staying on a spot while a mechanism works, or someone bumps you. Bound with while true, either one stops when the button is released. A finishing command that can never reach its tolerance only ends when released, so a timeout is one more safety net. The command in this lesson finishes. To make it hold, remove the loop's exit test and let while true do the ending."},
    {"screen": _bul("Don't Start on a Bad Pose", ["Drive-to-pose trusts the pose completely", "The pose estimator does not tell you how good its answer is", "Your code decides, from things it can know: three example gates"]),
     "speak": "Don't start on a bad pose. Drive-to-pose trusts the pose completely, and the pose estimator does not tell you how good its answer is. Your code has to decide, from things it can know. Here are three example gates."},
    {"screen": _code("The refusal Function", REFUSAL),
     "speak": "Refusal takes the robot pose, the goal, and the age of the last vision measurement in seconds. If the vision age is above the maximum, it returns vision too old. If the absolute value of the goal's X is above half the field length, or the absolute value of its Y is above half the field width, it returns goal off the field. If the distance from the robot to the goal is above the maximum assist distance, it returns too far. Otherwise it returns ok."},
    {"screen": _bul("The Three Gates", ["Recent vision: odometry drifts (Lesson 58.4); use the age of the last ACCEPTED measurement (Lesson 60.4)", "Start the record as \"never\", so a robot that has seen nothing is refused", "Goal on the field: outside the walls is a typo or a double flip", "Close enough: the assist is for the last stretch", "Examples: 2.0 s, 3.0 m, 16 m by 8 m field", "No camera? Choose what else to trust. Log the reason; consider a light or a message"]),
     "speak": "Recent vision: odometry drifts, so if no vision measurement has been accepted lately, the pose could be well off. The drive records the timestamp of the last accepted measurement where it hands measurements to the estimator, and the age is the robot's clock now minus that. Start the record as never, so a robot that has seen nothing is refused. Goal on the field: a goal outside the walls is a typo or a double flip. With the center origin, the test uses half the length and width. Close enough: a long move through a crowded field is not an assist. The assist is for the last stretch. The examples use two seconds, three meters, and the sixteen by eight meter field. A robot with no camera cannot use the first gate, so the team chooses what else to trust. Refusing is quiet for the driver, so log the reason, and consider a light or a message."},
    {"screen": _code("The Command (1): Check Before Moving", CMD_A),
     "speak": "The command puts the gates, lesson forty-six point four's flip, lesson sixty-one point three's controller and the stop together. It is text only. Drive to pose command takes the blue goal and a driver override. It makes a controller. Inside run, it flips the goal for the alliance now, and asks refusal for a reason, using the timer's timestamp minus the last vision time. It logs the goal and the reason. If the reason is not ok, it returns, and nothing moves."},
    {"screen": _code("The Command (2): Drive and Stop", CMD_B),
     "speak": "Then it resets the controller with the pose, the goal and the field-relative velocity. It loops until it has been at the goal for ten loops in a row, which is zero point two seconds inside the tolerance. Each loop it reads the pose, runs the calculated velocity, counts or resets loops at goal, logs the distance left, and yields. The command also ends when the driver override is true. When it exits, it stops the drive. Its name is Drive To Pose. The last vision seconds field belongs to Drive, starts at negative infinity, and is set to each accepted measurement's timestamp."},
    {"screen": _bul("Four Things to Notice", ["The goal is flipped inside the body, when the command starts (Lesson 46.4)", "Speed capped inside DriveToPose: 2 m/s, half the teleop top speed of Lesson 57.4", "whenExited stops the drive however it ends: arrived, refused, released or overridden", "The drive is required: the default command pauses and comes back after"]),
     "speak": "Four things to notice. One: the goal is flipped inside the body, when the command starts, not when it was built. Build-time flipping freezes whatever the alliance was then. Two: the speed is capped inside Drive To Pose, at two meters per second in the example, half the teleop top speed of lesson fifty-seven point four. An assist that is faster than the driver expects is not an assist. Three: when exited stops the drive however the command ends: arrived, refused, released or overridden. Four: the drive is required, so the default command is paused while this runs and comes back after it."},
    {"screen": _code("Driver Override", OVERRIDE),
     "speak": "The driver must always be able to take over, instantly, without thinking about which button. Releasing the held button does that. Add a second way: moving a stick ends the command. The override is true when the left stick's distance from center is above zero point three, or the size of the right stick's X is above zero point three. The left bumper, while true, runs the drive to pose command to the blue pickup pose with that override."},
    {"screen": _bul("About the Override", ["0.3 is an example: a resting or lightly bumped stick does not cancel; a deliberate push does", "whileTrue starts only when the button goes from released to pressed", "After an override it does NOT restart while the button is still held", "Release and press again", "The button mapping changes with each year's game (Lesson 57.4)"]),
     "speak": "The threshold of zero point three is an example: high enough that a resting or lightly bumped stick does not cancel, low enough that a deliberate push does. Because while true starts only when the button goes from released to pressed, a command that ended by override does not restart while the button is still held. The driver has to let go and press again, which is what you want. The button mapping is a choice that changes with each year's game."},
    {"screen": _bul("Log Goal and Actual", ["DriveToPose/Goal, DriveToPose/Start, DriveToPose/DistanceLeft (Lesson 47.3)", "AdvantageScope 2D Field: goal as a ghost, Drive/Pose as a robot (Chapter 49)", "Plot distance left in the Line Graph tab", "Falls smoothly and settles: healthy", "Wobbles: gains too high", "Stalls short: gains too low or tolerance too tight"]),
     "speak": "When something goes wrong, you want to see where the robot was told to go and where it believed it was. The command logs the goal, the start reason and the distance left. In AdvantageScope, drag the goal into the two D Field tab as a ghost, and the drive's Drive slash Pose as a robot, and plot the distance left in the Line Graph tab. A distance that falls smoothly and settles is healthy. One that wobbles points to gains that are too high, and one that stalls short points to gains too low, or a tolerance too tight."},
    {"screen": _bul("Testing It: Work Up in Steps (Lesson 57.4)", ["1. Simulation: tests logic (signs, frames, flip, gates, override), not accuracy", "2. On blocks, only to check directions: the gyro does not turn, so heading never arrives and wheels keep spinning", "Keep a hand on the button", "3. Open floor: low speed cap, mentor ready to disable, nobody near the path", "4. Then raise the speed, and only then use it near field pieces"]),
     "speak": "Testing it. Work up in steps. One: simulation. The simulated robot has no slip and no error, so it tests the logic, meaning signs, frames, the flip, the gates and the override, not the accuracy. Two: on blocks, wheels off the floor, only to check directions. The wheels turn, so odometry believes the robot moves, but the gyro does not turn. The heading therefore never reaches its goal, and the wheels keep spinning to turn. That is expected, and a reason to keep a hand on the button. Three: open floor, with a low speed cap, a mentor ready to disable the robot, and nobody near the path. Four: then raise the speed, and only then use it near field pieces."},
    {"screen": _bul("What It Cannot Fix", ["It drives the ESTIMATE to the goal", "Estimate 0.3 m off: it stops 0.3 m from the real spot while distance left reads zero", "Fix with better vision, calibration and a correct layout, not gains", "Cannot fix a wrong goal, start pose or layout", "It does not avoid anything: straight through walls, robots and game pieces", "Path planning around obstacles: \"Autonomous II\""]),
     "speak": "What it cannot fix. Drive-to-pose drives the estimate to the goal. If the estimate is wrong, the robot goes to the wrong place and the logs say everything is fine. If the estimate is zero point three meters off, the robot stops zero point three meters from the real spot while the distance left reads zero. Better vision, calibration and a correct layout fix that, not gains. It also cannot fix a wrong goal, a wrong start pose or a layout that does not match the field. And it does not avoid anything: it heads straight for the goal, through walls, robots and game pieces. Planning paths around obstacles belongs to the chapter Autonomous two."},
    {"screen": _bul("Common Pitfalls (1)", ["No check before starting", "Flipping when the command is built: flip inside the body", "No stop at the end", "No override"]),
     "speak": "Pitfalls. No check before starting: starting with a stale pose sends the robot somewhere you did not mean. Flipping when the command is built: the alliance may change afterward, so flip inside the body. No stop at the end: without when exited, a command that ends can leave the last velocity running. And no override: a driver who cannot take over will disable the robot, or hit something."},
    {"screen": _bul("Common Pitfalls (2)", ["Teleop speed in an assist", "Testing only in simulation", "Expecting the heading to arrive on blocks", "Trusting \"distance left: 0\": check the real spot with a tape measure"]),
     "speak": "More pitfalls. Teleop speed in an assist: use a lower cap. Testing only in simulation: it cannot show slip, drift or a bad camera. Expecting the heading to arrive on blocks: the gyro does not turn there. And trusting distance left, zero. It is the distance in the estimate, not on the carpet, so check the real spot with a tape measure."},
    {"screen": _bul("Key Takeaways", ["Finish or hold: decide, and bind with whileTrue so release cancels", "Refuse an old vision measurement, a goal off the field or too far away; log the reason", "Flip the goal when the command starts, cap speed, always stop in whenExited", "A stick push overrides; keep the button mapping easy to change", "Log goal and actual; simulation, then blocks, then open floor at low speed", "It cannot fix a wrong pose or avoid obstacles"]),
     "speak": "Takeaways. Decide whether the command finishes at the goal or holds it, and bind it with while true, so release cancels it. Refuse to start with an old vision measurement, a goal off the field or a goal too far away, and log the reason. Flip the goal for the alliance when the command starts, cap its speed, and always stop in when exited. Let a stick push override it, and keep the button mapping easy to change. Log the goal and the actual pose, and test in simulation, then on blocks, then on open floor at low speed. And remember it cannot fix a wrong pose or avoid obstacles."},
    {"screen": _bul("Try It Yourself", ["In simulation; do not commit these changes", "1. Scratch class: age 0.5 s, goal 1 m (ok); age 5 s (vision too old); goal x = 9 (goal off the field); goal 4 m away (too far)", "2. Add driveToPoseCommand; with no vision, set lastVisionSeconds to now in a scratch line, remove it after", "3. Simulate, click Teleoperated, hold the button, watch the 2D Field tab", "4. Hold again and push the left stick: the command stops, your stick drives", "5. Release and push the stick: normal driving", "6. Undo with git restore (Lesson 30.4)"]),
     "speak": "The lesson page has steps to try in simulation. They were not run when the lesson was written, so tell a mentor if a name differs, and do not commit these changes. One: add refusal to a scratch class and print it for four inputs. A vision age of zero point five seconds with a goal one meter away gives ok. An age of five seconds gives vision too old. A goal at x equals nine gives goal off the field. And a goal four meters away gives too far. Two: if your simulated drive has Drive To Pose, add the drive to pose command. In simulation there may be no vision, so set last vision seconds to the current time in a scratch line, and remove that line afterward. Three: run Simulate Robot Code, click Teleoperated, hold the button, and watch the robot in the two D Field tab. Four: press and hold again, then push the left stick. The command should stop and your stick should drive. Five: release the button and push the stick: normal driving. Six: undo your changes with git restore."},
]
