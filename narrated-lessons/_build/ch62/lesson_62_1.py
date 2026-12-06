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

RESET = """// In each autonomous opmode's constructor, which runs when it is selected
robot.startAt(FieldConstants.Blue.Start.MIDDLE);

// In Robot
private boolean enabledOnce = false;

public void startAt(Pose2d blueStart)
{
    if (!enabledOnce)
    {
        drive.resetPose(AllianceFlip.apply(blueStart));
    }
}

// Add this line inside robotPeriodic()
enabledOnce = enabledOnce || RobotState.isEnabled();"""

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
    {
        'screen': '<div class="scr-title">\n      <div class="scr-eyebrow">Ch. 62 &middot; Autonomous I</div>\n      <h1>How Autonomous Runs</h1>\n      <p class="scr-sub">What starts a routine, what ends it, and what must be true first</p>\n    </div>',
        'speak': "In autonomous nobody holds a controller. Your code starts by itself, drives the robot and its mechanisms, and has to stop at the right time. Everything the earlier chapters built, commands, mechanisms, the pose estimator and drive to pose, now has to run with no person to catch a mistake. This chapter, Autonomous one, builds routines from those parts. This first lesson is about the frame around a routine: what starts it, what ends it, and what has to be true before the robot moves. The field is the made-up example field of lesson forty-six point one, and every time, speed and tolerance in this chapter is a made-up example number. How long the autonomous period lasts is set by each season's game manual, so this chapter does not state it. Following curved paths is a different technique and belongs to the chapter Autonomous two.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>\n      <li><span class="num">1</span><span>The autonomous opmode</span></li>\n      <li><span class="num">2</span><span>What the scheduler does at the start</span></li>\n      <li><span class="num">3</span><span>What happens at the end, and at teleop</span></li>\n      <li><span class="num">4</span><span>What must be true before it starts</span></li>\n      <li><span class="num">5</span><span>What runs between steps</span></li>\n    </ul></div>',
        'speak': 'Here is the plan. The autonomous op mode. What the scheduler does at the start. What happens at the end, and at teleop. What must be true before the routine starts. And what runs between steps.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">The Autonomous OpMode</h2><ul>\n      <li><span class="num">1</span><span>WPILib 2027: autonomous code lives in an opmode (Lesson 25.7)</span></li>\n      <li><span class="num">2</span><span>A class that implements OpMode and carries the @Autonomous annotation</span></li>\n      <li><span class="num">3</span><span>OpModeRobot finds annotated classes in your robot\'s package and its subpackages</span></li>\n      <li><span class="num">4</span><span>The Driver Station lists them by name</span></li>\n      <li><span class="num">5</span><span>The class must be public, with a public constructor that takes your Robot (or takes nothing)</span></li>\n    </ul></div>',
        'speak': "In WPILib twenty twenty-seven, autonomous code lives in an op mode, from lesson twenty-five point seven: a class that implements OpMode and carries the at Autonomous annotation. OpModeRobot finds annotated classes in your robot's package and its subpackages, and the Driver Station lists them by name. The class must be public, with a public constructor that takes your Robot, or takes nothing.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">What the Framework Calls</h2><ul>\n      <li><span class="num">1</span><span>Constructor: when the opmode is selected on the Driver Station, while disabled</span></li>\n      <li><span class="num">2</span><span>disabledPeriodic(): over and over while selected and disabled</span></li>\n      <li><span class="num">3</span><span>start(): once, when the robot becomes enabled</span></li>\n      <li><span class="num">4</span><span>periodic(): every loop while enabled</span></li>\n      <li><span class="num">5</span><span>end(): when the robot disables, or another opmode is selected while enabled</span></li>\n      <li><span class="num">6</span><span>close(): after that; the object is thrown away and never used again</span></li>\n    </ul></div>',
        'speak': 'The framework calls these methods. All of them have empty default versions, so you write only the ones you need. The constructor runs when the op mode is selected on the Driver Station, while the robot is disabled. Disabled periodic runs over and over while it is selected and the robot is disabled. Start runs once, when the robot becomes enabled. Periodic runs every loop while enabled. End runs when the robot disables, or another op mode is selected while enabled. And close runs after that. The object is thrown away and never used again.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">No Separate Autonomous Hook</h2><ul>\n      <li><span class="num">1</span><span>The Robot class has no separate "autonomous hook"</span></li>\n      <li><span class="num">2</span><span>Older code has autonomousInit() and a getAutonomousCommand() method</span></li>\n      <li><span class="num">3</span><span>In an opmode project, start() does that job</span></li>\n    </ul></div>',
        'speak': 'There is no separate autonomous hook on the Robot class. Older code has autonomous init and a get autonomous command method. In an op mode project, start does that job.',
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">A Complete Autonomous OpMode (1)</div>\n    <pre class="code"><code>@Autonomous(name = "Score Then Pickup")\npublic class ScoreThenPickupAuto implements OpMode\n{\n    private final Robot robot;\n    private Command routine;\n\n    public ScoreThenPickupAuto(Robot robot)\n    {\n        this.robot = robot;\n    }</code></pre>',
        'speak': "Here is a complete autonomous op mode. It is text only, because it uses the team's robot classes. The annotation gives it the name Score Then Pickup. The class, score then pickup auto, implements OpMode. It keeps the robot in a final field and the routine in a second field. The constructor takes the Robot and only saves it.",
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">A Complete Autonomous OpMode (2)</div>\n    <pre class="code"><code>    @Override\n    public void start()\n    {\n        routine = Autos.scoreThenPickup(robot.drive, robot.flywheel);   // Lesson 62.2\n        Scheduler.getDefault().schedule(routine);\n    }\n\n    @Override\n    public void end()\n    {\n        Scheduler.getDefault().cancel(routine);\n    }\n}</code></pre>',
        'speak': "In start, the routine is built by Autos dot score then pickup, from lesson sixty-two point two, with the robot's drive and flywheel, and then scheduled. In end, the scheduler cancels the routine.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Two Differences from Lesson 25.7</h2><ul>\n      <li><span class="num">1</span><span>The routine is built in start(), not in the constructor</span></li>\n      <li><span class="num">2</span><span>So anything it reads is read when the robot is about to move</span></li>\n      <li><span class="num">3</span><span>There is an end() method that cancels the routine</span></li>\n    </ul></div>',
        'speak': 'Two things differ from the op mode in lesson twenty-five point seven. The routine is built in start, not in the constructor, so anything it reads is read when the robot is about to move. And there is an end method that cancels the routine. The next two sections explain why.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">What the Scheduler Does at the Start</h2><ul>\n      <li><span class="num">1</span><span>Robot.robotPeriodic() runs Scheduler.getDefault().run() (Lesson 25.7)</span></li>\n      <li><span class="num">2</span><span>At enable: start() and then, in the same loop, robotPeriodic()</span></li>\n      <li><span class="num">3</span><span>So a routine scheduled in start() takes its first turn in that same loop</span></li>\n      <li><span class="num">4</span><span>Scheduled from an opmode, not inside a command: it gets the opmode scope (Lesson 38.3)</span></li>\n    </ul></div>',
        'speak': 'Robot periodic runs the default scheduler, as in lesson twenty-five point seven. When the robot enables, the framework calls start and then, in the same loop, robot periodic. So the routine you schedule in start is queued and takes its first turn in that same loop. And because start is code in an op mode and not inside a command, the routine gets the op mode scope, from lesson thirty-eight point three: it belongs to the selected op mode.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Why Not Schedule in the Constructor</h2><ul>\n      <li><span class="num">1</span><span>It runs while the robot is disabled</span></li>\n      <li><span class="num">2</span><span>The scheduler refuses a command that needs a mechanism then: a failure result, and nothing runs</span></li>\n      <li><span class="num">3</span><span>A routine with no requirements of its own is accepted</span></li>\n      <li><span class="num">4</span><span>It then cancels itself at the first step that needs a mechanism</span></li>\n    </ul></div>',
        'speak': 'The constructor is the wrong place to schedule. It runs while the robot is disabled, and the scheduler refuses a command that needs a mechanism then: scheduling it gives back a failure result, and nothing runs. A routine with no requirements of its own is accepted, and then cancels itself at the first step that needs a mechanism.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">At the End, and at Teleop</h2><ul>\n      <li><span class="num">1</span><span>The Driver Station moves to teleop: the framework calls end() and close() on the autonomous opmode</span></li>\n      <li><span class="num">2</span><span>On the next run(), the scheduler sees that opmode is no longer selected</span></li>\n      <li><span class="num">3</span><span>It cancels everything scoped to it</span></li>\n      <li><span class="num">4</span><span>The routine, its children and their cleanups (whenExited) are handled with no code from you</span></li>\n    </ul></div>',
        'speak': 'When the Driver Station moves on to your teleop op mode, the framework calls end and close on the autonomous one. On its next run, the scheduler sees that the autonomous op mode is no longer the selected one and cancels everything scoped to it. The routine, its children and their cleanups, the when exited blocks, are all handled with no code from you.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Disabling Is Different</h2><ul>\n      <li><span class="num">1</span><span>Disabled while the same opmode stays selected: the opmode\'s scope is still active</span></li>\n      <li><span class="num">2</span><span>The scheduler cancels a running command that needs a mechanism, with the whole routine above it</span></li>\n      <li><span class="num">3</span><span>A routine between steps, only waiting, needs no mechanism at that moment</span></li>\n      <li><span class="num">4</span><span>So it is not canceled</span></li>\n    </ul></div>',
        'speak': "Disabling is different. If the robot is disabled while the same op mode stays selected, the op mode's scope is still active. The scheduler cancels a running command that needs a mechanism, together with the whole routine above it. But a routine that happens to be between steps, only waiting, needs no mechanism at that moment, so it is not canceled.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Tested on the Real Scheduler: Drive, Wait, Drive</h2><ul>\n      <li><span class="num">1</span><span>Another opmode selected during a drive step: routine and drive command canceled on the next run()</span></li>\n      <li><span class="num">2</span><span>Disabled, same opmode, during a drive step: both canceled</span></li>\n      <li><span class="num">3</span><span>Disabled during the wait, then enabled again: the routine kept running, on to the second drive</span></li>\n      <li><span class="num">4</span><span>Disabled during the wait, still disabled when it ended: canceled itself when it tried to start the drive</span></li>\n      <li><span class="num">5</span><span>cancel(routine) called from outside: everything canceled and the cleanups ran</span></li>\n    </ul></div>',
        'speak': 'These results come from running the real Commands version three scheduler on a laptop, with a stand-in for the op mode number and the enabled flag. The routine drives, waits, then drives again. If another op mode was selected during a drive step, the routine and the drive command were canceled on the next run. Disabled, same op mode, during a drive step: the same, both canceled. Disabled during the wait, then enabled again: the routine kept running and went on to the second drive. Disabled during the wait, and still disabled when it ended: the routine canceled itself when it tried to start the drive. And cancel called on the routine from outside: everything canceled and the cleanups ran.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Cancel in end() as Well</h2><ul>\n      <li><span class="num">1</span><span>The surprise: a routine carries on from the middle when the robot is enabled again</span></li>\n      <li><span class="num">2</span><span>end() runs when the robot disables, so canceling there removes the case</span></li>\n      <li><span class="num">3</span><span>Lesson 25.7\'s warning: the automatic cancel covers switching opmodes, not disabling</span></li>\n      <li><span class="num">4</span><span>Cancel in end() too, and it holds either way</span></li>\n      <li><span class="num">5</span><span>Enabling again makes a new opmode object: the routine begins again from step one</span></li>\n    </ul></div>',
        'speak': 'The third result is the one that surprises people: a routine that carries on from the middle when the robot is enabled again. The one-line end method removes the case, because the framework calls end when the robot disables. As lesson twenty-five point seven warns, the automatic cancel covers switching op modes, not disabling. Cancel in end as well, and it holds either way. Enabling the same autonomous op mode again makes a new op mode object and calls its start, so the routine begins again from step one, wherever the robot now is. The next section guards against that.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">What Must Be True Before It Starts</h2><ul>\n      <li><span class="num">1</span><span>The pose was set to the start pose: every drive step measures from the estimate (Lesson 58.3)</span></li>\n      <li><span class="num">2</span><span>The robot is physically on that spot, facing the right way: you, and a tape mark</span></li>\n      <li><span class="num">3</span><span>The gyro is connected: without it the heading is wrong (Lesson 57.3)</span></li>\n      <li><span class="num">4</span><span>Mechanisms are idle and where the code thinks they are (Lessons 41.4, 55.3)</span></li>\n      <li><span class="num">5</span><span>The right opmode is selected, otherwise the wrong routine runs (Lesson 62.3)</span></li>\n    </ul></div>',
        'speak': 'A routine trusts the robot completely, so check what it trusts. The pose was set to the start pose, from lesson fifty-eight point three, because every drive step measures from the estimate. The robot is physically on that spot, facing the right way. The estimate cannot see where the robot was put, so that one is up to you, and a tape mark. The gyro is connected, from lesson fifty-seven point three, because without it the heading is wrong. Mechanisms are idle and where the code thinks they are, from lessons forty-one point four and fifty-five point three, because a flywheel already spinning or a mechanism not zeroed breaks a step. And the right op mode is selected, from lesson sixty-two point three, otherwise the wrong routine runs.',
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">Selecting Sets the Pose</div>\n    <pre class="code"><code>// In each autonomous opmode\'s constructor, which runs when it is selected\nrobot.startAt(FieldConstants.Blue.Start.MIDDLE);\n\n// In Robot\nprivate boolean enabledOnce = false;\n\npublic void startAt(Pose2d blueStart)\n{\n    if (!enabledOnce)\n    {\n        drive.resetPose(AllianceFlip.apply(blueStart));\n    }\n}\n\n// Add this line inside robotPeriodic()\nenabledOnce = enabledOnce || RobotState.isEnabled();</code></pre>',
        'speak': "Selecting a routine sets the pose. The drive team has placed the robot on that routine's start spot, and the code trusts them. Each autonomous op mode calls start at, with its own spot, in its constructor, which runs when it is selected. In Robot, start at resets the pose, with the alliance flip applied, only while the robot has never been enabled. That check matters: a new op mode object is made whenever the robot is disabled with the same op mode still selected, including after autonomous. If the alliance was not yet known, red one is assumed. Select the routine again if it turns out different.",
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">The Start Check (1)</div>\n    <pre class="code"><code>public static String startProblem(Pose2d pose, Pose2d expected, boolean gyroConnected, boolean flywheelIdle)\n{\n    if (!gyroConnected)\n    {\n        return "gyro not connected";\n    }\n    if (!flywheelIdle)\n    {\n        return "flywheel not idle";\n    }</code></pre>',
        'speak': 'What the code can do at the start is compare the estimate with the pose this routine expects, and do nothing if they disagree. Start problem takes the pose, the expected pose, whether the gyro is connected and whether the flywheel is idle. If the gyro is not connected, it returns gyro not connected. If the flywheel is not idle, it returns flywheel not idle.',
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">The Start Check (2)</div>\n    <pre class="code"><code>    if (pose.getTranslation().getDistance(expected.getTranslation()) &gt; 0.3)\n    {\n        return "pose not at start";\n    }\n    if (Math.abs(pose.getRotation().minus(expected.getRotation()).getDegrees()) &gt; 10.0)\n    {\n        return "heading wrong";\n    }\n    return "ok";\n}</code></pre>',
        'speak': "Then, if the distance between the pose's translation and the expected translation is more than zero point three meters, it returns pose not at start. If the absolute value of the difference between the two rotations is more than ten degrees, it returns heading wrong. Otherwise it returns ok. Keep it with the routines in Autos. The zero point three meters and ten degrees are examples. The rotation's minus wraps, so one hundred seventy-five and minus one hundred seventy-five degrees are only ten apart. In start, schedule the routine only when the answer is ok, and log the answer either way.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">What the Check Catches, and What It Cannot</h2><ul>\n      <li><span class="num">1</span><span>Catches: a pose set for the wrong alliance</span></li>\n      <li><span class="num">2</span><span>Catches: a routine that expects a different start</span></li>\n      <li><span class="num">3</span><span>Catches: a second run after the robot has already driven away</span></li>\n      <li><span class="num">4</span><span>Cannot catch: a robot placed on the wrong spot; the estimate still holds the start pose</span></li>\n      <li><span class="num">5</span><span>Only a vision measurement accepted before the start (Chapter 60) could move the estimate toward the truth</span></li>\n    </ul></div>',
        'speak': 'Be clear about what this catches: a pose set for the wrong alliance, a routine that expects a different start, and a second run after the robot has already driven away. It cannot catch a robot placed on the wrong spot, because the estimate still holds the start pose. Only a vision measurement accepted before the start, from chapter sixty, could move the estimate toward the truth.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">What Runs Between Steps</h2><ul>\n      <li><span class="num">1</span><span>While a routine waits with no command holding the drive, the drive\'s default command runs</span></li>\n      <li><span class="num">2</span><span>A joystick default set in the Robot constructor would be global</span></li>\n      <li><span class="num">3</span><span>Then a leaning stick could move the robot in autonomous</span></li>\n      <li><span class="num">4</span><span>So Lesson 57.4 sets it in the teleop opmode</span></li>\n      <li><span class="num">5</span><span>Autonomous then keeps the Drive\'s own stop command</span></li>\n      <li><span class="num">6</span><span>Lesson 38.5 shows the team\'s opmode parent classes</span></li>\n    </ul></div>',
        'speak': "While a routine waits with no command holding the drive, the drive's default command runs. If the joystick command were the default set in the Robot constructor, it would be global, and a leaning stick could move the robot in autonomous. That is why lesson fifty-seven point four sets it in the teleop op mode, and autonomous keeps the Drive's own stop command. Lesson thirty-eight point five shows the team's op mode parent classes.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>\n      <li><span class="num">1</span><span>Scheduling in the constructor: a command that needs a mechanism is refused</span></li>\n      <li><span class="num">2</span><span>Building the routine in the constructor: a choice or a flipped pose read then may be stale</span></li>\n      <li><span class="num">3</span><span>No cancel in end(): a routine that was only waiting can carry on when enabled again</span></li>\n      <li><span class="num">4</span><span>Setting the pose after the first enable throws away what the robot knows</span></li>\n    </ul></div>',
        'speak': 'Pitfalls. Scheduling in the constructor: it runs while the robot is disabled, so a command that needs a mechanism is refused. Building the routine in the constructor: values it reads then, such as a choice or a flipped pose, may be stale at the start. No cancel in end: a routine that was only waiting when the robot disabled can carry on when it is enabled again. And setting the pose after the first enable: at the start or end of autonomous it throws away what the robot knows.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>\n      <li><span class="num">1</span><span>Believing the start check proves the robot is in the right place: it checks the estimate, not the carpet</span></li>\n      <li><span class="num">2</span><span>Running the routine a second time without restarting: the estimate says the robot is somewhere else</span></li>\n      <li><span class="num">3</span><span>A joystick default command left active in autonomous</span></li>\n    </ul></div>',
        'speak': 'More pitfalls. Believing the start check proves the robot is in the right place: it checks the estimate, not the carpet. Running the routine a second time without restarting: the estimate says the robot is somewhere else, and the robot probably is. And a joystick default command left active in autonomous: it runs whenever nothing else holds the drive.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>\n      <li><span class="num">1</span><span>An @Autonomous opmode: constructor at selection, start() once at enable, then periodic(), end() and close()</span></li>\n      <li><span class="num">2</span><span>Build and schedule the routine in start(), and cancel it in end()</span></li>\n      <li><span class="num">3</span><span>Switching opmodes cancels the routine; disabling alone does not cancel one that is only waiting</span></li>\n      <li><span class="num">4</span><span>Selecting a routine sets its start pose, before the first enable; start() checks it</span></li>\n      <li><span class="num">5</span><span>The start check cannot see a robot put on the wrong spot</span></li>\n      <li><span class="num">6</span><span>The drive\'s default command runs between steps: keep the joystick default in teleop</span></li>\n    </ul></div>',
        'speak': "Takeaways. Autonomous code is an at Autonomous op mode: the constructor runs at selection, start once at enable, then periodic, end and close. Build and schedule the routine in start, and cancel it in end. A routine scheduled in an op mode is canceled when another op mode is selected, but disabling alone does not cancel a routine that is only waiting. Selecting a routine sets its start pose, before the first enable only. The drive team places the robot, and start compares the pose with the expected start before moving. The start check cannot see a robot that was put on the wrong spot. And the drive's default command runs between steps, so keep the joystick default in teleop.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>\n      <li><span class="num">1</span><span>Your robot project, in simulation (Lesson 31.3); do not commit these changes</span></li>\n      <li><span class="num">2</span><span>1. PracticeAuto, @Autonomous(name = "Practice"): print in the constructor, start(), end() and close()</span></li>\n      <li><span class="num">3</span><span>2. Simulate Robot Code, choose Practice; note when "constructed" appears</span></li>\n      <li><span class="num">4</span><span>3. Enable, then disable; compare the printed order with the list of calls</span></li>\n      <li><span class="num">5</span><span>4. In start(), schedule a command that waits 5 seconds then prints "done waiting"; disable after 2 seconds, enable again at once</span></li>\n      <li><span class="num">6</span><span>5. Keep the command in a field, cancel it in end(), repeat step 4</span></li>\n      <li><span class="num">7</span><span>6. Delete the practice class</span></li>\n    </ul></div>',
        'speak': "The lesson page has steps to try on your own laptop, in simulation, in your robot project. They were not run in a project when the lesson was written, so tell a mentor if a name differs on your version, and do not commit these changes. One: make a class named Practice Auto, annotated as an autonomous op mode with the name Practice. Print constructed in its constructor, start in start, end in end and close in close. Two: run Simulate Robot Code, choose Practice as the autonomous op mode in the simulation's Driver Station controls, and note when constructed appears. Three: enable, then disable, and compare the order of the printed lines with the list of framework calls, including whether constructed appears again after close. Four: in start, schedule a command with no requirements that waits five seconds and then prints done waiting. The exact line is on the lesson page. Disable after two seconds, enable again at once, and watch what prints. Five: keep the command in a field, cancel it in end, and repeat step four. Six: delete the practice class when you are done.",
    },
]
