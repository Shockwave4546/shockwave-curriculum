import html as _h

EYEBROW = "Ch. 62 &middot; Autonomous I"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


OPMODE_A = """@Autonomous(name = "Score Then Pickup")
public class ScoreThenPickupAuto implements OpMode
{
    private final Robot robot;
    private Command routine;

    public ScoreThenPickupAuto(Robot robot)
    {
        this.robot = robot;
    }"""

OPMODE_B = """    @Override
    public void start()
    {
        routine = Autos.scoreThenPickup(robot.drive, robot.flywheel);   // Lesson 62.2
        Scheduler.getDefault().schedule(routine);
    }

    @Override
    public void end()
    {
        Scheduler.getDefault().cancel(routine);
    }
}"""

RESET = """// In the Robot constructor, once (Lesson 58.3)
drive.resetPose(AllianceFlip.apply(FieldConstants.Blue.Start.MIDDLE));"""

CHECK_A = """public static String startProblem(Pose2d pose, Pose2d expected, boolean gyroConnected, boolean flywheelIdle)
{
    if (!gyroConnected)
    {
        return "gyro not connected";
    }
    if (!flywheelIdle)
    {
        return "flywheel not idle";
    }"""

CHECK_B = """    if (pose.getTranslation().getDistance(expected.getTranslation()) > 0.3)
    {
        return "pose not at start";
    }
    if (Math.abs(pose.getRotation().minus(expected.getRotation()).getDegrees()) > 10.0)
    {
        return "heading wrong";
    }
    return "ok";
}"""

BEATS = [
    {"screen": _title("How Autonomous Runs", "What starts a routine, what ends it, and what must be true first"),
     "speak": "In autonomous nobody holds a controller. Your code starts by itself, drives the robot and its mechanisms, and has to stop at the right time. Everything the earlier chapters built, commands, mechanisms, the pose estimator and drive to pose, now has to run with no person to catch a mistake. This chapter, Autonomous one, builds routines from those parts. This first lesson is about the frame around a routine: what starts it, what ends it, and what has to be true before the robot moves. The field is the made-up example field of lesson forty-six point one, and every time, speed and tolerance in this chapter is a made-up example number. How long the autonomous period lasts is set by each season's game manual, so this chapter does not state it. Following curved paths is a different technique and belongs to the chapter Autonomous two."},
    {"screen": _bul("The Road Ahead", ["The autonomous opmode", "What the scheduler does at the start", "What happens at the end, and at teleop", "What must be true before it starts", "What runs between steps"]),
     "speak": "Here is the plan. The autonomous op mode. What the scheduler does at the start. What happens at the end, and at teleop. What must be true before the routine starts. And what runs between steps."},
    {"screen": _bul("The Autonomous OpMode", ["WPILib 2027: autonomous code lives in an opmode (Lesson 25.7)", "A class that implements OpMode and carries the @Autonomous annotation", "OpModeRobot finds annotated classes in your robot's package and its subpackages", "The Driver Station lists them by name", "The class must be public, with a public constructor that takes your Robot (or takes nothing)"]),
     "speak": "In WPILib twenty twenty-seven, autonomous code lives in an op mode, from lesson twenty-five point seven: a class that implements OpMode and carries the at Autonomous annotation. OpModeRobot finds annotated classes in your robot's package and its subpackages, and the Driver Station lists them by name. The class must be public, with a public constructor that takes your Robot, or takes nothing."},
    {"screen": _bul("What the Framework Calls", ["Constructor: when the opmode is selected on the Driver Station, while disabled", "disabledPeriodic(): over and over while selected and disabled", "start(): once, when the robot becomes enabled", "periodic(): every loop while enabled", "end(): when the robot disables, or another opmode is selected while enabled", "close(): after that; the object is thrown away and never used again"]),
     "speak": "The framework calls these methods. All of them have empty default versions, so you write only the ones you need. The constructor runs when the op mode is selected on the Driver Station, while the robot is disabled. Disabled periodic runs over and over while it is selected and the robot is disabled. Start runs once, when the robot becomes enabled. Periodic runs every loop while enabled. End runs when the robot disables, or another op mode is selected while enabled. And close runs after that. The object is thrown away and never used again."},
    {"screen": _bul("No Separate Autonomous Hook", ["The Robot class has no separate \"autonomous hook\"", "Older code has autonomousInit() and a getAutonomousCommand() method", "In an opmode project, start() does that job"]),
     "speak": "There is no separate autonomous hook on the Robot class. Older code has autonomous init and a get autonomous command method. In an op mode project, start does that job."},
    {"screen": _code("A Complete Autonomous OpMode (1)", OPMODE_A),
     "speak": "Here is a complete autonomous op mode. It is text only, because it uses the team's robot classes. The annotation gives it the name Score Then Pickup. The class, score then pickup auto, implements OpMode. It keeps the robot in a final field and the routine in a second field. The constructor takes the Robot and only saves it."},
    {"screen": _code("A Complete Autonomous OpMode (2)", OPMODE_B),
     "speak": "In start, the routine is built by Autos dot score then pickup, from lesson sixty-two point two, with the robot's drive and flywheel, and then scheduled. In end, the scheduler cancels the routine."},
    {"screen": _bul("Two Differences from Lesson 25.7", ["The routine is built in start(), not in the constructor", "So anything it reads is read when the robot is about to move", "There is an end() method that cancels the routine"]),
     "speak": "Two things differ from the op mode in lesson twenty-five point seven. The routine is built in start, not in the constructor, so anything it reads is read when the robot is about to move. And there is an end method that cancels the routine. The next two sections explain why."},
    {"screen": _bul("What the Scheduler Does at the Start", ["Robot.robotPeriodic() runs Scheduler.getDefault().run() (Lesson 25.7)", "At enable: start() and then, in the same loop, robotPeriodic()", "So a routine scheduled in start() takes its first turn in that same loop", "Scheduled from an opmode, not inside a command: it gets the opmode scope (Lesson 38.3)"]),
     "speak": "Robot periodic runs the default scheduler, as in lesson twenty-five point seven. When the robot enables, the framework calls start and then, in the same loop, robot periodic. So the routine you schedule in start is queued and takes its first turn in that same loop. And because start is code in an op mode and not inside a command, the routine gets the op mode scope, from lesson thirty-eight point three: it belongs to the selected op mode."},
    {"screen": _bul("Why Not Schedule in the Constructor", ["It runs while the robot is disabled", "The scheduler refuses a command that needs a mechanism then: a failure result, and nothing runs", "A routine with no requirements of its own is accepted", "It then cancels itself at the first step that needs a mechanism"]),
     "speak": "The constructor is the wrong place to schedule. It runs while the robot is disabled, and the scheduler refuses a command that needs a mechanism then: scheduling it gives back a failure result, and nothing runs. A routine with no requirements of its own is accepted, and then cancels itself at the first step that needs a mechanism."},
    {"screen": _bul("At the End, and at Teleop", ["The Driver Station moves to teleop: the framework calls end() and close() on the autonomous opmode", "On the next run(), the scheduler sees that opmode is no longer selected", "It cancels everything scoped to it", "The routine, its children and their cleanups (whenExited) are handled with no code from you"]),
     "speak": "When the Driver Station moves on to your teleop op mode, the framework calls end and close on the autonomous one. On its next run, the scheduler sees that the autonomous op mode is no longer the selected one and cancels everything scoped to it. The routine, its children and their cleanups, the when exited blocks, are all handled with no code from you."},
    {"screen": _bul("Disabling Is Different", ["Disabled while the same opmode stays selected: the opmode's scope is still active", "The scheduler cancels a running command that needs a mechanism, with the whole routine above it", "A routine between steps, only waiting, needs no mechanism at that moment", "So it is not canceled"]),
     "speak": "Disabling is different. If the robot is disabled while the same op mode stays selected, the op mode's scope is still active. The scheduler cancels a running command that needs a mechanism, together with the whole routine above it. But a routine that happens to be between steps, only waiting, needs no mechanism at that moment, so it is not canceled."},
    {"screen": _bul("Tested on the Real Scheduler: Drive, Wait, Drive", ["Another opmode selected during a drive step: routine and drive command canceled on the next run()", "Disabled, same opmode, during a drive step: both canceled", "Disabled during the wait, then enabled again: the routine kept running, on to the second drive", "Disabled during the wait, still disabled when it ended: canceled itself when it tried to start the drive", "cancel(routine) called from outside: everything canceled and the cleanups ran"]),
     "speak": "These results come from running the real Commands version three scheduler on a laptop, with a stand-in for the op mode number and the enabled flag. The routine drives, waits, then drives again. If another op mode was selected during a drive step, the routine and the drive command were canceled on the next run. Disabled, same op mode, during a drive step: the same, both canceled. Disabled during the wait, then enabled again: the routine kept running and went on to the second drive. Disabled during the wait, and still disabled when it ended: the routine canceled itself when it tried to start the drive. And cancel called on the routine from outside: everything canceled and the cleanups ran."},
    {"screen": _bul("Cancel in end() as Well", ["The surprise: a routine carries on from the middle when the robot is enabled again", "end() runs when the robot disables, so canceling there removes the case", "Lesson 25.7: no separate cancel needed when the Driver Station switches opmodes", "Cancel in end() too, and it holds either way", "Enabling again makes a new opmode object: the routine begins again from step one"]),
     "speak": "The third result is the one that surprises people: a routine that carries on from the middle when the robot is enabled again. The one-line end method removes the case, because the framework calls end when the robot disables. Lesson twenty-five point seven said no separate cancel step is needed when autonomous ends. That holds when the Driver Station switches op modes. Cancel in end as well, and it holds either way. Enabling the same autonomous op mode again makes a new op mode object and calls its start, so the routine begins again from step one, wherever the robot now is. The next section guards against that."},
    {"screen": _bul("What Must Be True Before It Starts", ["The pose was set to the start pose: every drive step measures from the estimate (Lesson 58.3)", "The robot is physically on that spot, facing the right way: you, and a tape mark", "The gyro is connected: without it the heading is wrong (Lesson 57.3)", "Mechanisms are idle and where the code thinks they are (Lessons 41.4, 55.3)", "The right opmode is selected, otherwise the wrong routine runs (Lesson 62.3)"]),
     "speak": "A routine trusts the robot completely, so check what it trusts. The pose was set to the start pose, from lesson fifty-eight point three, because every drive step measures from the estimate. The robot is physically on that spot, facing the right way. The estimate cannot see where the robot was put, so that one is up to you, and a tape mark. The gyro is connected, from lesson fifty-seven point three, because without it the heading is wrong. Mechanisms are idle and where the code thinks they are, from lessons forty-one point four and fifty-five point three, because a flywheel already spinning or a mechanism not zeroed breaks a step. And the right op mode is selected, from lesson sixty-two point three, otherwise the wrong routine runs."},
    {"screen": _code("Setting the Pose Once", RESET),
     "speak": "The team's way to set the pose is the one from lesson fifty-eight point three: once, when the robot code initializes, and then the robot is placed on the known start spot. Nothing resets the pose when autonomous starts. In the Robot constructor, drive dot reset pose gets the blue middle start from the field constants, with the alliance flip applied. Reset pose here is a method on the team's Drive that calls the estimator's reset pose. The alliance is asked at that moment. If the Driver Station has not said yet, lesson forty-six point four's rule assumes blue."},
    {"screen": _code("The Start Check (1)", CHECK_A),
     "speak": "What the code can do at the start is compare the estimate with the pose this routine expects, and do nothing if they disagree. Start problem takes the pose, the expected pose, whether the gyro is connected and whether the flywheel is idle. If the gyro is not connected, it returns gyro not connected. If the flywheel is not idle, it returns flywheel not idle."},
    {"screen": _code("The Start Check (2)", CHECK_B),
     "speak": "Then, if the distance between the pose's translation and the expected translation is more than zero point three meters, it returns pose not at start. If the absolute value of the difference between the two rotations is more than ten degrees, it returns heading wrong. Otherwise it returns ok. Keep it with the routines in Autos. The zero point three meters and ten degrees are examples. The rotation's minus wraps, so one hundred seventy-five and minus one hundred seventy-five degrees are only ten apart. In start, schedule the routine only when the answer is ok, and log the answer either way."},
    {"screen": _bul("What the Check Catches, and What It Cannot", ["Catches: a pose set for the wrong alliance", "Catches: a routine that expects a different start", "Catches: a second run after the robot has already driven away", "Cannot catch: a robot placed on the wrong spot; the estimate still holds the start pose", "Only a vision measurement accepted before the start (Chapter 60) could move the estimate toward the truth"]),
     "speak": "Be clear about what this catches: a pose set for the wrong alliance, a routine that expects a different start, and a second run after the robot has already driven away. It cannot catch a robot placed on the wrong spot, because the estimate still holds the start pose. Only a vision measurement accepted before the start, from chapter sixty, could move the estimate toward the truth."},
    {"screen": _bul("What Runs Between Steps", ["While a routine waits with no command holding the drive, the drive's default command runs", "If that is the joystick command set in the Robot constructor (Lesson 57.4), it is global", "A leaning stick can move the robot in autonomous", "Prefer: set the driver's default command in the teleop opmode's constructor (Lesson 38.3)", "Autonomous then keeps the Drive's own stop command", "Agree this with a mentor before changing the robot project"]),
     "speak": "While a routine waits with no command holding the drive, the drive's default command runs. If that default is the joystick command that lesson fifty-seven point four set in the Robot constructor, it is global, and a leaning stick can move the robot in autonomous. Prefer to set the driver's default command in the teleop op mode's constructor, where it applies only to that op mode, as lesson thirty-eight point three explains. Autonomous then keeps the Drive's own stop command. Agree this with a mentor before changing the robot project."},
    {"screen": _bul("Common Pitfalls (1)", ["Scheduling in the constructor: a command that needs a mechanism is refused", "Building the routine in the constructor: a choice or a flipped pose read then may be stale", "No cancel in end(): a routine that was only waiting can carry on when enabled again", "Resetting the pose when autonomous starts: the team sets it once and places the robot"]),
     "speak": "Pitfalls. Scheduling in the constructor: it runs while the robot is disabled, so a command that needs a mechanism is refused. Building the routine in the constructor: values it reads then, such as a choice or a flipped pose, may be stale at the start. No cancel in end: a routine that was only waiting when the robot disabled can carry on when it is enabled again. And resetting the pose when autonomous starts: the team sets it once at initialization and places the robot."},
    {"screen": _bul("Common Pitfalls (2)", ["Believing the start check proves the robot is in the right place: it checks the estimate, not the carpet", "Running the routine a second time without restarting: the estimate says the robot is somewhere else", "A joystick default command left active in autonomous"]),
     "speak": "More pitfalls. Believing the start check proves the robot is in the right place: it checks the estimate, not the carpet. Running the routine a second time without restarting: the estimate says the robot is somewhere else, and the robot probably is. And a joystick default command left active in autonomous: it runs whenever nothing else holds the drive."},
    {"screen": _bul("Key Takeaways", ["An @Autonomous opmode: constructor at selection, start() once at enable, then periodic(), end() and close()", "Build and schedule the routine in start(), and cancel it in end()", "Switching opmodes cancels the routine; disabling alone does not cancel one that is only waiting", "Set the pose once at initialization, place the robot, and compare estimate with expected start", "The start check cannot see a robot put on the wrong spot", "The drive's default command runs between steps: keep the joystick default in teleop"]),
     "speak": "Takeaways. Autonomous code is an at Autonomous op mode: the constructor runs at selection, start once at enable, then periodic, end and close. Build and schedule the routine in start, and cancel it in end. A routine scheduled in an op mode is canceled when another op mode is selected, but disabling alone does not cancel a routine that is only waiting. Set the pose once at initialization, place the robot, and compare the estimate with the expected start before moving. The start check cannot see a robot that was put on the wrong spot. And the drive's default command runs between steps, so keep the joystick default in teleop."},
    {"screen": _bul("Try It Yourself", ["Your robot project, in simulation (Lesson 31.3); do not commit these changes", "1. PracticeAuto, @Autonomous(name = \"Practice\"): print in the constructor, start(), end() and close()", "2. Simulate Robot Code, choose Practice; note when \"constructed\" appears", "3. Enable, then disable; compare the printed order with the list of calls", "4. In start(), schedule a command that waits 5 seconds then prints \"done waiting\"; disable after 2 seconds, enable again at once", "5. Keep the command in a field, cancel it in end(), repeat step 4", "6. Delete the practice class"]),
     "speak": "The lesson page has steps to try on your own laptop, in simulation, in your robot project. They were not run in a project when the lesson was written, so tell a mentor if a name differs on your version, and do not commit these changes. One: make a class named Practice Auto, annotated as an autonomous op mode with the name Practice. Print constructed in its constructor, start in start, end in end and close in close. Two: run Simulate Robot Code, choose Practice as the autonomous op mode in the simulation's Driver Station controls, and note when constructed appears. Three: enable, then disable, and compare the order of the printed lines with the list of framework calls, including whether constructed appears again after close. Four: in start, schedule a command with no requirements that waits five seconds and then prints done waiting. The exact line is on the lesson page. Disable after two seconds, enable again at once, and watch what prints. Five: keep the command in a field, cancel it in end, and repeat step four. Six: delete the practice class when you are done."},
]
