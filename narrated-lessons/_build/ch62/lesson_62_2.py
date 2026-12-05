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


SPOTS = """// Inside FieldConstants.Blue: made-up spots for this chapter
public static final class Auto
{
    public static final Pose2d SCORE = new Pose2d(4.5, 1.0, Rotation2d.ZERO);
    public static final Pose2d LEAVE = new Pose2d(4.0, 0.0, Rotation2d.fromDegrees(180.0));
}"""

DRIVE_A = """public Command autoDriveCommand(Pose2d blueGoal)
{
    DriveToPose controller = new DriveToPose();

    return run(coroutine -> {
        Pose2d goal = AllianceFlip.apply(blueGoal);           // the alliance, asked now
        Logger.recordOutput("Auto/Goal", goal);
        controller.reset(getPose(), goal, getChassisVelocities().toFieldRelative(getPose().getRotation()));"""

DRIVE_B = """        int loopsAtGoal = 0;
        while (loopsAtGoal < 10)
        {
            Pose2d pose = getPose();
            runVelocity(controller.calculate(pose, goal));
            loopsAtGoal = controller.atGoal(pose, goal) ? loopsAtGoal + 1 : 0;
            coroutine.yield();
        }
    })
    .whenExited(() -> runVelocity(new ChassisVelocities()))
    .named("Auto Drive");
}"""

IS_AT = """public boolean isAt(Pose2d blueGoal)
{
    return arrival.atGoal(getPose(), AllianceFlip.apply(blueGoal));   // arrival is a DriveToPose field
}"""

SCORE = """public static Command score(Flywheel flywheel)
{
    Command feedWindow = Command.noRequirements(coroutine -> {
        coroutine.waitUntil(() -> flywheel.getState() == Flywheel.State.FEEDING);
        coroutine.wait(Seconds.of(0.5));
    }).named("Feed Window");

    return Command.race(flywheel.shootCommand(3000.0), feedWindow).named("Score");
}"""

SPIN = """Command driveAndSpinUp = Command.parallel(drive.autoDriveCommand(FieldConstants.Blue.Auto.SCORE))
    .optional(flywheel.spinUpCommand(3000.0))
    .named("Drive And Spin Up");"""

ROUTINE_A = """public static Command scoreThenPickup(Drive drive, Flywheel flywheel)
{
    return Command.noRequirements(coroutine -> {
        // 1. Drive to the scoring spot
        coroutine.await(drive.autoDriveCommand(FieldConstants.Blue.Auto.SCORE).withTimeout(Seconds.of(3.0)));
        if (!drive.isAt(FieldConstants.Blue.Auto.SCORE))
        {
            Logger.recordOutput("Auto/Result", "never reached the scoring spot");
            return;                                          // do not shoot from the wrong place
        }"""

ROUTINE_B = """        // 2. Score. If the shot never gets ready, give up on it and go on
        coroutine.await(score(flywheel).withTimeout(Seconds.of(4.0)));

        // 3. Drive to the pickup
        coroutine.await(drive.autoDriveCommand(FieldConstants.Blue.PICKUP).withTimeout(Seconds.of(4.5)));
    }).named("Score Then Pickup");
}"""

REUSE = """public static Command leave(Drive drive)
{
    return drive.autoDriveCommand(FieldConstants.Blue.Auto.LEAVE).withTimeout(Seconds.of(3.5));
}

public static Command doNothing()
{
    return Command.noRequirements(coroutine -> {}).named("Do Nothing");
}"""

BEATS = [
    {"screen": _title("Building Routines", "Small commands that end, joined together"),
     "speak": "Lesson thirty-seven point three showed the method: write the routine as sentences, turn each sentence into a small command that ends on a sensor or a time, and join them. This lesson does it with the commands of the last chapters: drive to pose, from lesson sixty-one point three, and the flywheel, from lesson fifty-five point three."},
    {"screen": _bul("The Routine, in Sentences", ["1. Drive from the middle start to the scoring spot", "2. Shoot", "3. Drive to the pickup spot"]),
     "speak": "The routine, in sentences. One: drive from the middle start to the scoring spot. Two: shoot. Three: drive to the pickup spot."},
    {"screen": _bul("The Road Ahead", ["The spots", "A drive step for autonomous", "A scoring step", "The ways to join commands", "The routine, and what to do when a step fails", "Reuse"]),
     "speak": "Here is the plan. The spots. A drive step for autonomous. A scoring step. The ways to join commands. The routine, and what to do when a step fails. And reuse."},
    {"screen": _code("The Spots", SPOTS),
     "speak": "The field of lesson forty-six point one has no scoring spot for the robot to stand on, so this chapter adds two spots, made up like the rest. They go inside the blue field constants, written for blue as in lesson forty-six point three. Score is at x four point five, y one, facing zero degrees. Leave is at x four, y zero, facing one hundred eighty degrees. Score faces the target at x six, y one, which is straight ahead of it. Leave is three meters straight out from the middle start."},
    {"screen": _bul("Why Not the Driver Assist", ["Lesson 61.4's driveToPoseCommand is a driver assist", "Its gates refuse a goal more than 3 m away and a pose with no recent vision", "It listens to the driver's sticks", "Middle start to the pickup is 3.54 m: the assist would refuse", "Autonomous gets its own command around the same DriveToPose math"]),
     "speak": "The drive step. Lesson sixty-one point four's drive to pose command is a driver assist. Its gates refuse a goal more than three meters away and a pose with no recent vision, and it listens to the driver's sticks. In autonomous those rules get in the way: from the middle start to the pickup is three point five four meters, so the assist would refuse. Autonomous gets its own command around the same drive to pose math."},
    {"screen": _code("The Autonomous Drive Command (1)", DRIVE_A),
     "speak": "This code is text only. Auto drive command takes a goal written for blue, and makes a drive to pose controller. Inside run, it first flips the goal for the alliance, asked now, when the command runs. It logs the goal under Auto slash Goal. Then it resets the controller with the current pose, the goal, and the current chassis velocities converted to field-relative."},
    {"screen": _code("The Autonomous Drive Command (2)", DRIVE_B),
     "speak": "Then it counts the loops at the goal, starting from zero. While that count is under ten, it reads the pose, drives with the velocity the controller calculates, and adds one to the count if the pose is at the goal, or sets it back to zero if not. Then it yields. So the command ends after ten loops in a row at the goal. When it exits, it stops the drive. Its name is Auto Drive."},
    {"screen": _code("Asking Whether the Robot Is There", IS_AT),
     "speak": "A second method, is at, takes a blue goal and asks whether the current pose is at that goal, after the alliance flip. Here arrival is a drive to pose field. These keep the habits that matter: flip when the command starts, and stop in when exited however it ends. Remember lesson sixty-one point four's limit: it drives in a straight line and avoids nothing. Choose spots so each line is clear."},
    {"screen": _code("A Scoring Step", SCORE),
     "speak": "The shoot command from lesson fifty-five point three runs until something ends it, and a step needs an end. Score runs the shot next to a small feed window. The feed window is a command with no requirements. It waits until the flywheel's state is feeding, then waits zero point five seconds. Score returns a race between the shoot command, at three thousand, and the feed window, so it ends half a second after the flywheel first reports feeding."},
    {"screen": _bul("What Moves the Feeder", ["The trigger of Lesson 55.3: flywheel.feedAllowed.whileTrue(feeder.feedCommand())", "Bound for the whole robot, so it works in autonomous too", "The code cannot tell whether a game piece really left", "It only knows the flywheel was ready for half a second"]),
     "speak": "The feeder itself is moved by the trigger of lesson fifty-five point three: while the flywheel's feed allowed trigger is true, the feeder runs its feed command. It was bound for the whole robot, so it works in autonomous too. The code cannot tell whether a game piece really left. It only knows the flywheel was ready for half a second."},
    {"screen": _bul("The Ways to Join Commands (Lesson 37.2)", ["One after another: Command.sequence(a, b); ends when the last one ends", "Wait for all: Command.parallel(a, b); ends when all have ended", "First wins: Command.race(a, b); any one ends, the rest are canceled", "Deadline: Command.parallel(a).optional(b); a ends, and b is canceled", "A time limit: a.withTimeout(Seconds.of(2.0)); a ends or the time passes"]),
     "speak": "Lesson thirty-seven point two covered compositions. In version three form: for one after another, use command sequence, which ends when the last one ends. To run together and wait for all, use command parallel, which ends when all have ended. To run together where the first one wins, use command race, which ends when any one ends, and the rest are canceled. For a deadline, use parallel with a, then optional b: it ends when a ends, and b is canceled. And for a time limit, add with timeout, for example two seconds, so it ends when the command ends or the time passes. The join commands also take a name, with named."},
    {"screen": _bul("Mechanisms in a Group", ["Commands that run together must not need the same mechanism", "Building such a group throws an IllegalArgumentException", "A sequence or parallel group claims every mechanism of its members for its whole length", "So their default commands wait"]),
     "speak": "Commands that run together must not need the same mechanism: building such a group throws an illegal argument exception. A sequence or parallel group claims every mechanism of its members for its whole length, so their default commands wait."},
    {"screen": _code("A Deadline: Spin Up on the Way", SPIN),
     "speak": "A deadline is how you do two things at once, such as spinning the flywheel up on the way. Drive and spin up is a parallel group with the drive to the scoring spot, with the flywheel's spin up command at three thousand as optional, named Drive And Spin Up. The drive decides when the step ends. The wheel is already turning when the shot starts, so it should be ready sooner. How much sooner depends on your flywheel and was not measured here."},
    {"screen": _code("The Routine (1)", ROUTINE_A),
     "speak": "Now the routine. The body awaits each step, as in lesson thirty-seven point three, so each mechanism is claimed only while its step runs. Score then pickup takes the drive and the flywheel and returns a command with no requirements. Step one awaits the drive to the scoring spot, with a three second timeout. Then, if the drive is not at the scoring spot, it logs never reached the scoring spot under Auto slash Result, and returns. Do not shoot from the wrong place."},
    {"screen": _code("The Routine (2)", ROUTINE_B),
     "speak": "Step two awaits the score step, with a four second timeout. If the shot never gets ready, give up on it and go on. Step three awaits the drive to the pickup, with a four point five second timeout. The command is named Score Then Pickup."},
    {"screen": _bul("await Does Not Say How a Step Ended", ["A command with withTimeout returns normally whether it arrived or ran out of time", "On the real scheduler, await reported success after a timeout", "So look at the world after each step that matters: isAt, a sensor, a state", "Decide on purpose (Lesson 37.3)"]),
     "speak": "What to do when a step fails. Await does not tell you how a step ended. A command with a timeout returns normally whether it arrived or ran out of time: in a test on the real scheduler, await reported success after a timeout. So look at the world after each step that matters, with is at, a sensor or a state, and decide on purpose, as in lesson thirty-seven point three."},
    {"screen": _bul("The Decisions in This Routine", ["Drive to the scoring spot fails: stop the routine; a shot from the wrong place misses, and the next line is unplanned", "Score fails: carry on; driving to the pickup is harmless without the shot", "Drive to the pickup fails: nothing more to do; the routine ends and the drive stops"]),
     "speak": "The decisions here. If the drive to the scoring spot fails, stop the routine, because a shot from the wrong place misses, and the next line is unplanned. If the score step fails, carry on, because driving to the pickup is harmless without the shot. And if the drive to the pickup fails, there is nothing more to do: the routine ends and the drive stops."},
    {"screen": _bul("Run on the Real Scheduler", ["Fake clock, made-up drivetrain, blue alliance, stand-in flywheel ready 2.1 s after it starts", "Everything works: scoring spot 2.22 s, shot ends 4.82 s, routine ends 8.16 s at the pickup", "Flywheel never ready: scoring spot 2.22 s, shot ends 6.22 s (timeout), routine ends 9.56 s at the pickup", "Drive stuck: scoring spot never, no shot, routine ends at 3.00 s, stopped"]),
     "speak": "This routine was run on the real scheduler with a fake clock, a made-up drivetrain, a stand-in flywheel that becomes ready two point one seconds after it starts, and a blue alliance. When everything works, the robot reaches the scoring spot at two point two two seconds, the shot ends at four point eight two, and the routine ends at eight point one six seconds, at the pickup. When the flywheel never gets ready, it reaches the scoring spot at two point two two, the shot times out at six point two two, and the routine ends at nine point five six seconds, at the pickup. When the drive is stuck, the robot never reaches the spot, there is no shot, and the routine ends at three seconds, stopped."},
    {"screen": _code("Reuse", REUSE),
     "speak": "Each step is a method, so another routine is a short one. Keep routines as static methods in Autos, as in lesson twenty-five point seven, and let them share the steps. Leave drives to the leave spot with a three point five second timeout. Do nothing is a command with no requirements and an empty body, named Do Nothing."},
    {"screen": _bul("Sharing Steps", ["A fix to score or autoDriveCommand reaches every routine at once", "A routine can also await another routine", "It cannot learn whether that one gave up", "So check the same facts again afterward"]),
     "speak": "A fix to score or to auto drive command reaches every routine at once. A routine can also await another routine. It cannot learn whether that one gave up, so check the same facts again afterward."},
    {"screen": _bul("Common Pitfalls (1)", ["Using the driver assist in autonomous: its gates can refuse a step, and it returns quietly", "No timeout on a step: a stuck wheel or jammed wrist holds the routine", "Assuming a timed-out step succeeded: check the pose or the state", "Awaiting shootCommand on its own: it never ends"]),
     "speak": "Pitfalls. Using the driver assist in autonomous: its distance and vision gates can refuse a step, and it returns quietly. No timeout on a step: a stuck wheel or a jammed wrist holds the routine for the rest of the period. Assuming a timed-out step succeeded: await returns either way, so check the pose or the state. And awaiting the shoot command on its own: it never ends, so give it a feed window or a timeout."},
    {"screen": _bul("Common Pitfalls (2)", ["Two commands for one mechanism in a group: building the group throws", "A sequence that holds every mechanism for the whole routine: await the steps instead", "Writing spots for red: write them for blue and flip inside the command"]),
     "speak": "More pitfalls. Two commands for one mechanism in a group: building the group throws. A sequence that holds every mechanism for the whole routine: await the steps if the others should keep their default commands. And writing spots for red: write them for blue and flip inside the command."},
    {"screen": _bul("Key Takeaways", ["A routine is small commands joined together: drive steps, a scoring step, decisions between them", "Autonomous gets its own drive command, no assist gates; flip inside the body, stop in whenExited", "sequence, parallel, race and parallel(...).optional(...) join commands; withTimeout limits one", "await does not say whether a step timed out: check the robot, then stop, skip or carry on", "Keep steps and routines as static methods so several autos share them"]),
     "speak": "Takeaways. A routine is small commands joined together: autonomous drive steps, a scoring step and decisions between them. Give autonomous its own drive command, without the driver assist's gates, flipping inside the body and stopping in when exited. Sequence, parallel, race and parallel with optional join commands, and with timeout limits one. Await does not say whether a step timed out, so check the robot and decide: stop, skip or carry on. And keep steps and routines as static methods so several autos share them."},
    {"screen": _bul("Try It Yourself (1)", ["Your laptop, in simulation (Lesson 31.3); do not commit these changes", "1. Add the two spots to FieldConstants, and autoDriveCommand and isAt to your simulated Drive (needs DriveToPose, Lesson 61.3)", "2. Add leave and doNothing to an Autos class; schedule leave from the practice opmode of Lesson 62.1", "3. Simulate Robot Code, enable autonomous, watch the 2D Field tab: 3 m from the middle start, then stop"]),
     "speak": "The lesson page has steps to try on your own laptop, in simulation. They were not run in a project when the lesson was written, though the routine's logic was run on the real scheduler with stand-ins. So tell a mentor if a name differs on your version, and do not commit these changes. One: add the two spots to your field constants, and add auto drive command and is at to your simulated Drive, which needs the drive to pose class from lesson sixty-one point three. Two: add leave and do nothing to an Autos class, and schedule leave from the practice op mode of lesson sixty-two point one. Three: run Simulate Robot Code, enable autonomous and watch the two D Field tab. The robot should drive three meters from the middle start and stop."},
    {"screen": _bul("Try It Yourself (2)", ["4. Change the timeout in leave to 1.0 s; restart the simulation and run: the robot stops part way", "5. A routine that drives to SCORE, checks isAt and prints the result: try a 3.0 s and then a 0.5 s timeout", "6. Undo with git restore (Lesson 30.4)"]),
     "speak": "Four: change the timeout in leave to one second and run again, restarting the simulation first. The robot should stop part way. Five: write a routine that drives to the scoring spot, checks is at, and prints which way the check went. Run it with the three second timeout and then with a zero point five second timeout. Six: undo your changes with git restore, from lesson thirty point four."},
]
