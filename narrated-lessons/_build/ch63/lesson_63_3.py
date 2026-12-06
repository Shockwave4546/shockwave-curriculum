import html as _h

EYEBROW = "Ch. 63 &middot; Autonomous II"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, _h.escape(t, quote=False)) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (_h.escape(h2, quote=False), lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (_h.escape(h2, quote=False), _h.escape(code, quote=False)))


def _cut(code, n):
    lines = code.split("\n")
    return "\n".join(lines[:n]), "\n".join(lines[n:])



FACTORY = """autoFactory = new AutoFactory(drive::getPose, drive::resetPose, drive::followTrajectory, true, drive);"""

FOLLOW = """private final PIDController xController = new PIDController(5.0, 0.0, 0.0);
private final PIDController yController = new PIDController(5.0, 0.0, 0.0);
private final PIDController headingController = new PIDController(5.0, 0.0, 0.0);
// once, in the constructor: headingController.enableContinuousInput(-Math.PI, Math.PI);

public void followTrajectory(SwerveSample sample)
{
    Pose2d pose = getPose();
    ChassisVelocities fieldRelative = new ChassisVelocities(
        sample.vx + xController.calculate(pose.getX(), sample.x),
        sample.vy + yController.calculate(pose.getY(), sample.y),
        sample.omega + headingController.calculate(pose.getRotation().getRadians(), sample.heading));
    runVelocity(fieldRelative.toRobotRelative(pose.getRotation()));
}"""
FOLLOW_A, FOLLOW_B = _cut(FOLLOW, 5)

ROUTINE = """// In the Robot constructor, after the factory exists
autoFactory.addRoutine(this, "Test Path", routine ->
{
    var testPath = routine.trajectory("TestPath");

    routine.active().onTrue(
        Command.noRequirements(co ->
        {
            co.await(testPath.cmd());
            drive.stop();
        }).named("Test Path"));
});

// at the end of the constructor, so the opmode shows up on the Driver Station
publishOpModes();"""

START_A = """autoFactory.addRoutine(this, "Test Path", routine ->
{
    var testPath = routine.trajectory("TestPath");

    // Runs at selection, with the robot disabled. Not before the first enable of the match.
    testPath.getInitialPose().ifPresent(this::startAt);

    routine.active().onTrue(testPath.cmd().withAutomaticName());
});"""

START_B = """// In Robot (Lesson 62.1): set only if the robot has never been enabled yet
private boolean enabledOnce = false;

private void startAt(Pose2d start)
{
    if (!enabledOnce)
    {
        drive.resetPose(start);
    }
}

// Add this line inside robotPeriodic()
enabledOnce = enabledOnce || RobotState.isEnabled();"""

BEATS = [
    {
        'screen': _title("From Path to Opmode", "ChoreoLib, the factory, following one sample and a routine in an opmode"),
        'speak': "A traj file does nothing by itself. It is data. For the robot to follow it, code has to read it, ask for the right sample every loop, and turn that sample into wheel commands. This lesson connects Choreo's library, Choreo Lib, to the Drive of lesson fifty-seven point three and the pose estimator of chapter fifty-eight, and puts the whole thing in an autonomous op mode from lesson sixty-two point one. Choreo is the team's current path tool and may change. Everything here is written against Choreo Lib's Commands version three build. Until it is published, a mentor adds it to your project by compiling Choreo's source into it, and the exact names are checked again when it is published. Every number and name is an example. The code in this lesson is text only: it uses your own robot classes and a library that is not on the course's code checker.",
    },
    {
        'screen': _bul("The Road Ahead", ["A path is not an auto", "The three things the factory needs", "Following one sample", "The routine in an opmode", "Setting the start pose on selection", "The alliance must be known", "The frame again"]),
        'speak': "Here is the plan. A path is not an auto. The three things the factory needs. Following one sample. The routine in an op mode. Setting the start pose on selection. The alliance must be known. And the frame again.",
    },
    {
        'screen': _bul("A Path Is Not an Auto", [
            "A path is a motion; an autonomous routine is what the robot does: set its pose, follow the path, run a mechanism on the way, stop",
            "AutoFactory: made once, in Robot; it knows how to read the pose, set the pose and drive one sample; it also makes routines",
            "AutoRoutine: one autonomous routine; it exists only while its opmode is selected",
            "AutoTrajectory: one path inside a routine; it makes the commands that follow the path",
        ]),
        'speak': "A path is a motion. An autonomous routine is what the robot does: set its pose, follow the path, run a mechanism on the way, stop. So Choreo Lib has three pieces. Auto Factory is made once, in Robot. It knows how to read the pose, set the pose, and drive one sample. It also makes routines. Auto Routine is one autonomous routine. It exists only while its op mode is selected. And Auto Trajectory is one path inside a routine. It makes the commands that follow the path.",
    },
    {
        'screen': _bul("Only Asked-For Paths Appear", [
            "Only a path that a routine has asked for appears in the Driver Station",
            "A new .traj file with no routine behind it is just a file",
        ]),
        'speak': "Only a path that a routine has asked for appears in the Driver Station. A new traj file with no routine behind it is just a file.",
    },
    {
        'screen': _code("The Factory", FACTORY),
        'speak': "The factory needs three things. Here is how it is made. Auto factory equals new Auto Factory, with drive double colon get pose, drive double colon reset pose, drive double colon follow trajectory, true, and drive.",
    },
    {
        'screen': _bul("The Factory's Arguments", [
            "drive::getPose: where is the robot now? From your estimator (Lesson 58.1)",
            "drive::resetPose: move the pose estimate to a given pose; from your estimator (Lesson 58.3)",
            "drive::followTrajectory: drive toward one sample; the method below",
            "true: mirror paths when the robot is red; from ChoreoLib",
            "drive: the mechanism the path commands need; your Drive",
        ]),
        'speak': "Here is what each argument is for. Get pose answers: where is the robot now? It comes from your estimator, lesson fifty-eight point one. Reset pose moves the pose estimate to a given pose, also from your estimator, lesson fifty-eight point three. Follow trajectory drives toward one sample, and it is the method below. True means mirror paths when the robot is red, and that comes from Choreo Lib. And drive is the mechanism the path commands need: your Drive.",
    },
    {
        'screen': _bul("Reset the Pose, Never the Gyro", [
            "resetPose must not zero the gyro",
            "Give the estimator the gyro's current reading and the new pose (Lesson 58.3): resetPosition(gyroNow, positions, pose)",
            "In the test project, a resetPose that also forced the simulated gyro made every second run start with the wrong heading",
        ]),
        'speak': "Reset pose must not zero the gyro. Give the estimator the gyro's current reading and the new pose, as lesson fifty-eight point three taught: reset position, with gyro now, positions, pose. In the test project, a version of reset pose that also forced the simulated gyro made every second run start with the wrong heading. Reset the pose, never the gyro.",
    },
    {
        'screen': _bul("Following One Sample", [
            "ChoreoLib hands your code one SwerveSample per loop",
            "It holds the planned x, y, heading, and the planned velocities vx, vy and omega (field-relative)",
            "Your method turns it into a command for runVelocity (Lesson 57.3)",
        ]),
        'speak': "Choreo Lib hands your code one Swerve Sample per loop. It holds the planned x, y, heading, and the planned velocities v x, v y and omega, field-relative. Your method turns it into a command for run velocity, from lesson fifty-seven point three.",
    },
    {
        'screen': _code("Following One Sample (1)", FOLLOW_A),
        'speak': "Three PID controllers are made as fields. The x controller, the y controller and the heading controller each use P gain five, I zero and D zero. A comment says that once, in the constructor, the heading controller enables continuous input from minus pi to pi.",
    },
    {
        'screen': _code("Following One Sample (2)", FOLLOW_B),
        'speak': "The method follow trajectory takes a sample. It gets the pose. It builds field relative chassis velocities from three sums. The first is the sample's v x plus the x controller's calculation from the pose's x toward the sample's x. The second is the sample's v y plus the y controller's calculation from the pose's y toward the sample's y. The third is the sample's omega plus the heading controller's calculation from the pose's rotation in radians toward the sample's heading. Then it calls run velocity with the field relative velocities converted to robot relative, using the pose's rotation.",
    },
    {
        'screen': _bul("Feedforward Plus Correction", [
            "Two parts add together, as in Lesson 61.3",
            "The sample's own velocity is the feedforward: the speed the plan needs, and it does most of the work",
            "The three PID controllers add a correction from the difference between where the robot should be and where it is, so small errors do not grow",
            "The gains 5.0 are made-up starting points that Lesson 63.6 tunes",
        ]),
        'speak': "Two parts add together, as in lesson sixty-one point three. The sample's own velocity is the feedforward: it is the speed the plan needs, and it does most of the work. The three PID controllers add a correction from the difference between where the robot should be and where it is, so small errors do not grow. The gains of five point zero are made-up starting points that lesson sixty-three point six tunes.",
    },
    {
        'screen': _bul("Field-Relative to Robot-Relative", [
            "runVelocity wants robot-relative velocities, and the sample is field-relative",
            "So the last line rotates it by the robot's heading (Lesson 56.3, toRobotRelative)",
            "The heading controller wraps at half a turn, so 179 and -179 degrees are two apart, not 358",
        ]),
        'speak': "Run velocity wants robot relative velocities, and the sample is field relative, so the last line rotates it by the robot's heading, from lesson fifty-six point three, to robot relative. The heading controller wraps at half a turn, so one hundred seventy-nine and minus one hundred seventy-nine degrees are two apart, not three hundred fifty-eight.",
    },
    {
        'screen': _code("The Routine in an Opmode", ROUTINE),
        'speak': "Here is the routine in an op mode. In the Robot constructor, after the factory exists, auto factory add routine takes this, the name Test Path, and a routine lambda. Inside, a variable test path is the routine's trajectory named Test Path, with no spaces. Then the routine's active trigger on true starts a command with no requirements. Its body awaits the test path's command, and then calls drive stop. The command is named Test Path. At the end of the constructor, so the op mode shows up on the Driver Station, the code calls publish op modes.",
    },
    {
        'screen': _bul("Read It from the Outside In (1)", [
            "addRoutine(this, \"Test Path\", ...) registers an autonomous opmode named Test Path; the name must be unique among autonomous opmodes",
            "Its body does not run now: it runs each time the opmode is selected, on a fresh AutoRoutine, which ties everything created inside to that opmode (Lesson 38.3)",
            "That is why the routine is never stored in a field or made ahead of time",
        ]),
        'speak': "Read it from the outside in. Add routine, with this and the name Test Path, registers an autonomous op mode named Test Path. The name must be unique among autonomous op modes. Its body does not run now. It runs each time the op mode is selected, on a fresh Auto Routine, which ties everything created inside to that op mode, from lesson thirty-eight point three. That is why the routine is never stored in a field or made ahead of time.",
    },
    {
        'screen': _bul("Read It from the Outside In (2)", [
            "routine.trajectory(\"TestPath\") loads TestPath.traj",
            "In simulation the loaded paths are cleared at selection, so after editing and saving in Choreo you pick the opmode again and the new path is read, without restarting the simulation",
            "On a real robot, deploy again",
        ]),
        'speak': "Routine dot trajectory with the name Test Path loads the Test Path traj file. In simulation the loaded paths are cleared at selection, so after editing and saving in Choreo you pick the op mode again and the new path is read, without restarting the simulation. On a real robot, deploy again.",
    },
    {
        'screen': _bul("Read It from the Outside In (3)", [
            "routine.active() is a trigger that is true while the routine is running: from when the opmode starts until it ends or the robot disables; onTrue(...) starts the first command",
            "testPath.cmd() is the command that follows the path; it needs your Drive, so nothing else drives the robot meanwhile",
            "It ends by itself when the path's time is up, and then feeds the final sample once more",
            "publishOpModes() makes the registered opmodes appear in the Driver Station list; without it, nothing shows",
        ]),
        'speak': "Routine dot active is a trigger that is true while the routine is running: from when the op mode starts until it ends or the robot disables. On true starts the first command. Test path dot cmd is the command that follows the path. It needs your Drive, so nothing else drives the robot meanwhile. It ends by itself when the path's time is up, and then feeds the final sample once more. And publish op modes makes the registered op modes appear in the Driver Station list. Without it, nothing shows.",
    },
    {
        'screen': _bul("Event Markers in Code", [
            "For a path with a mechanism, give a name to an event marker in Choreo (Lesson 63.2) and bind a command to it: testPath.atTime(\"intake\").onTrue(intakeCommand)",
            "The command starts when the robot reaches that moment on the path, while the drive carries on",
            "atTime with a name that is not in the file does nothing useful, and Choreo reports the missing name",
            "More than one path in one routine is Lesson 63.7",
        ]),
        'speak': "For a path with a mechanism, give a name to an event marker in Choreo, from lesson sixty-three point two, and bind a command to it: test path dot at time, with the name intake, dot on true, intake command. The command starts when the robot reaches that moment on the path, while the drive carries on. At time with a name that is not in the file does nothing useful, and Choreo reports the missing name. More than one path in one routine is lesson sixty-three point seven.",
    },
    {
        'screen': _bul("Setting the Start Pose on Selection", [
            "The robot must start the path where the path starts",
            "As in Lesson 62.1, the team sets the pose when the routine is selected, before the first enable, and the drive team places the robot on the marked spot",
            "Nothing resets the pose when autonomous starts",
            "The routine body runs on selection, so the start pose can be set there; the trajectory knows its own first pose, already mirrored for red",
        ]),
        'speak': "The robot must start the path where the path starts. As in lesson sixty-two point one, the team sets the pose when the routine is selected, before the first enable, and the drive team places the robot on the marked spot. Nothing resets the pose when autonomous starts. The routine body runs on selection, so the start pose can be set there. The trajectory knows its own first pose, already mirrored for red.",
    },
    {
        'screen': _code("Start Pose on Selection (1)", START_A),
        'speak': "Here is the routine again, with the start pose. In the body, test path is the trajectory named Test Path. A comment says this runs at selection, with the robot disabled, not before the first enable of the match. Test path get initial pose, if present, calls this double colon start at. Then the routine's active trigger on true starts the test path command with an automatic name.",
    },
    {
        'screen': _code("Start Pose on Selection (2)", START_B),
        'speak': "In Robot, from lesson sixty-two point one, the pose is set only if the robot has never been enabled yet. A private boolean enabled once starts false. The private method start at takes a start pose. If not enabled once, drive reset pose is called with the start. And a comment says to add this line inside robot periodic: enabled once equals enabled once or robot state is enabled.",
    },
    {
        'screen': _bul("No Second Flip", [
            "startAt does not call your AllianceFlip (Lesson 46.4), because ChoreoLib has already done the flip",
            "Flipping twice would put the robot back on the blue side; this is the one place the library's flip replaces yours",
            "If the alliance is unknown at selection, getInitialPose() returns an empty Optional, so nothing is set; select the opmode again once the alliance is known",
            "enabledOnce is there for the reason it was in Lesson 62.1: the framework makes a new opmode object after a disable, and setting the pose again in the middle of a match would throw away what the robot knows",
        ]),
        'speak': "Here, start at does not call your Alliance Flip, from lesson forty-six point four, because Choreo Lib has already done the flip. Flipping twice would put the robot back on the blue side. This is the one place the library's flip replaces yours. If the alliance is unknown at selection, get initial pose returns an empty Optional, so nothing is set. Select the op mode again once the alliance is known. Enabled once is there for the reason it was in lesson sixty-two point one: the framework makes a new op mode object after a disable, and setting the pose again in the middle of a match would throw away what the robot knows.",
    },
    {
        'screen': _bul("The Alliance Must Be Known", [
            "Because the library mirrors paths for red, it has to know which alliance you are on",
            "If the alliance is not known when the routine starts, the routine does not start, and ChoreoLib raises an alert saying so",
            "If it becomes unknown while a path is running, the path command ends",
        ]),
        'speak': "Because the library mirrors paths for red, it has to know which alliance you are on. If the alliance is not known when the routine starts, the routine does not start, and Choreo Lib raises an alert saying so. If it becomes unknown while a path is running, the path command ends.",
    },
    {
        'screen': _bul("Simulation and the Alliance", [
            "In a match the Driver Station knows the alliance",
            "In simulation you must set it yourself: in the simulation's Driver Station window, or a dashboard control your project provides",
            "If a routine does nothing in the simulation, check the alliance first",
            "Different from Lesson 46.4's \"assume Red 1 when unknown\": a path library must not guess, because a wrong guess drives the robot toward the wrong wall",
        ]),
        'speak': "In a match the Driver Station knows the alliance. In simulation you must set it yourself: in the simulation's Driver Station window, or a dashboard control your project provides. If a routine does nothing in the simulation, check the alliance first. This is a different rule from lesson forty-six point four's, assume Red one when unknown: a path library must not guess, because a wrong guess drives the robot toward the wrong wall.",
    },
    {
        'screen': _bul("The Mirrored Flip", [
            "ChoreoLib's mirroring is the mirrored kind: x becomes fieldLength - x, y stays, and the heading becomes pi - heading",
            "In the test project the blue start (1.5, 1.5) facing 0 becomes, for red, a start on the far side of the field facing the blue wall",
            "Check one red path against the field drawing",
        ]),
        'speak': "Choreo Lib's mirroring is the mirrored kind: x becomes field length minus x, y stays, and the heading becomes pi minus heading. In the test project the blue start, one point five, one point five, facing zero, becomes, for red, a start on the far side of the field facing the blue wall. Check one red path against the field drawing.",
    },
    {
        'screen': _bul("The Frame Again", [
            "followTrajectory compares the pose estimate with the sample, so both must be in the same frame (Lesson 63.1): Choreo's corner-origin frame",
            "Setting the pose from getInitialPose() on selection puts the estimator in that frame for autonomous",
            "If something else sets the pose in another frame, the controllers see a gap of several meters on the first loop and drive hard to close it",
            "Log the first sample next to the estimated pose (Lesson 63.5); if the numbers are meters apart before the robot has moved, it is a frame problem and not a gains problem",
        ]),
        'speak': "Follow trajectory compares the pose estimate with the sample, so both must be in the same frame, from lesson sixty-three point one: Choreo's corner origin frame. Setting the pose from get initial pose on selection puts the estimator in that frame for autonomous. If something else sets the pose in another frame, the controllers see a gap of several meters on the first loop and drive hard to close it. This is the first thing to check when a path goes somewhere else: log the first sample next to the estimated pose, which lesson sixty-three point five shows how to do, and if the numbers are meters apart before the robot has moved, it is a frame problem and not a gains problem.",
    },
    {
        'screen': _bul("Note: Frame Differences (1)", [
            "Choreo's frame is not the 2027 center-origin frame of Chapter 46: its origin is a field corner, and +X points toward the red wall (the 2027 frame has +X toward the blue wall)",
            "Lesson 46.1's conversion for a field of length L and width W is (L / 2 - x, W / 2 - y, heading + 180 degrees)",
            "Some flip or mirror step will almost always be needed between code written for one frame and the other (for example a pose from your FieldConstants used in an autonomous)",
        ]),
        'speak': "Note: frame differences. Choreo's frame is not the WPILib twenty twenty-seven center origin frame of chapter forty-six: its origin is a field corner, and plus X points toward the red wall, while the twenty twenty-seven frame has plus X toward the blue wall. As a reference, lesson forty-six point one's conversion for a field of length L and width W is: L over two minus x, W over two minus y, and the heading plus one hundred eighty degrees. Some flip or mirror step will almost always be needed between code written for one frame and code written for the other, for example a pose from your Field Constants used in an autonomous.",
    },
    {
        'screen': _bul("Note: Frame Differences (2)", [
            "Choreo's red flip is a mirror (fieldLength - x, heading pi - heading), while Chapter 46's example field is rotated",
            "So your AllianceFlip and ChoreoLib's flip are not interchangeable",
            "Choreo is expected to change when its updated code is released. Check your team's standard",
        ]),
        'speak': "The note continues. Choreo's red flip is a mirror: field length minus x, and the heading pi minus heading. Chapter forty-six's example field is rotated, so your Alliance Flip and Choreo Lib's flip are not interchangeable. Choreo is expected to change when its updated code is released. Check your team's standard.",
    },
    {
        'screen': _bul("Common Pitfalls (1)", [
            "A .traj with no routine: nothing registers it, so it does not appear as an opmode",
            "Forgetting publishOpModes(): the opmodes are registered but not shown",
            "Resetting the gyro to start the path: reset the pose; the gyro keeps counting",
            "Flipping twice: ChoreoLib flips for red; do not run the path's pose through AllianceFlip as well",
        ]),
        'speak': "Pitfalls. A traj with no routine: nothing registers it, so it does not appear as an op mode. Forgetting publish op modes: the op modes are registered but not shown. Resetting the gyro to start the path: reset the pose, and the gyro keeps counting. And flipping twice: Choreo Lib flips for red, so do not run the path's pose through Alliance Flip as well.",
    },
    {
        'screen': _bul("Common Pitfalls (2)", [
            "Selecting the opmode before the alliance is known: no start pose is set, and the routine will not start",
            "Setting the pose at the start of autonomous, or after the first enable: set it on selection, before the first enable",
            "Forgetting that a name must match: the path name and the event names are exact",
        ]),
        'speak': "More pitfalls. Selecting the op mode before the alliance is known: no start pose is set, and the routine will not start. Setting the pose at the start of autonomous, or after the first enable: set it on selection, before the first enable. And forgetting that a name must match: the path name and the event names are exact.",
    },
    {
        'screen': _bul("Common Pitfalls (3)", [
            "Putting no stop at the end: stop the drive when the path ends (drive.stop() in the example, or your stopCommand() from Lesson 57.3)",
            "Expecting the simulation to be a different program: the sim and the robot differ by one switch, which IO layer is picked (Lesson 57.1); the routine is the same code",
        ]),
        'speak': "Last pitfalls. Putting no stop at the end: stop the drive when the path ends, drive dot stop in the example, or your stop command from lesson fifty-seven point three. And expecting the simulation to be a different program: the sim and the robot differ by one switch, which IO layer is picked, from lesson fifty-seven point one. The routine is the same code.",
    },
    {
        'screen': _bul("Key Takeaways", [
            "A path is data; an autonomous routine wraps it: an AutoFactory made once in Robot, and a routine registered with addRoutine",
            "The factory needs three things from your drivetrain: the pose, a pose reset, and a method that drives one sample",
            "followTrajectory adds the sample's velocity (feedforward) to three PID corrections, and passes the result to runVelocity as robot-relative velocities",
            "The routine body runs at selection: set the start pose there, before the first enable, from getInitialPose(); ChoreoLib has already mirrored it for red",
            "ChoreoLib will not start a routine when the alliance is unknown; in simulation, set the alliance",
            "Reset the pose, not the gyro, and keep the planner and the estimator in the same frame",
            "Choreo is the current tool; if the team changes tools, this chapter will change with it",
        ]),
        'speak': "Takeaways. A path is data. An autonomous routine wraps it: an Auto Factory made once in Robot, and a routine registered with add routine. The factory needs three things from your drivetrain: the pose, a pose reset, and a method that drives one sample. Follow trajectory adds the sample's velocity, the feedforward, to three PID corrections, and passes the result to run velocity as robot relative velocities. The routine body runs at selection, so set the start pose there, before the first enable, from get initial pose. Choreo Lib has already mirrored it for red. Choreo Lib will not start a routine when the alliance is unknown. In simulation, set the alliance. Reset the pose, not the gyro, and keep the planner and the estimator in the same frame. And Choreo is the current tool. If the team changes tools, this chapter will change with it.",
    },
    {
        'screen': _bul("Try It Yourself", [
            "Your robot project, in simulation (Lesson 31.3), with a mentor who has added ChoreoLib; do not commit these changes",
            "1. Make the simple path Practice from Lesson 63.2 and save it in deploy/choreo",
            "2. In Robot, create the AutoFactory with your Drive's methods, add followTrajectory to Drive, register one routine named Practice, ending with publishOpModes()",
            "3. Run WPILib: Simulate Robot Code, set the alliance, select Practice; write down your estimated pose",
            "4. Compare it with the first waypoint in Choreo; if not the same, stop and ask a mentor",
            "5. Enable: the robot should drive the path and stop; note where it ended",
            "6. Disable, select the opmode again, enable: does it start from the same place?",
            "7. Change the alliance, select the opmode again: the start pose should be the mirrored version",
            "8. Edit the path in Choreo, generate, save, select again, run: no need to restart",
            "9. Delete your practice routine and path when you are done",
        ]),
        'speak': "The lesson page has steps to try on your laptop, in your robot project, in simulation, from lesson thirty-one point three, with a mentor who has added Choreo Lib to the project. They were not run in your project when the lesson was written, so tell a mentor if a name differs, and do not commit these changes. One: with a mentor, make the simple path Practice from lesson sixty-three point two, a fixed start and a fixed end two meters away, and save it in your project's deploy choreo folder. Two: in Robot, create the Auto Factory with your own Drive's methods, add follow trajectory to Drive, and register one routine named Practice as shown above, ending with publish op modes. Three: run WPILib, Simulate Robot Code. Before selecting anything, set the alliance in the simulation's Driver Station window. Select Practice. Write down your estimated pose. Four: compare that pose with the first waypoint in Choreo. Are they the same numbers? If not, stop and ask a mentor. Five: enable. The robot should drive the path and stop. Note where it ended. Six: disable, select the op mode again, and enable. Does it start from the same place? Seven: change the alliance to the other color, select the op mode again, and look at the start pose. It should be the mirrored version of the first. Eight: edit the path in Choreo, generate, save, select the op mode again, and run. You should not need to restart the simulation. Nine: delete your practice routine and path when you are done.",
    },
]
