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


BEATS = [
    {
        'screen': _title("What a Path Is", "Waypoints, trajectories, constraints and Choreo's field frame"),
        'speak': "Chapter sixty-two built autonomous routines out of straight, simple moves: drive to a pose, run a mechanism, repeat. This chapter, Autonomous two, moves the robot along a planned path: a curved route through several spots, with the robot's heading and speed planned along the way. A path is made in a separate program on a laptop, saved as a file, and followed by your robot's code. Choreo is the team's path tool right now. It is not a permanent choice. If the team adds another tool, this course will gain chapters or sections for it. If the team switches completely, these chapters will be rewritten. The ideas in this lesson, waypoints, a timed trajectory, constraints and a field frame, are the same in any path tool. Every position, speed and time in this chapter is a made-up example number, on the made-up example field of lesson forty-six point one.",
    },
    {
        'screen': _bul("The Road Ahead", ["Waypoints are not the path", "Constraints", "Choreo's field frame", "Why compare the plan with what happened"]),
        'speak': "Here is the plan. Waypoints are not the path. Constraints. Choreo's field frame. And why we compare the plan with what happened.",
    },
    {
        'screen': _bul("Waypoints Are Not the Path", [
            "You give the planner a few waypoints: spots the robot should pass, each with an optional heading",
            "You draw: a few waypoints (where, x and y, and sometimes which way the robot faces) and limits (a top speed, stop here, stay inside this box)",
            "The planner makes a trajectory: dozens of samples, one every fraction of a second",
            "Each sample: the robot's position, heading, speed and turning rate, with a time on it",
        ]),
        'speak': "You give the planner a few waypoints: spots the robot should pass, each with an optional heading. Our example has four. The planner then works out the whole motion between them. What you draw is a few waypoints, with where, x and y, and sometimes which way the robot faces, plus limits you set: a top speed, stop here, stay inside this box. What the planner makes is a trajectory: dozens of samples, one every fraction of a second. Each sample holds the robot's position, heading, speed and turning rate, with a time on every one.",
    },
    {
        'screen': _bul("What a Sample Says", [
            "At time t after the path starts, the robot should be at (x, y) facing heading",
            "Moving at vx, vy (field-relative, meters per second) and turning at omega",
            "Following a path: read the sample for the current time, every loop, and drive toward it",
            "Drive-to-pose (Lesson 61.3) says only where to end; a trajectory says where to be at each moment",
        ]),
        'speak': "A sample says: at time t after the path starts, the robot should be at x, y, facing heading, moving at v x, v y, field-relative, in meters per second, and turning at omega. Following a path means reading the sample for the current time, every loop, and driving toward it. This is what makes a path different from the drive to pose of lesson sixty-one point three. Drive to pose says only where to end. A trajectory says where to be at each moment.",
    },
    {
        'screen': _bul("One Smooth Motion", [
            "The example path is one smooth motion through all four waypoints, not four stop-and-go legs",
            "The robot only stops where you add a stop on purpose",
            "Example result: four waypoints became a trajectory of 77 samples lasting about 2.1 seconds",
            "Example results from one path, not a rule",
        ]),
        'speak': "The path in our example is one smooth motion through all four waypoints, not four stop and go legs. The robot only stops where you add a stop on purpose. In the test project behind this chapter, a four waypoint path became a trajectory of seventy-seven samples lasting about two point one seconds. Those are example results from one path, not a rule.",
    },
    {
        'screen': _bul("Constraints", [
            "A constraint is a limit the planner must respect while it makes the trajectory",
            "Stop point: the robot must be at rest at this waypoint (the example path: first and last waypoints)",
            "Max velocity: the speed never goes above this (the example: 2.5 m/s)",
            "Keep in rectangle: the path never leaves a box, such as the field",
        ]),
        'speak': "A constraint is a limit the planner must respect while it makes the trajectory. Without limits the planner could ask for a speed the wheels cannot reach. Three kinds appear in the example path. A stop point: the robot must be at rest at this waypoint, and the example path has one on its first and last waypoints. A max velocity: the speed never goes above this, and the example uses two point five meters per second. And a keep in rectangle: the path never leaves a box, such as the field.",
    },
    {
        'screen': _bul("The Robot Shapes the Plan", [
            "The planner also knows your robot: its mass, wheel size, motor limits and module positions (Lesson 63.2)",
            "It plans motion the real robot can almost do",
            "A smaller limit makes a slower, safer trajectory",
            "A larger one is faster and leaves less room for error (Lesson 63.6 uses this)",
        ]),
        'speak': "The planner also knows your robot: its mass, wheel size, motor limits and module positions, from lesson sixty-three point two. It plans motion the real robot can almost do. That is why the planned speeds and accelerations are realistic and not just a line drawn on a map. A smaller limit makes a slower, safer trajectory. A larger one is faster and leaves less room for error. Lesson sixty-three point six uses this.",
    },
    {
        'screen': _bul("Choreo's Field Frame", [
            "The origin is the corner of the field at the blue alliance wall",
            "+X points along the field, toward the red alliance wall",
            "+Y points left when facing +X",
            "Counter-clockwise is positive, and a heading of 0 faces +X",
        ]),
        'speak': "Every number in a trajectory is a field position, so the same question as lesson forty-six point one comes first: where is the origin, and which way is plus X? Choreo uses its own frame, and this chapter teaches it. The origin is the corner of the field at the blue alliance wall. Plus X points along the field, toward the red alliance wall. Plus Y points left when facing plus X. Counter-clockwise is positive, and a heading of zero faces plus X.",
    },
    {
        'screen': _bul("The Example Path in This Frame", [
            "Starts at (1.5, 1.5) with heading 0: 1.5 meters out from the blue wall, 1.5 meters up from the corner, facing the red wall",
            "Last waypoint: (6.0, 3.5), facing back toward the blue wall (heading pi)",
            "Keep-in rectangle: from (0, 0) to about (16.54, 8.07), the whole field",
            "The robot's start pose in code, Constants.Field.DEFAULT_START, is written in the same frame",
        ]),
        'speak': "The test project's example path starts at one point five, one point five, with heading zero: one point five meters out from the blue wall, one point five meters up from the corner, facing the red wall. Its last waypoint is six point zero, three point five, facing back toward the blue wall, heading pi. Its keep in rectangle runs from zero, zero to about sixteen point five four, eight point zero seven, the whole field, so both ends of the field are visible in the numbers. The robot's start pose in code, Constants dot Field dot DEFAULT START, is written in the same frame.",
    },
    {
        'screen': _bul("Planner and Robot Must Agree", [
            "A path only works if the planner and the robot use the same frame",
            "If they differ, the robot starts the path from a spot the estimate does not agree with, and every correction pushes it the wrong way",
            "For autonomous, run your estimator's pose in Choreo's frame (Lesson 63.3 sets it from the path's first pose)",
        ]),
        'speak': "A path only works if the planner and the robot use the same frame. If they differ, the robot starts the path from a spot the estimate does not agree with, and every correction pushes it the wrong way. For autonomous, run your estimator's pose in Choreo's frame. Lesson sixty-three point three sets it from the path's first pose.",
    },
    {
        'screen': _bul("The Red Alliance", [
            "The library handles it: Choreo draws every path for the blue side",
            "When the robot is red, the library mirrors the path for you (Lesson 63.3)",
            "x becomes fieldLength - x, y stays, and the heading becomes pi - heading",
            "That is Lesson 46.4's alliance flip, done by the library instead of by your AllianceFlip class",
        ]),
        'speak': "The red alliance is handled by the library. Choreo draws every path for the blue side, and when the robot is red the library mirrors the path for you, as lesson sixty-three point three shows. X becomes field length minus x, y stays, and the heading becomes pi minus heading. That is lesson forty-six point four's alliance flip, done by the library instead of by your Alliance Flip class.",
    },
    {
        'screen': _bul("Note: Frame Differences (1)", [
            "Choreo's frame is not the 2027 center-origin frame of Chapter 46",
            "The origin is a field corner and not the center",
            "+X points toward the red wall, where the 2027 frame has +X toward the blue wall",
            "Lesson 46.1's conversion, for an example field of length L and width W: (L / 2 - x, W / 2 - y, heading + 180 degrees)",
        ]),
        'speak': "Note: frame differences. Choreo's frame is not the WPILib twenty twenty-seven center origin frame of chapter forty-six. The origin is a field corner and not the center, and plus X points toward the red wall, where the twenty twenty-seven frame has plus X toward the blue wall. As a reference, lesson forty-six point one's conversion for an example field of length L and width W is: L over two minus x, W over two minus y, and the heading plus one hundred eighty degrees.",
    },
    {
        'screen': _bul("Note: Frame Differences (2)", [
            "Some flip or mirror step will almost always be needed between code in one frame and code in the other",
            "Keep the two kinds of flip apart: Choreo's red flip is a mirror, while Chapter 46's example field is rotated (Lesson 46.4)",
            "So the same flip is not right for both",
            "Choreo is expected to change when its updated code is released. Check your team's standard before relying on this note",
        ]),
        'speak': "The note continues. Some flip or mirror step will almost always be needed between code in one frame and code in the other. Also keep the two kinds of flip apart: Choreo's red flip is a mirror, while chapter forty-six's example field is rotated, from lesson forty-six point four, so the same flip is not right for both. Choreo is expected to change when its updated code is released. Check your team's standard before relying on this note.",
    },
    {
        'screen': _bul("Why Compare the Plan with What Happened", [
            "The trajectory is a plan; the robot never follows it exactly: wheels slip, the battery sags, the start spot is off by a centimeter",
            "Lesson 63.3 closes the loop with a small controller, but there will always be some difference",
            "Keep two things on screen together: the planned pose and the pose the robot estimates",
            "Lesson 63.5 plots them in AdvantageScope",
        ]),
        'speak': "The trajectory is a plan. The robot never follows it exactly: wheels slip, the battery sags, the start spot is off by a centimeter. Lesson sixty-three point three closes the loop with a small controller that corrects the difference, but there will always be some. How big is the difference, and is it getting bigger? That question is why this chapter keeps two things on the screen together: the planned pose from the trajectory and the pose the robot estimates. In simulation you can add the robot's real simulated position too. Lesson sixty-three point five plots them in AdvantageScope. A path that looks perfect in the planner and drifts in the test is telling you something specific, and the plot shows where. Without the plot you are left with, it missed.",
    },
    {
        'screen': _bul("Common Pitfalls (1)", [
            "Treating the waypoints as the path: the robot follows the timed trajectory between them, not straight lines",
            "Assuming the planner uses the same origin as your code: Choreo's origin is a field corner; check with a waypoint at a known spot",
            "Setting a limit the real robot cannot meet: it will fall behind the plan; use a smaller limit",
        ]),
        'speak': "Pitfalls. Treating the waypoints as the path: the robot follows the timed trajectory between them, not straight lines. Assuming the planner uses the same origin as your code: Choreo's origin is a field corner, so check with a waypoint at a known spot. And setting a limit the real robot cannot meet: the robot will fall behind the plan, so use a smaller limit.",
    },
    {
        'screen': _bul("Common Pitfalls (2)", [
            "Drawing a red path: draw once, for blue; the library mirrors it for red",
            "Judging a path only by how it looks in the planner: compare the plan with what the robot did",
        ]),
        'speak': "More pitfalls. Drawing a red path: draw once, for blue, and the library mirrors it for red. And judging a path only by how it looks in the planner: compare the plan with what the robot did.",
    },
    {
        'screen': _bul("Key Takeaways", [
            "A path is waypoints that the planner turns into a trajectory: timed samples of position, heading and velocity",
            "A trajectory says where the robot should be at each moment, not only where it ends",
            "Constraints and the robot's own measurements shape what the planner makes",
            "Choreo's frame: origin at the blue-alliance wall corner, +X toward red, +Y left; the planner and the estimator must agree on a frame",
            "Paths are drawn for the blue alliance and mirrored by the library for red",
            "Choreo is the team's current tool and may change",
            "Compare the plan with what the robot did: the difference is the information you tune from",
        ]),
        'speak': "Takeaways. A path is waypoints that the planner turns into a trajectory: timed samples of position, heading and velocity. A trajectory says where the robot should be at each moment, not only where it ends. Constraints, meaning stop points, a top speed and a keep in box, and the robot's own measurements shape what the planner makes. Choreo's frame has its origin at the blue alliance wall corner, plus X toward red, plus Y left. The planner and the estimator must agree on a frame, so see the note on frame differences. Paths are drawn for the blue alliance and mirrored by the library for red. Choreo is the team's current tool and may change. And compare the plan with what the robot did: the difference is the information you tune from.",
    },
    {
        'screen': _bul("Try It Yourself", [
            "These steps need no robot code; they were not run while this lesson was written",
            "1. Draw a field rectangle and mark Choreo's origin (the blue-wall corner) and the +X direction",
            "2. Pick four waypoints, with a start near the blue wall, and write their coordinates in Choreo's frame",
            "3. For each, write the red alliance's mirrored version: fieldLength - x, the same y, heading pi - heading",
            "4. Pick two limits (a top speed and a stop point) and say in one sentence what each would change",
        ]),
        'speak': "The lesson page has steps to try. They need no robot code. They were not run while the lesson was written, so tell a mentor if anything differs on your version. One: draw a field rectangle and mark Choreo's origin, the blue wall corner, and the plus X direction. Two: pick four waypoints on the drawing, with a start near the blue wall, and write their coordinates in Choreo's frame. Three: for each waypoint, write what the red alliance's mirrored version would be: field length minus x, the same y, heading pi minus heading. Four: pick two limits, a top speed and a stop point, and say in one sentence what each would change about the robot's motion.",
    },
]
