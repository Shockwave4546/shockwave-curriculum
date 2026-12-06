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



LOGGER = """// Text only: ChoreoLib is not on the course's checker.
autoFactory = new AutoFactory(
    drive::getPose, drive::resetPose, drive::followTrajectory, true, drive,
    (trajectory, starting) ->
    {
        if (starting)
        {
            Logger.recordOutput("Auto/PlannedPath", trajectory.getPoses());
        }
    });"""

TARGET = """public void followTrajectory(SwerveSample sample)
{
    Logger.recordOutput("Auto/TargetPose", sample.getPose());
    // ... the follower from Lesson 63.3 ...
}"""

BEATS = [
    {
        'screen': _title("Testing in Simulation", "Run the path on a laptop and compare the plan with what happened"),
        'speak': "A path that has never moved a robot is a guess. The op mode from lesson sixty-three point three can run on your laptop with no robot at all, and the simulation will follow the path and show you where the robot goes. This lesson runs it, sets what the simulated Driver Station needs, and uses Advantage Scope to put the plan, what Choreo drew, next to the actual, what the robot did. The team uses Choreo for paths now, and the tools may change. The habit of comparing a plan to what happened does not.",
    },
    {
        'screen': _bul("The Road Ahead", ["One switch between simulation and the robot", "Running it", "Logging the plan", "Looking at it in AdvantageScope", "Reading what the robot did", "What simulation cannot tell you"]),
        'speak': "Here is the plan. One switch between simulation and the robot. Running it. Logging the plan. Looking at it in Advantage Scope. Reading what the robot did. And what simulation cannot tell you.",
    },
    {
        'screen': _bul("One Switch Between Simulation and the Robot", [
            "Your code picks simulated or real hardware in one place: the IO layer (Lessons 57.1 and 47.2)",
            "Everything above it is identical: the Drive subsystem, the pose estimator, the AutoFactory and the routine",
            "So a path that works in simulation is a good sign for the robot, though not proof",
        ]),
        'speak': "Your code picks simulated or real hardware in one place: the IO layer, from lessons fifty-seven point one and forty-seven point two. Everything above it is identical, including the Drive subsystem, the pose estimator, the Auto Factory and the routine. That is why a path that works in simulation is a good sign for the robot, though not proof. See the end of this lesson.",
    },
    {
        'screen': _bul("Running It (1)", [
            "1. Start the simulation as in Lesson 31.3 (WPILib: Simulate Robot Code); the simulation window opens, with its own Driver Station window",
            "2. Set the alliance: ChoreoLib will not start a routine while the alliance is unknown, because it mirrors the path for red and does not know which way to go",
            "The simulated Driver Station starts with no alliance: choose one of the alliance stations in its window, or have your robot code set one in simulation; choose blue for a path drawn on the blue side",
        ]),
        'speak': "Running it. One: start the simulation as in lesson thirty-one point three, WPILib, Simulate Robot Code. The simulation window opens, with its own Driver Station window. Two: set the alliance. Choreo Lib will not start a routine while the alliance is unknown, because it mirrors the path for red and does not know which way to go. The simulated Driver Station starts with no alliance, so choose one of the alliance stations in its window, or have your robot code set one in simulation. Choose blue for a path drawn on the blue side.",
    },
    {
        'screen': _bul("Running It (2)", [
            "3. Choose the autonomous opmode for your path in the Driver Station's list; only a path that has a routine registered (Lesson 63.3) appears there",
            "Choosing it sets the start pose (Lessons 58.3 and 62.1), so the robot should jump to the path's first point",
            "4. Enable: the robot follows the path and stops at the end",
        ]),
        'speak': "Three: choose the autonomous op mode for your path in the Driver Station's list. Only a path that has a routine registered, from lesson sixty-three point three, appears there. Choosing it sets the start pose, from lessons fifty-eight point three and sixty-two point one, so the robot should jump to the path's first point. Four: enable. The robot follows the path and stops at the end.",
    },
    {
        'screen': _bul("Running It (3)", [
            "5. To run again, choose the opmode again: the robot is disabled, so select it (or pick another and come back), and the start pose is set again",
            "In the test robot, choosing the opmode again also reloads the path files, so after editing and saving a path in Choreo you do not need to restart the simulation",
            "If a Choreo change does not seem to take effect, restart once and compare",
        ]),
        'speak': "Five: to run again, choose the op mode again. The robot is disabled, so select it, or pick another and come back, and the start pose is set again. In the test robot, choosing the op mode again also reloads the path files, so after editing and saving a path in Choreo you do not need to restart the simulation. If a Choreo change does not seem to take effect, restart once and compare.",
    },
    {
        'screen': _bul("Elastic Cannot Do Steps 2 to 4", [
            "Elastic (Lesson 63.4) can show all of this, but it cannot do steps 2 to 4",
            "It has no Driver Station controls, so use the simulated Driver Station window",
        ]),
        'speak': "Elastic, from lesson sixty-three point four, can show all of this, but it cannot do steps two to four. It has no Driver Station controls, so use the simulated Driver Station window.",
    },
    {
        'screen': _bul("If Nothing Happens (1)", [
            "The opmode is not in the list: no routine registered for that path, or the code did not rebuild",
            "The robot does not move and the log says nothing: no alliance, or the robot was never enabled, or the wrong opmode is selected",
            "It moves, but starts at the wrong place: the pose was not set on selection (Lesson 63.3), or set from the wrong frame",
        ]),
        'speak': "If nothing happens when you enable, check the list in this order. You see the op mode is not in the list: the likely cause is no routine registered for that path, or the code did not rebuild. The robot does not move and the log says nothing: no alliance, or the robot was never enabled, or the wrong op mode is selected. It moves, but starts at the wrong place: the pose was not set on selection, from lesson sixty-three point three, or it was set from the wrong frame.",
    },
    {
        'screen': _bul("If Nothing Happens (2)", [
            "Fine on the first run, wrong on the second: the gyro was reset to start the path; reset the pose, never the gyro (Lessons 58.3 and 41.4)",
            "It drives the mirror image: alliance flipping applied to the wrong alliance (Lesson 46.4)",
        ]),
        'speak': "Two more rows. Fine on the first run, wrong on the second: the gyro was reset to start the path. Reset the pose, never the gyro, from lessons fifty-eight point three and forty-one point four. And it drives the mirror image: alliance flipping applied to the wrong alliance, from lesson forty-six point four.",
    },
    {
        'screen': _bul("The Second-Run Bug", [
            "In the test robot, a second run started with the robot heading turned half a circle away from where it should be",
            "A line forced the simulated gyro to a new heading and read it back before the gyro had changed: the mistake Lesson 58.3 warns about",
            "The fix: give the pose estimator the gyro's current reading and the new pose, and leave the gyro alone",
            "After the fix the second run ended in about the same place as the first",
            "In that test, the first run ended 0.22 m and 2 degrees from the end point and the second 0.18 m and 1.2 degrees; one example, not a target",
        ]),
        'speak': "The second row is worth remembering. In the test robot, a second run started with the robot heading turned half a circle away from where it should be. The cause was a line that forced the simulated gyro to a new heading and read it back before the gyro had changed. It was the mistake lesson fifty-eight point three warns about: the fix was to give the pose estimator the gyro's current reading and the new pose, and leave the gyro alone. After the fix the second run ended in about the same place as the first. In that test, the first run ended zero point two two meters and two degrees from the end point and the second zero point one eight meters and one point two degrees. Those are one example, not a target.",
    },
    {
        'screen': _bul("Logging the Plan", [
            "AdvantageScope can show what the robot did, because you log the estimated pose (Lesson 49.3)",
            "To compare, also log what the robot was supposed to do",
            "AutoFactory has a constructor that takes a trajectory logger: a function ChoreoLib calls with the trajectory when a path starts and when it finishes",
            "Log the planned poses there",
        ]),
        'speak': "Advantage Scope can show what the robot did, because you log the estimated pose, from lesson forty-nine point three. To compare, also log what the robot was supposed to do. Choreo Lib helps with the first. Its Auto Factory has a version of the constructor that takes a trajectory logger: a function Choreo Lib calls with the trajectory when a path starts and when it finishes. Log the planned poses there.",
    },
    {
        'screen': _code("The Trajectory Logger", LOGGER),
        'speak': "A comment says this is text only, because Choreo Lib is not on the course's checker. Auto factory equals new Auto Factory, with drive get pose, drive reset pose, drive follow trajectory, true, and drive, and then a lambda taking trajectory and starting. If starting, the code calls Logger record output, with the name Auto slash Planned Path and trajectory get poses.",
    },
    {
        'screen': _bul("What the Logger Records", [
            "trajectory.getPoses() returns an array of Pose2d (Lesson 33.2), one per sample",
            "Logger.recordOutput (Lesson 47.3) stores it so AdvantageScope can draw it as a line",
            "The trajectory handed to the logger is the path as drawn in Choreo",
            "On the red alliance the robot follows the mirrored copy, so the logged line is on the other side of the field from the robot; remember that when you compare a red run",
        ]),
        'speak': "Trajectory get poses returns an array of Pose two D, from lesson thirty-three point two, one per sample, and Logger record output, from lesson forty-seven point three, stores it so Advantage Scope can draw it as a line. The trajectory handed to the logger is the path as drawn in Choreo. On the red alliance the robot follows the mirrored copy, so the logged line is on the other side of the field from the robot. Remember that when you compare a red run.",
    },
    {
        'screen': _code("Logging the Target Pose", TARGET),
        'speak': "For the second half of the plan, log the pose the follower is aiming at right now. Lesson sixty-three point three's follow trajectory receives it every loop. The method takes a Swerve Sample, and calls Logger record output with Auto slash Target Pose and the sample's get pose. A comment says the follower from lesson sixty-three point three follows.",
    },
    {
        'screen': _bul("Line Versus Target", [
            "The sample is the plan at this moment in time",
            "The path's line shows where the robot should go; the target pose shows where it should be now",
        ]),
        'speak': "The sample is the plan at this moment in time. The path's line shows where the robot should go. The target pose shows where it should be now.",
    },
    {
        'screen': _bul("Looking at It in AdvantageScope", [
            "Connect to the simulation (File, then Connect to Simulator, as in Lesson 31.3)",
            "AdvantageScope reads the pose structs directly, so no extra topic is needed (an Elastic-only array is not used here)",
        ]),
        'speak': "Connect to the simulation: File, then Connect to Simulator, as in lesson thirty-one point three. Advantage Scope reads the pose structs directly, so no extra topic is needed. An Elastic only array is not used here.",
    },
    {
        'screen': _bul("On the 2D Field Tab (Lesson 49.4)", [
            "1. Drag the estimated pose into Poses; the first one becomes the robot",
            "2. Drag Auto/PlannedPath into Poses and change its type to Trajectory",
            "3. Drag Auto/TargetPose in and change it to a Ghost, in a color that is easy to tell apart from the robot",
        ]),
        'speak': "On the 2D Field tab, from lesson forty-nine point four. One: drag the estimated pose into Poses. The first one becomes the robot. Two: drag Auto slash Planned Path into Poses and change its type to Trajectory. Three: drag Auto slash Target Pose in and change it to a Ghost, in a color that is easy to tell apart from the robot.",
    },
    {
        'screen': _bul("On the 3D Field Tab", [
            "Do the same again: tabs do not share their pose lists",
            "A pose you added to the 2D tab is not on the 3D tab until you add it there",
            "The 3D tab shows the same floor positions, and is more useful when a mechanism moves with the path",
            "Press play on the timeline and watch: the robot should stay on the line, and the ghost should stay near the robot",
        ]),
        'speak': "On the 3D Field tab, do the same again. Tabs do not share their pose lists: a pose you added to the 2D tab is not on the 3D tab until you add it there. The 3D tab shows the same floor positions, and is more useful when a mechanism moves with the path. Press play on the timeline and watch. The robot should stay on the line, and the ghost should stay near the robot.",
    },
    {
        'screen': _bul("Reading What the Robot Did (1)", [
            "The robot sits on the line the whole time: the follower is tracking well",
            "The robot cuts inside a corner: the path asked for more speed or acceleration than the robot delivers there, or the position gain is low (Lesson 63.6)",
            "The robot trails behind its ghost, and the gap grows: not enough speed for the plan; the drivetrain limits in the Choreo app may be higher than the real robot's",
        ]),
        'speak': "Reading what the robot did. The robot sits on the line the whole time: the follower is tracking well. The robot cuts inside a corner: the path asked for more speed or acceleration than the robot delivers there, or the position gain is low, as lesson sixty-three point six covers. The robot trails behind its ghost, and the gap grows: not enough speed for the plan. The drivetrain limits in the Choreo app may be higher than the real robot's.",
    },
    {
        'screen': _bul("Reading What the Robot Did (2)", [
            "It reaches the end point but the heading is off: the heading gain is low, or the final heading was not set in Choreo (Lesson 63.2)",
            "It starts off the line: the start pose is wrong (Lesson 63.3)",
            "The line is on the wrong side of the field: an alliance or frame mix-up (Lessons 46.4 and 49.4)",
            "The line, robot and ghost all agree, but the real robot will not: something the simulation cannot show",
        ]),
        'speak': "It reaches the end point but the heading is off: the heading gain is low, or the final heading was not set in Choreo, from lesson sixty-three point two. It starts off the line: the start pose is wrong, from lesson sixty-three point three. The line is on the wrong side of the field: an alliance or frame mix-up, from lessons forty-six point four and forty-nine point four. And the line, robot and ghost all agree, but the real robot will not: something the simulation cannot show.",
    },
    {
        'screen': _bul("A Number Instead of a Picture", [
            "Log the gap between the robot and its target each loop and put it on a Line Graph (Lesson 49.2)",
            "Run, read the largest gap, change one thing (Lesson 63.6), and run again",
            "Lesson 62.4 has the habit of a short log for each step, which also applies here",
        ]),
        'speak': "For a number instead of a picture, log the gap between the robot and its target each loop and put it on a Line Graph, from lesson forty-nine point two. Run, read the largest gap, change one thing, as lesson sixty-three point six says, and run again. Lesson sixty-two point four has the habit of a short log for each step, which also applies here.",
    },
    {
        'screen': _bul("What Simulation Cannot Tell You (1)", [
            "In simulation your pose estimate equals the truth",
            "The simulated wheels turn exactly as commanded, nothing slips, and the estimator is fed those wheel readings",
            "So you cannot see odometry drift here (Lesson 58.4)",
            "On the carpet, wheels slip, the robot gets pushed, and the estimate drifts from the real robot; the path planner does not see the difference, because it trusts the estimate",
        ]),
        'speak': "In simulation your pose estimate equals the truth. The simulated wheels turn exactly as commanded, nothing slips, and the estimator is fed those wheel readings, so the pose you log is where the simulated robot really is. That means you cannot see odometry drift here, from lesson fifty-eight point four. On the carpet, wheels slip, the robot gets pushed, and the estimate drifts from the real robot. The path planner does not see the difference, because it trusts the estimate.",
    },
    {
        'screen': _bul("What Simulation Cannot Tell You (2)", [
            "A path that tracks perfectly in simulation can still end half a meter off on a field",
            "Simulation checks the logic and the plan; the robot and the field are still the test (Lesson 62.4), and a vision correction is how a team fights drift (Lesson 63.7)",
            "The same goes for a robot that is heavier, slower, or more worn than the simulation assumes",
            "If the Choreo app's robot settings are not the real robot's, the plan is optimistic and the robot will fall behind it; measure first and mark any made-up value as made up",
        ]),
        'speak': "A path that tracks perfectly in simulation can still end half a meter off on a field. Simulation checks the logic and the plan. The robot and the field are still the test, from lesson sixty-two point four, and a vision correction is how a team fights drift, from lesson sixty-three point seven. The same goes for a robot that is heavier, slower, or more worn than the simulation assumes. If the Choreo app's robot settings are not the real robot's, the plan is optimistic and the robot will fall behind it. Measure first and mark any made-up value as made up.",
    },
    {
        'screen': _bul("Common Pitfalls (1)", [
            "Enabling with no alliance: Choreo will not start the routine; set one first",
            "Resetting the gyro to start a path: reset the pose",
            "Forgetting to choose the opmode again: the second run needs the start pose set and the path reloaded",
            "Adding a pose to one AdvantageScope tab and expecting it on the other: add it to each tab",
        ]),
        'speak': "Pitfalls. Enabling with no alliance: Choreo will not start the routine, so set one first. Resetting the gyro to start a path: reset the pose. Forgetting to choose the op mode again: the second run needs the start pose set and the path reloaded. And adding a pose to one Advantage Scope tab and expecting it on the other: add it to each tab.",
    },
    {
        'screen': _bul("Common Pitfalls (2)", [
            "Comparing a red run with the blue line: the logged plan is the path as drawn; the robot follows the mirror",
            "Judging by one run: run it several times; one good run proves little",
            "Trusting a clean simulation as proof: it cannot show drift, slip or a wrong robot configuration",
            "Changing several things between runs: then you cannot tell which one mattered",
        ]),
        'speak': "More pitfalls. Comparing a red run with the blue line: the logged plan is the path as drawn, and the robot follows the mirror. Judging by one run: run it several times, because one good run proves little. Trusting a clean simulation as proof: it cannot show drift, slip or a wrong robot configuration. And changing several things between runs: then you cannot tell which one mattered.",
    },
    {
        'screen': _bul("Key Takeaways", [
            "Simulation and the robot differ in one place, the IO layer, so the routine you test is the one that will run",
            "Set the alliance, choose the opmode, enable, and choose it again for each run; reset the pose, not the gyro",
            "Log the planned path (the factory's trajectory logger) and the current target pose, so AdvantageScope can show plan against actual",
            "Add the poses to the 2D tab and again to the 3D tab; the tabs do not share them",
            "In simulation the estimate equals the truth, so odometry drift is invisible; the robot on a field is still the real test",
        ]),
        'speak': "Takeaways. Simulation and the robot differ in one place, the IO layer, so the routine you test is the one that will run. Set the alliance, choose the op mode, enable, and choose it again for each run. Reset the pose, not the gyro. Log the planned path, with the factory's trajectory logger, and the current target pose, so Advantage Scope can show plan against actual. Add the poses to the 2D tab and again to the 3D tab, because the tabs do not share them. And in simulation the estimate equals the truth, so odometry drift is invisible. The robot on a field is still the real test.",
    },
    {
        'screen': _bul("Try It Yourself", [
            "Your own laptop, your robot's code and the path from Lessons 63.2 and 63.3; do not commit these changes",
            "1. Add the trajectory logger to your AutoFactory and the Auto/TargetPose line to followTrajectory",
            "2. Run WPILib: Simulate Robot Code; enable without an alliance with the path's opmode selected; write down what the robot does and what the console says",
            "3. Choose an alliance, select the opmode, enable; watch the robot follow the path",
            "4. Connect AdvantageScope; on the 2D Field tab add your estimated pose, Auto/PlannedPath as a Trajectory, Auto/TargetPose as a Ghost; press play",
            "5. Open the 3D Field tab; notice what is missing, and add the poses",
            "6. Select the opmode again and run twice more; note the distance from the end point each time",
            "7. Change the alliance to red and run again; where is the planned line, and where does the robot go?",
            "8. Write one sentence on what this run could not tell you about the real robot",
            "9. Undo your changes with git restore (Lesson 30.4)",
        ]),
        'speak': "The lesson page has steps to try on your own laptop, with your own robot's code and the path from lessons sixty-three point two and sixty-three point three. They were not run when the lesson was written, so tell a mentor if a name differs on your version. Do not commit these changes. One: add the trajectory logger to your Auto Factory and the Auto slash Target Pose line to follow trajectory. Two: run WPILib, Simulate Robot Code. In the simulated Driver Station, enable the robot without an alliance and with the path's op mode selected. Write down what the robot does and what the console says. Three: choose an alliance, select the op mode, and enable. Watch the robot follow the path. Four: connect Advantage Scope to the simulator. On the 2D Field tab add your estimated pose, Auto slash Planned Path as a Trajectory, and Auto slash Target Pose as a Ghost. Press play on the timeline. Five: open the 3D Field tab. Notice what is missing, and add the poses. Six: select the op mode again and run twice more. Do all three runs end in the same place? Note the distance from the end point each time. Seven: change the alliance to red and run again. Where is the planned line, and where does the robot go? Eight: write one sentence on what this run could not tell you about the real robot. Nine: undo your changes with git restore, from lesson thirty point four.",
    },
]
