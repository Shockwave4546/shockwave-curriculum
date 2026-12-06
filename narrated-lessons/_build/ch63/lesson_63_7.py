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



MULTI = """autoFactory.addRoutine(this, "Leave", routine ->
{
    var leave = routine.trajectory("Leave");
    leave.getInitialPose().ifPresent(this::startAt);
    routine.active().onTrue(leave.cmd().withAutomaticName());
});

autoFactory.addRoutine(this, "Score And Leave", routine ->
{
    var score = routine.trajectory("ScoreAndLeave");
    score.getInitialPose().ifPresent(this::startAt);
    routine.active().onTrue(score.cmd().withAutomaticName());
});

publishOpModes();   // once, after all of them"""
MULTI_A, MULTI_B = _cut(MULTI, 7)

TWO = """autoFactory.addRoutine(this, "Two Paths", routine ->
{
    var first = routine.trajectory("ToScore");
    var second = routine.trajectory("ToPickup");

    first.getInitialPose().ifPresent(this::startAt);
    routine.active().onTrue(first.cmd().withAutomaticName());
    first.chain(second);
});"""

SEQ = """routine.active().onTrue(
    Command.noRequirements(co ->
    {
        co.await(first.cmd());
        co.await(scoreCommand().withTimeout(Seconds.of(3.0)));
        co.await(second.cmd());
        drive.stop();
    }).named("Two Paths"));"""

ENDS = """first.getFinalPose().ifPresent(end -> Logger.recordOutput("Auto/FirstEnd", end));
second.getInitialPose().ifPresent(start -> Logger.recordOutput("Auto/SecondStart", start));"""

EVENT = """var pickup = routine.trajectory("ToPickup");
pickup.atTime("intake").onTrue(intakeCommand());"""

BEATS = [
    {
        'screen': _title("More Than One Path", "Several routines, several paths, events, and a note on tools"),
        'speak': "One path with one routine is where you start. A real autonomous period has several routines to choose from, and some routines need more than one path. This lesson covers both: many routines on the Driver Station, one routine with several paths, and the events that start a mechanism along the way. It ends with a pointer to vision, and a note on what happens if the team changes tools. Names and numbers are examples. The code is text only: it uses your own robot classes and Choreo Lib, which is not on the course's code checker.",
    },
    {
        'screen': _bul("The Road Ahead", ["Several routines, several opmodes", "One routine, several paths", "Events: doing something while driving", "Choosing between routines", "A pointer to vision correction", "Choreo is the current tool"]),
        'speak': "Here is the plan. Several routines, several op modes. One routine, several paths. Events: doing something while driving. Choosing between routines. A pointer to vision correction. And Choreo is the current tool.",
    },
    {
        'screen': _bul("Several Routines, Several Opmodes", [
            "Each routine is its own autonomous opmode (Lessons 62.1 and 62.3)",
            "With ChoreoLib you register one per call to addRoutine, each with a unique name",
        ]),
        'speak': "Each routine is its own autonomous op mode, from lessons sixty-two point one and sixty-two point three. With Choreo Lib you register one per call to add routine, each with a unique name.",
    },
    {
        'screen': _code("Two Routines (1)", MULTI_A),
        'speak': "The first routine is named Leave. In its body, leave is the trajectory named Leave. The leave trajectory's initial pose, if present, calls this double colon start at. And the routine's active trigger on true starts the leave command with an automatic name.",
    },
    {
        'screen': _code("Two Routines (2)", MULTI_B),
        'speak': "The second routine is named Score And Leave. Its score variable is the trajectory named Score And Leave, with no spaces. It sets the start pose the same way, and starts the score command on active. Then, once, after all of them, the code calls publish op modes.",
    },
    {
        'screen': _bul("Each Routine Sets Its Own Start", [
            "startAt is Lesson 63.3's method",
            "Each routine sets the start pose of its own first path, so the drive team must place the robot where that routine starts",
            "addRoutine has a second form with a group name: addRoutine(this, name, group, body); the group sorts related routines together in the Driver Station list",
            "The name must be unique among autonomous opmodes, so a routine for a different start spot needs a different name",
        ]),
        'speak': "Start at is lesson sixty-three point three's method. Each routine sets the start pose of its own first path, so the drive team must place the robot where that routine starts. Add routine has a second form with a group name: add routine, this, name, group, body. The group sorts related routines together in the Driver Station list. The name must be unique among autonomous op modes, so a routine for a different start spot needs a different name.",
    },
    {
        'screen': _bul("Only Registered Paths Appear", [
            "Only a path that has a routine registered appears (Lesson 63.5)",
            "A teammate who adds a path in Choreo and forgets the routine will not find it in the list",
            "The test project has a small script that lists the paths with no routine and writes a standard one for each",
            "Writing your own check, even by hand, is a good habit: list the .traj files and list the opmode names, and compare",
        ]),
        'speak': "Only a path that has a routine registered appears, as lesson sixty-three point five showed. A teammate who adds a path in Choreo and forgets the routine will not find it in the list. The test project has a small script that lists the paths with no routine and writes a standard one for each. Writing your own check, even by hand, is a good habit: list the traj files and list the op mode names, and compare.",
    },
    {
        'screen': _bul("Two Cautions from Lesson 62.3", [
            "Name each opmode for what the robot does, because the name is all the drive team sees",
            "Decide as a team which one is the safe fallback, and test it as carefully as the others",
        ]),
        'speak': "Two cautions from lesson sixty-two point three still apply. Name each op mode for what the robot does, because the name is all the drive team sees. And decide as a team which one is the safe fallback, and test it as carefully as the others.",
    },
    {
        'screen': _bul("One Routine, Several Paths", [
            "A routine can follow a path, run a mechanism, then follow another path",
            "Each routine.trajectory(\"...\") gives one AutoTrajectory, and a trajectory has triggers that say what it is doing",
            "active(): the path is being followed",
            "done(): the path has just finished",
            "doneDelayed(seconds): the given time after it finished",
            "atTime(\"name\"): the robot reaches an event marker with that name",
        ]),
        'speak': "A routine can follow a path, run a mechanism, then follow another path. Each routine dot trajectory gives one Auto Trajectory, and a trajectory has triggers that say what it is doing. Active is true while the path is being followed. Done is true when the path has just finished. Done delayed, with seconds, is true the given time after it finished. And at time, with a name, is true when the robot reaches an event marker with that name.",
    },
    {
        'screen': _bul("Chain", [
            "The shortest way to run two paths in a row is chain",
            "ChoreoLib defines it as a shorthand for done().onTrue(other.cmd())",
        ]),
        'speak': "The shortest way to run two paths in a row is chain, which Choreo Lib defines as a shorthand for done, on true, other command.",
    },
    {
        'screen': _code("Two Paths with chain", TWO),
        'speak': "A routine named Two Paths has first, the trajectory To Score, and second, the trajectory To Pickup. The first trajectory's initial pose, if present, calls start at. The routine's active trigger on true starts the first command with an automatic name. And first dot chain, second, runs the second path after the first.",
    },
    {
        'screen': _bul("A Step Between the Paths", [
            "When you need a step between the paths, such as waiting for a mechanism, write the sequence as a command instead of a chain",
        ]),
        'speak': "When you need a step between the paths, such as waiting for a mechanism, write the sequence as a command instead of a chain.",
    },
    {
        'screen': _code("Two Paths as a Sequence", SEQ),
        'speak': "The routine's active trigger on true starts a command with no requirements. Its body awaits the first command, then awaits the score command with a timeout of three seconds, then awaits the second command, and then calls drive stop. The command is named Two Paths.",
    },
    {
        'screen': _bul("Await and the Timeout", [
            "The await lines run one after the other (Lesson 62.2)",
            "The timeout keeps a failed step from stopping the rest forever",
        ]),
        'speak': "The await lines run one after the other, as in lesson sixty-two point two, and the timeout keeps a failed step from stopping the rest forever.",
    },
    {
        'screen': _bul("A Path That Ends Where the Next One Starts", [
            "The second path should begin where the first one ends",
            "If it does not, the robot's first move on the second path is to correct a gap, and the correction can be large and sudden",
            "The robot is not teleported to the second start: only the first path's start sets the pose",
            "Draw the paths so the last waypoint of one is the same point, with the same heading, as the first waypoint of the next",
        ]),
        'speak': "The second path should begin where the first one ends. If it does not, the robot's first move on the second path is to correct a gap, and the correction can be large and sudden. The robot is not teleported to the second start: only the first path's start sets the pose. So draw the paths so that the last waypoint of one is the same point, with the same heading, as the first waypoint of the next. You can check it from code, because a trajectory knows both ends.",
    },
    {
        'screen': _code("Logging Both Ends", ENDS),
        'speak': "The first trajectory's final pose, if present, is logged as Auto slash First End. The second trajectory's initial pose, if present, is logged as Auto slash Second Start.",
    },
    {
        'screen': _bul("Compare the Two Lines", [
            "Compare the two lines in AdvantageScope",
            "Both come back already mirrored for the alliance, so on red they will be equal if they are equal on blue",
            "The robot will not end exactly on the end point (Lesson 63.6): a path that starts a few centimeters from where the robot really is, is normal",
            "The start of the second path is a plan, and the follower closes the small gap, as it does everywhere else",
        ]),
        'speak': "Compare the two lines in Advantage Scope. Both come back already mirrored for the alliance, so on red they will be equal if they are equal on blue. Remember that the robot will not end exactly on the end point, from lesson sixty-three point six: a path that starts a few centimeters from where the robot really is, is normal. The start of the second path is a plan, and the robot's follower closes the small gap, as it does everywhere else.",
    },
    {
        'screen': _bul("Events: Doing Something While Driving", [
            "An event marker (Lesson 63.2) is a name on a point of a path",
            "In code it becomes a trigger, and a command bound to it starts when the robot gets there",
        ]),
        'speak': "An event marker, from lesson sixty-three point two, is a name on a point of a path. In code it becomes a trigger, and a command bound to it starts when the robot gets there.",
    },
    {
        'screen': _code("An Event Binding", EVENT),
        'speak': "Pickup is the trajectory To Pickup. Pickup dot at time, intake, dot on true, intake command.",
    },
    {
        'screen': _bul("Three Details About Events", [
            "The command starts when that moment in the path arrives, and the drive carries on; it does not stop the robot",
            "If the name is not found in the path file, the trigger never fires, and ChoreoLib reports the missing event; the name must match exactly",
            "If a path has the same event name twice, the trigger fires at each",
        ]),
        'speak': "The command starts when that moment in the path arrives, and the drive carries on. It does not stop the robot. Three details are in the source. If the name is not found in the path file, the trigger never fires, and Choreo Lib reports the missing event. The name must match exactly. And if a path has the same event name twice, the trigger fires at each.",
    },
    {
        'screen': _bul("The Time Detail, and bind", [
            "atTime fires on time, from the start of the path; a path that runs late fires its events at the planned time even if the robot is behind",
            "If the robot must be at a place before something starts, use a trigger on position: atPose and atTranslation, true when the robot is within a tolerance you give; both are in AutoTrajectory",
            "The factory also has bind(name, command), which attaches a command to an event name in every path created after that",
            "Use bind when the same name always does the same thing (such as intake), and atTime when it depends on the path",
        ]),
        'speak': "At time fires on time, from the start of the path. A path that runs late, because the robot trails the plan, fires its events at the planned time even if the robot is behind. If the robot must be at a place before something starts, use a trigger on position instead: Choreo Lib has at pose and at translation, which are true when the robot is within a tolerance you give. Both are in Auto Trajectory. The factory also has bind, with a name and a command, which attaches a command to an event name in every path created after that. It is handy for a name used everywhere, such as intake. Use it when the same name always does the same thing, and at time when it depends on the path.",
    },
    {
        'screen': _bul("A Marker Says When", [
            "Where a mechanism needs a pose or a state before something else begins, say so in code, not in the Choreo file",
            "A marker says when; your commands decide whether it is safe",
        ]),
        'speak': "Where a mechanism needs a pose or a state before something else begins, say so in code, not in the Choreo file. A marker says when. Your commands decide whether it is safe.",
    },
    {
        'screen': _bul("Choosing Between Routines (1)", [
            "The Driver Station's opmode list is the chooser (Lesson 62.3), so the drive team picks one routine before the match",
            "The choice also sets the start pose, at selection (Lesson 63.3); selecting the wrong routine puts the robot's idea of its pose in the wrong spot",
            "The alliance must be known before the routine starts (Lesson 63.3); in a match, the Driver Station knows; in simulation, set it yourself",
        ]),
        'speak': "The Driver Station's op mode list is the chooser, from lesson sixty-two point three, so the drive team picks one routine before the match. A few points are specific to paths. The choice also sets the start pose, at selection, from lesson sixty-three point three. Selecting the wrong routine puts the robot's idea of its pose in the wrong spot. The alliance must be known before the routine starts. In a match, the Driver Station knows. In simulation, set it yourself.",
    },
    {
        'screen': _bul("Choosing Between Routines (2)", [
            "Select it again after changing the alliance, so the start pose is set again from the mirrored path",
            "Log which routine is running and where it thinks it starts (Lesson 62.4), so a failure can be explained from the log",
            "A variation inside a routine, such as what to do after scoring, can use a chooser (Lesson 62.3) that the routine reads when it starts; do not make a new path file for every combination if one chooser will do",
        ]),
        'speak': "Select it again after changing the alliance, so the start pose is set again from the mirrored path. Log which routine is running and where it thinks it starts, from lesson sixty-two point four, so a failure can be explained from the log. And a variation inside a routine, such as what to do after scoring, can use a chooser, from lesson sixty-two point three, that the routine reads when it starts. Do not make a new path file for every combination if one chooser will do.",
    },
    {
        'screen': _bul("A Pointer to Vision Correction", [
            "All of this assumes the pose estimate is good; on the carpet it drifts (Lesson 58.4), the main thing simulation cannot show (Lesson 63.6)",
            "The fix is the camera: the pose estimator takes AprilTag measurements as a second sensor (Lesson 60.3), weighted by how much to trust them (Lesson 60.4)",
            "The path follower needs no special code for this: it already follows the estimate, so a better estimate gives a better path",
        ]),
        'speak': "All of this assumes the pose estimate is good. On the carpet it drifts, from lesson fifty-eight point four, and lesson sixty-three point six listed that as the main thing simulation cannot show. The fix is the camera: the pose estimator takes April Tag measurements as a second sensor, from lesson sixty point three, weighted by how much to trust them, from lesson sixty point four. The path follower needs no special code for this. It already follows the estimate, so a better estimate gives a better path.",
    },
    {
        'screen': _bul("A Sudden Correction", [
            "A vision measurement can move the estimate suddenly, and the follower will turn that sudden gap into a sudden correction",
            "Watch for it in AdvantageScope when you test with the camera on",
            "Read Lesson 60.4 again if a path jerks when a tag comes into view",
        ]),
        'speak': "One consequence is worth knowing now. A vision measurement can move the estimate suddenly, and the follower will turn that sudden gap into a sudden correction. Watch for it in Advantage Scope when you test with the camera on, and read lesson sixty point four again if a path jerks when a tag comes into view.",
    },
    {
        'screen': _bul("Choreo Is the Current Tool", [
            "The team uses Choreo for paths now: a decision about today's tool, not a rule",
            "The code is written against ChoreoLib's Commands v3 build, not yet published when the lessons were written; its names are rechecked when it is",
            "If the team adds another way to make paths, the course will add a chapter or a section; if the team switches fully, it will rewrite these chapters",
            "What should survive any change is the method: plan the motion, wrap it in a routine, run it in simulation, compare plan with actual, change one thing at a time, and test on the field",
        ]),
        'speak': "The team uses Choreo for paths now. That is a decision about today's tool, not a rule. The code in this chapter is written against Choreo Lib's Commands version three build, which was not yet published when these lessons were written, and its names are rechecked when it is. If the team adds another way to make paths, this course will add a chapter or a section. If the team switches fully, the course will rewrite these chapters. What should survive any change is the method: plan the motion, wrap it in a routine, run it in simulation, compare plan with actual, change one thing at a time, and test on the field.",
    },
    {
        'screen': _bul("Common Pitfalls (1)", [
            "A routine with no publishOpModes(): it is registered but not shown",
            "Two opmodes with the same name: names must be unique among autonomous opmodes",
            "A second path that does not start where the first ended: the robot lurches at the join",
            "Expecting the second path to reset the pose: only the first path's start sets it",
            "Event names that do not match: the marker's name and the code's name must be the same",
        ]),
        'speak': "Pitfalls. A routine with no publish op modes: it is registered but not shown. Two op modes with the same name: names must be unique among autonomous op modes. A second path that does not start where the first ended: the robot lurches at the join. Expecting the second path to reset the pose: only the first path's start sets it. And event names that do not match: the marker's name and the code's name must be the same.",
    },
    {
        'screen': _bul("Common Pitfalls (2)", [
            "Using atTime when position matters: time-based events fire on schedule even if the robot is late",
            "No step or timeout between paths: if the mechanism fails, the routine waits forever, or drives on without it",
            "Choosing a routine for the wrong start spot: the pose is set to that routine's start",
            "Treating Choreo as permanent: it is today's tool",
        ]),
        'speak': "More pitfalls. Using at time when position matters: time based events fire on schedule even if the robot is late. No step or timeout between paths: if the mechanism fails, the routine waits forever, or drives on without it. Choosing a routine for the wrong start spot: the pose is set to that routine's start. And treating Choreo as permanent: it is today's tool.",
    },
    {
        'screen': _bul("Key Takeaways", [
            "Each routine is its own autonomous opmode, with a unique name, registered with addRoutine, shown by publishOpModes()",
            "Several paths in one routine: chain for back to back, or a sequence command with a step and a timeout in between",
            "A path should end where the next begins; log both ends and compare",
            "An event marker is a name; atTime(\"name\") starts a command at that moment, atPose or atTranslation when position matters",
            "Selecting a routine sets its start pose and needs a known alliance; select again after changing the alliance",
            "Vision improves the estimate the follower already uses; it needs no special path code, but a sudden correction can show up as a jerk",
            "Choreo is the team's current tool; the course will add or rewrite chapters if that changes",
        ]),
        'speak': "Takeaways. Each routine is its own autonomous op mode, with a unique name, registered with add routine, and shown by publish op modes. For several paths in one routine, use chain for back to back, or a sequence command with a step and a timeout in between. A path should end where the next begins, so log both ends and compare. An event marker is a name. At time, with the name, starts a command at that moment, and at pose or at translation when position matters. Selecting a routine sets its start pose and needs a known alliance, so select again after changing the alliance. Vision improves the estimate the follower already uses. It needs no special path code, but a sudden correction can show up as a jerk. And Choreo is the team's current tool. The course will add or rewrite chapters if that changes.",
    },
    {
        'screen': _bul("Try It Yourself", [
            "Your laptop, your robot project, in simulation (Lesson 31.3), with a mentor who has ChoreoLib in the project; do not commit these changes",
            "1. Make a second simple path in Choreo that starts at the end point of your Practice path, with the same position and heading",
            "2. Register a routine that follows the first path and then the second with chain; run it with an alliance set",
            "3. Log getFinalPose() of the first and getInitialPose() of the second and view both in AdvantageScope; how far apart are they?",
            "4. Replace chain with the sequence version and a 1 second wait between the paths; what did the robot do during the wait?",
            "5. Add an event marker named intake near the middle of the second path and bind a command that prints a message with atTime(\"intake\"); misspell the name once and see what ChoreoLib reports",
            "6. Register a third routine under a new name; check both appear in the list; select each and note the start pose",
            "7. Write one paragraph on which routine your team should use as its safe fallback and why; bring it to a mentor",
            "8. Delete your practice routines and paths when you are done",
        ]),
        'speak': "The lesson page has steps to try on your laptop, in your robot project, in simulation, with a mentor who has Choreo Lib in the project. They were not run when the lesson was written, so tell a mentor if a name differs. Do not commit these changes. One: make a second simple path in Choreo that starts at the end point of your Practice path. Give the last waypoint of the first path and the first waypoint of the second the same position and heading. Two: register a routine that follows the first path and then the second with chain. Run it in simulation with an alliance set. Three: log get final pose of the first and get initial pose of the second, and view both in Advantage Scope. How far apart are they? Four: replace chain with the sequence version and put a one second wait between the paths. What did the robot do during the wait? Five: add an event marker named intake near the middle of the second path and bind a command that only prints a message with at time, intake. When does the message print? Misspell the name once and see what Choreo Lib reports. Six: register a third routine under a new name and check both appear in the Driver Station list. Select each and note the start pose. Seven: write down, in one paragraph, which routine your team should use as its safe fallback and why. Bring it to a mentor. Eight: delete your practice routines and paths when you are done.",
    },
]
