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
        'screen': _title("The Choreo App", "What Choreo saves, and what you need to make a path your robot can follow"),
        'speak': "Choreo is the program, on a laptop, where you draw a path and have it turned into a trajectory, as in lesson sixty-three point one. It is the team's path tool now, and it may change. This lesson does not teach every button. Choreo has its own documentation, and the program changes faster than a course. Use the documentation for how to use the program, and use this lesson for what you need to know to make a path your robot can follow. The lesson page lists four links: the installation page, drawing and editing paths, the robot settings, and the robot code library used in lesson sixty-three point three. This lesson was written without running the program, so it uses the names in the files Choreo saves, and not the names of buttons. A mentor can show you where each one is.",
    },
    {
        'screen': _bul("The Road Ahead", ["What Choreo saves", "The robot settings come first", "Waypoints and constraints", "Event markers", "Generate, check and save", "Where the documentation takes over"]),
        'speak': "Here is the plan. What Choreo saves. The robot settings come first. Waypoints and constraints. Event markers. Generate, check and save. And where the documentation takes over.",
    },
    {
        'screen': _bul("What Choreo Saves", [
            "A Choreo project is a folder inside your robot project, in src/main/deploy/choreo/",
            "In deploy, so it is copied to the robot with your code (and read from the same place in simulation)",
            "<name>.chor: the robot (module positions, mass, inertia, wheel radius, motor limits, grip, bumper size); changes once, then when the robot changes",
            "<PathName>.traj: one path (waypoints, constraints, event markers and the generated trajectory); changes every time you edit that path",
        ]),
        'speak': "A Choreo project is a folder inside your robot project, in source, main, deploy, choreo. Because it is in deploy, it is copied to the robot with your code, and read from the same place in simulation. It holds two kinds of file. The name dot chor file holds the robot: module positions, mass, inertia, wheel radius, motor limits, grip and bumper size. It changes once, then when the robot changes. The path name dot traj file holds one path: its waypoints, constraints, event markers and the generated trajectory. It changes every time you edit that path.",
    },
    {
        'screen': _bul("Commit Both", [
            "Commit both to git (Lesson 30.4) with the code, because the robot's code reads them",
            "The name of a path is the file name without .traj",
            "The routine in Lesson 63.3 asks for a path by that exact name",
        ]),
        'speak': "Commit both to git, from lesson thirty point four, with the code, because the robot's code reads them. The name of a path is the file name without dot traj. The routine in lesson sixty-three point three asks for a path by that exact name.",
    },
    {
        'screen': _bul("The Robot Settings Come First", [
            "The planner only makes motion your robot can do if it knows your robot (Lesson 57.1, the robot's CAD or the mechanics team)",
            "Module positions from the center of the robot (the same numbers as your Drive class, Lesson 57.3)",
            "The mass and the moment of inertia (how hard it is to spin)",
            "The wheel radius and the gear ratio",
            "The motor's top speed and torque",
            "The coefficient of friction of the wheels on carpet; the bumper size",
        ]),
        'speak': "The planner only makes motion your robot can do if it knows your robot. Enter these once, from your real robot, using lesson fifty-seven point one and the robot's CAD or the mechanics team. The module positions, from the center of the robot, the same numbers as your Drive class in lesson fifty-seven point three. The mass and the moment of inertia, which is how hard it is to spin. The wheel radius and the gear ratio. The motor's top speed and torque. The coefficient of friction of the wheels on carpet. And the bumper size.",
    },
    {
        'screen': _bul("Wrong Settings, Wrong Trajectories", [
            "A robot configured as much stronger than it is will be planned to accelerate faster than it can",
            "It will fall behind the plan on every run",
            "The example numbers in the test project are stand-ins and not measured; do not copy them for a real robot",
        ]),
        'speak': "Wrong settings make wrong trajectories. A robot configured as much stronger than it is will be planned to accelerate faster than it can, and it will fall behind the plan on every run. The example numbers in the test project are stand-ins and not measured, so do not copy them for a real robot.",
    },
    {
        'screen': _bul("Waypoints", [
            "In the saved file each waypoint has an x, a y and a heading, plus two switches that matter",
            "Fix translation: the robot must pass exactly this (x, y)",
            "Fix heading: the robot must face exactly this heading there",
            "A waypoint with neither is a guide: the planner may move it a little to make a faster path",
        ]),
        'speak': "A waypoint is a spot on the field. In the saved file each has an x, a y and a heading, plus two switches that matter. Fix translation: the robot must pass exactly this x, y. Fix heading: the robot must face exactly this heading there. A waypoint with neither is a guide: the planner may move it a little to make a faster path.",
    },
    {
        'screen': _bul("Which Waypoints to Fix", [
            "The first and last waypoints are usually fully fixed (you want the exact start and finish)",
            "A middle waypoint is fixed when the robot has to be at a real place, such as a pickup",
            "A waypoint is also where the number of intervals (how finely the planner divides that part) is set",
            "Leave intervals alone until the docs tell you why you would change it",
        ]),
        'speak': "The first and last waypoints are usually fully fixed, because you want the exact start and finish. A middle waypoint is fixed when the robot has to be at a real place, such as a pickup. A waypoint is also where the number of intervals is set, meaning how finely the planner divides that part. Leave it alone until the docs tell you why you would change it.",
    },
    {
        'screen': _bul("Headings", [
            "The course's rules (Lesson 33.1): counter-clockwise positive, and in radians in the file",
            "1.5708 is 90 degrees",
            "The heading is the way the robot faces, which a swerve robot can change while it drives sideways",
            "It does not have to match the direction of travel",
            "Choreo's origin is the blue-wall corner (Lesson 63.1), so a start about 1.5 meters from the wall and the side reads about (1.5, 1.5)",
        ]),
        'speak': "Headings use the course's rules from lesson thirty-three point one: counter-clockwise positive, and in radians in the file. One point five seven zero eight is ninety degrees. The heading is the way the robot faces, which a swerve robot can change while it drives sideways. It does not have to match the direction of travel. Before placing waypoints, remember the frame from lesson sixty-three point one: Choreo's origin is the blue wall corner, so a start about one point five meters from the wall and the side reads about one point five, one point five.",
    },
    {
        'screen': _bul("Constraints", [
            "Add limits to the whole path or to a stretch of it (from one waypoint to another)",
            "Three are used in the example path: a stop point, a max velocity and a keep-in rectangle (Lesson 63.1)",
            "Start with few: each limit makes the trajectory slower or tighter, and a path with many limits can become impossible",
            "When the planner cannot find a path, it tells you; the usual cure is to relax one limit",
        ]),
        'speak': "Add limits to the whole path or to a stretch of it, from one waypoint to another. Three are used in the example path: a stop point, a max velocity and a keep in rectangle, from lesson sixty-three point one. Choreo has others, and its docs list them. Start with few. Each limit makes the trajectory slower or tighter, and a path with many limits can become impossible. When the planner cannot find a path, it tells you, and the usual cure is to relax one limit.",
    },
    {
        'screen': _bul("Event Markers", [
            "An event marker is a name placed at a point on the path, such as intake or shoot",
            "It does not change the motion: when the robot reaches this point, something else should start",
            "The robot's code binds a command to the name (Lesson 63.3), so a mechanism can start while the robot is still driving",
            "Choose names a teammate can read, and spell them exactly; a name the code does not match does nothing",
        ]),
        'speak': "An event marker is a name placed at a point on the path, such as intake or shoot. It does not change the motion. It is a note that says: when the robot reaches this point, something else should start. The robot's code binds a command to the name, as lesson sixty-three point three shows, so a mechanism can start while the robot is still driving. Choose names a teammate can read, and spell them exactly. A name that the code does not match does nothing.",
    },
    {
        'screen': _bul("Generate, Check and Save", [
            "After editing, Choreo generates the trajectory: an optimizer works out the samples",
            "1. The path ends at the waypoint and heading you intended",
            "2. The total time is reasonable: it has to fit your autonomous period (Lesson 62.4)",
            "3. The speed never goes above what you set",
        ]),
        'speak': "After editing, Choreo generates the trajectory: an optimizer works out the samples. Check the result in the app before you use it. One: the path ends at the waypoint you intended, with the heading you intended. Two: the total time is reasonable. This is the number that has to fit your autonomous period, from lesson sixty-two point four. Three: the speed never goes above what you set.",
    },
    {
        'screen': _bul("Save, Then Reload", [
            "Then save: the .traj file is overwritten",
            "In simulation, selecting the opmode again reloads it without restarting the program (Lesson 63.3)",
            "On a real robot, deploy again",
            "A path with no generated trajectory has no samples, and the robot will not move: if a robot sits still at the start, check that you generated it",
        ]),
        'speak': "Then save. The traj file is overwritten, and in simulation, selecting the op mode again reloads it without restarting the program, as lesson sixty-three point three shows. On a real robot, deploy again. A path with no generated trajectory has no samples, and the robot will not move. If a robot sits still at the start of a path, check that you generated it.",
    },
    {
        'screen': _bul("Where Choreo's Documentation Takes Over", [
            "Installing the program, every constraint type, obstacles, split paths (one file cut into pieces), exporting, and anything about the layout of the screen",
            "Read the page, try it on a practice path, and ask a mentor when it does not match what you see",
            "If the documentation and this lesson disagree, the documentation is newer",
        ]),
        'speak': "These are all in Choreo's docs and not here: installing the program, every constraint type, obstacles, split paths, which means one file cut into pieces, exporting, and anything about the layout of the screen. Read the page, try it on a practice path, and ask a mentor when it does not match what you see. If the documentation and this lesson disagree, the documentation is newer.",
    },
    {
        'screen': _bul("Common Pitfalls (1)", [
            "Typing the robot settings from memory: measure or ask; wrong settings make every path wrong",
            "Fixing every waypoint: the planner can then do little, and the path gets slow or impossible",
            "Forgetting to generate after an edit: the old trajectory stays in the file",
        ]),
        'speak': "Pitfalls. Typing the robot settings from memory: measure or ask, because wrong settings make every path wrong. Fixing every waypoint: the planner can then do little, and the path gets slow or impossible. And forgetting to generate after an edit: the old trajectory stays in the file.",
    },
    {
        'screen': _bul("Common Pitfalls (2)", [
            "Misspelling a path or event name: the code asks by exact name, and a missing one does nothing useful",
            "Editing in one place and not committing: the robot's copy of the .traj file is the one that runs",
            "Mixing up the field frame: Choreo's origin is a corner (Lesson 63.1)",
        ]),
        'speak': "More pitfalls. Misspelling a path or event name: the code asks by exact name, and a missing one does nothing useful. Editing in one place and not committing: the robot's copy of the traj file is the one that runs. And mixing up the field frame: Choreo's origin is a corner, from lesson sixty-three point one.",
    },
    {
        'screen': _bul("Key Takeaways", [
            "Choreo is a laptop program; its own documentation teaches the program, and this chapter teaches what the robot needs",
            "A project folder in deploy/choreo holds one robot file and one file per path, and both go in git",
            "The robot settings come first, and they must be true",
            "Fixed waypoints are places the robot must be; guide waypoints let the planner optimize",
            "Event markers are names that the code can react to; they do not move the robot",
            "Generate, check the end, the time and the speed, then save",
        ]),
        'speak': "Takeaways. Choreo is a laptop program. Its own documentation teaches the program, and this chapter teaches what the robot needs. A project folder in deploy choreo holds one robot file and one file per path, and both go in git. The robot settings come first, and they must be true. Fixed waypoints are places the robot must be, and guide waypoints let the planner optimize. Event markers are names that the code can react to. They do not move the robot. And generate, check the end, the time and the speed, then save.",
    },
    {
        'screen': _bul("Try It Yourself", [
            "These steps use the Choreo program on your laptop; they were not run while this lesson was written",
            "1. Install Choreo from the installation page, with a mentor",
            "2. Open src/main/deploy/choreo as the Choreo project and check the robot settings",
            "3. Make a path named Practice: a fixed start, one guide, a fixed end 2 meters away",
            "4. Add a max velocity limit of 2 m/s and generate; write down the total time",
            "5. Change the limit to 1 m/s, generate again, compare the times, decide which you would use and why",
            "6. Add an event marker named intake near the middle",
            "7. Save, then look at Practice.traj in VS Code: find the waypoints, the constraint and the event",
            "8. Delete the practice path when you are done, or do not commit it",
        ]),
        'speak': "The lesson page has steps to try. They use the Choreo program on your laptop. They were not run while this lesson was written, and the program was not run either, so follow Choreo's documentation where a name differs and tell a mentor. One: install Choreo from the installation page, with a mentor. Two: open your robot project's source, main, deploy, choreo folder as the Choreo project, and check the robot settings against your real robot. Three: make a path named Practice with three waypoints: a fixed start, one guide, and a fixed end two meters away. Four: add a max velocity limit of two meters per second and generate. Write down the total time. Five: change the limit to one meter per second, generate again, and compare the times. Decide which you would use and why. Six: add an event marker named intake near the middle. Seven: save, then look at the Practice dot traj file in VS Code, and find the waypoints, the constraint and the event in it. Eight: delete the practice path when you are done, or do not commit it.",
    },
]
