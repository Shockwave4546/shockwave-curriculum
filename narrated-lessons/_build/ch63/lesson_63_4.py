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



FIELD = """// Fields of Drive (text only: NetworkTables needs WPILib's native libraries)
private final DoubleArrayPublisher fieldRobot =
    NetworkTableInstance.getDefault().getDoubleArrayTopic("/FieldView/Robot").publish();

// Once, in the constructor
NetworkTableInstance.getDefault().getStringTopic("/FieldView/.type").publish().set("Field2d");

// Every loop, with the estimated pose
Pose2d pose = getPose();
fieldRobot.set(new double[] {pose.getX(), pose.getY(), pose.getRotation().getDegrees()});"""
FIELD_A, FIELD_B = _cut(FIELD, 5)

LISTEN = """// Text only. Prints every value a dashboard writes under /Dash
NetworkTableInstance.getDefault().addListener(
    new String[] {"/Dash"},
    EnumSet.of(NetworkTableEvent.Kind.VALUE_REMOTE),
    event -> System.out.println("dashboard wrote "
        + event.valueData.getTopic().getName() + " = " + event.valueData.value.getValue()));"""

BEATS = [
    {
        'screen': _title("Elastic in Depth", "Tabs, the Field widget, choosers, layouts and a driver dashboard"),
        'speak': "Lesson thirty-one point four introduced Elastic as a dashboard made for competition use, and lesson sixty-two point three showed the drive team a chosen routine. This lesson makes Elastic usable: how its screen is organized, how to put a field view on it, how choosers work, how to keep a layout, and how to turn a debugging screen into one a driver can trust. The team uses Choreo for paths now, and the tools around it may change. Elastic is one of those tools: the ideas here, a field view, a few clear indicators and a saved layout, carry over to any dashboard.",
    },
    {
        'screen': _bul("The Road Ahead", ["Elastic reads NetworkTables", "Tabs, widgets and layouts", "The Field widget and the plain array", "Choosers", "Elastic is not the Driver Station", "Saving and loading a layout", "Elastic as the driver dashboard"]),
        'speak': "Here is the plan. Elastic reads Network Tables. Tabs, widgets and layouts. The Field widget and the plain array. Choosers. Elastic is not the Driver Station. Saving and loading a layout. And Elastic as the driver dashboard.",
    },
    {
        'screen': _bul("Elastic Reads NetworkTables", [
            "Elastic does not know your robot: it connects to NetworkTables (Lesson 36.1), lists the topics it finds, and draws a widget for a topic it knows how to show",
            "A widget is only a window onto a topic; if the robot does not publish it, Elastic has nothing to draw",
            "The rule for everything below: a dashboard problem is usually a topic problem",
        ]),
        'speak': "Elastic does not know your robot. It connects to Network Tables, from lesson thirty-six point one, lists the topics it finds, and draws a widget for a topic it knows how to show. A widget is only a window onto a topic. If the robot does not publish it, Elastic has nothing to draw. That makes the rule for everything below simple: a dashboard problem is usually a topic problem.",
    },
    {
        'screen': _bul("Connecting", [
            "Connecting is a setting: click the gear at the top and choose the address source",
            "In simulation (Lesson 31.3) choose localhost; the team-number and roboRIO options do not work with a simulated robot",
            "The bar at the bottom says Network Tables: Disconnected in red until the connection works, and every widget is disabled until then",
        ]),
        'speak': "Connecting is a setting. Click the gear at the top and choose the address source. In simulation, from lesson thirty-one point three, choose localhost. The team number and roboRIO options do not work with a simulated robot. The bar at the bottom says Network Tables: Disconnected, in red, until the connection works, and every widget is disabled until then.",
    },
    {
        'screen': _bul("Tabs, Widgets and Layouts", [
            "Tab: one screen of widgets; + adds one, right-click a tab and choose rename, x closes it, Ctrl + number switches",
            "Widget: one topic (or a few related ones) drawn as a gauge, text, switch, field and so on; + Add Widget, then drag a topic from the list onto the grid",
            "Layout: a card that holds several widgets together; in Add Widget, open the Layouts tab and drag the list layout onto the grid, then drag widgets into it",
        ]),
        'speak': "There are three pieces. A tab is one screen of widgets. Plus adds one, right-click a tab and choose rename, x closes it, and Control plus a number switches. A widget is one topic, or a few related ones, drawn as a gauge, text, switch, field and so on. Use plus Add Widget, then drag a topic from the list onto the grid. A layout is a card that holds several widgets together. In Add Widget, open the Layouts tab and drag the list layout onto the grid, then drag widgets into it.",
    },
    {
        'screen': _bul("Working with Widgets", [
            "Widgets sit on a grid; after you drop one, drag its edges to resize it",
            "Right-click its card for Edit Properties and Remove",
            "In Edit Properties you set the title, and the widget type when the data supports more than one",
            "You can also copy a widget and paste it into another tab",
        ]),
        'speak': "Widgets sit on a grid. After you drop one, drag its edges to resize it. Right-click its card for Edit Properties and Remove. In Edit Properties you set the title, and the widget type when the data supports more than one. You can also copy a widget and paste it into another tab.",
    },
    {
        'screen': _bul("Two Details That Save Time", [
            "The Add Widget list only shows topics while you are connected, and a table with no data type of its own cannot be dropped",
            "Elastic also decodes struct topics (Lesson 47.3) so you can show one field of them, such as a speed",
            "What it does not do is the next section",
        ]),
        'speak': "Two details save time. The Add Widget list only shows topics while you are connected, and a table with no data type of its own cannot be dropped. Elastic also decodes struct topics, from lesson forty-seven point three, so you can show one field of them, such as a speed. What it does not do is the next section.",
    },
    {
        'screen': _bul("The Field Widget", [
            "The Field widget draws the robot on a picture of the field, and is the one a drive team looks at most",
            "It draws what a WPILib Field2d publishes, plus other objects on the field",
            "A field object with more than eight elements is drawn as a path",
        ]),
        'speak': "The Field widget draws the robot on a picture of the field, and is the one a drive team looks at most. It draws what a WPILib Field two D publishes, plus other objects on the field, and a field object with more than eight elements is drawn as a path.",
    },
    {
        'screen': _bul("The Catch: No Struct Pose", [
            "Here is the catch that Lesson 49.4 does not have: AdvantageScope reads a Pose2d logged as a struct",
            "Elastic cannot draw a Pose2d logged as a struct",
            "Its Field widget wants the older shape: a table whose .type is Field2d, with a plain array of three numbers {x, y, degrees} in a topic named Robot",
            "A team that logs with AdvantageKit (Chapter 47) publishes one extra topic for Elastic, next to the struct it already logs",
        ]),
        'speak': "Here is the catch that lesson forty-nine point four does not have. Advantage Scope reads a Pose two D logged as a struct. Elastic cannot draw a Pose two D logged as a struct. Its Field widget wants the older shape: a topic table whose dot type is Field two D, with a plain array of three numbers, x, y, degrees, in a topic named Robot. A team that logs with Advantage Kit, from chapter forty-seven, therefore publishes one extra topic for Elastic, next to the struct it already logs.",
    },
    {
        'screen': _code("Publishing the Field Pose (1)", FIELD_A),
        'speak': "The code is text only, because Network Tables needs WPILib's native libraries. In the fields of Drive, a private final double array publisher named field robot is made from the default Network Table instance's double array topic, slash Field View slash Robot, and published.",
    },
    {
        'screen': _code("Publishing the Field Pose (2)", FIELD_B),
        'speak': "Once, in the constructor, the default instance's string topic, slash Field View slash dot type, is published and set to Field two D. Every loop, with the estimated pose, the code gets the pose, and then sets field robot to a new array of doubles: the pose's x, the pose's y, and the pose's rotation in degrees.",
    },
    {
        'screen': _bul("Meters, Meters, Degrees", [
            "The three numbers: meters, meters, degrees (not radians)",
            "The Field widget's topic is /FieldView, the table that holds .type and Robot",
            "Any other array you publish in that table, such as /FieldView/Target, shows up as another object on the field when show_other_objects is on",
        ]),
        'speak': "Notice the three numbers: meters, meters, degrees, not radians. The Field widget's topic is slash Field View, the table that holds dot type and Robot. Any other array you publish in that table, such as slash Field View slash Target, shows up as another object on the field when show other objects is on.",
    },
    {
        'screen': _bul("Field Widget Properties", [
            "field_game: which field picture to use; the name must match one of the choices exactly, so pick it from the list rather than typing it",
            "robot_width, robot_length: the robot's size in meters, so the drawing is the right size",
            "field_rotation: turns the picture, clockwise positive, so the field matches how your driver stands",
            "show_other_objects, show_trajectories: whether extra objects and paths are drawn",
            "robot_color, trajectory_color: colors",
        ]),
        'speak': "The widget has properties you will touch. Field game: which field picture to use. It has a default, and the name must match one of the choices exactly, so pick it from the list rather than typing it. Robot width and robot length: the robot's size in meters, so the drawing is the right size. Field rotation: turns the picture, clockwise positive, so the field matches how your driver stands. Show other objects and show trajectories: whether extra objects and paths are drawn. And robot color and trajectory color: colors.",
    },
    {
        'screen': _bul("Which Way Is Zero?", [
            "The numbers you publish are drawn on the field picture as they are, so they must be in the same frame as the picture (Lesson 49.4's rules about frames and alliances apply)",
            "If the robot appears mirrored or in the wrong corner, suspect the frame first, before the code that computes the pose",
        ]),
        'speak': "Which way is zero? The numbers you publish are drawn on the field picture as they are, so they must be in the same frame as the picture. Lesson forty-nine point four's rules about frames and alliances apply. If the robot appears mirrored or in the wrong corner, suspect the frame first, before the code that computes the pose.",
    },
    {
        'screen': _bul("Note: Frame Differences (1)", [
            "The Field widget draws numbers in the frame of its field picture, and the test project's autonomous poses are in Choreo's corner-origin frame (origin at the blue-wall corner, +X toward red)",
            "That is not the 2027 center-origin frame of Chapter 46",
            "Lesson 46.1's conversion for a field of length L and width W is (L / 2 - x, W / 2 - y, heading + 180 degrees)",
        ]),
        'speak': "Note: frame differences. The Field widget draws numbers in the frame of its field picture, and the test project's autonomous poses are in Choreo's corner origin frame, with the origin at the blue wall corner and plus X toward red. That is not the WPILib twenty twenty-seven center origin frame of chapter forty-six. Lesson forty-six point one's conversion for a field of length L and width W is: L over two minus x, W over two minus y, and the heading plus one hundred eighty degrees.",
    },
    {
        'screen': _bul("Note: Frame Differences (2)", [
            "Some flip or mirror step will almost always be needed between the two",
            "Choreo's red flip is a mirror, while Chapter 46's example field is rotated",
            "Choreo is expected to change when its updated code is released",
            "Check your team's standard, and check the robot's drawn position against a known spot",
        ]),
        'speak': "The note continues. Some flip or mirror step will almost always be needed between the two, and Choreo's red flip is a mirror while chapter forty-six's example field is rotated. Choreo is expected to change when its updated code is released. Check your team's standard, and check the robot's drawn position against a known spot.",
    },
    {
        'screen': _bul("Choosers", [
            "A chooser lets a person pick one value from a list",
            "Elastic has two widgets for the WPILib chooser: ComboBox Chooser (a dropdown with search) and Split Button Chooser (a row of buttons)",
            "Both are made from WPILib's chooser layout of topics: a .type, the list of options, a default, the active choice, and the selected one",
        ]),
        'speak': "A chooser lets a person pick one value from a list. Elastic has two widgets for the WPILib chooser: Combo Box Chooser, a dropdown with search, and Split Button Chooser, a row of buttons. Both are made from WPILib's chooser layout of topics: a dot type, the list of options, a default, the active choice, and the selected one.",
    },
    {
        'screen': _bul("Where Elastic Writes a Pick", [
            "The part that surprised the team: in the 2027 test dashboard, choosing a value did not write <topic>/selected",
            "It wrote <topic>/selected/tune",
            "WPILib 2027's tunable values work the same way: the robot publishes the current value, and a dashboard asks for a change by writing to a topic whose name ends in tune",
            "The Tunables API (Lesson 62.3) listens in that style for you; a chooser built by hand, listening only on selected, never hears Elastic",
        ]),
        'speak': "The part that surprised the team, and that belongs in your notes, is where Elastic writes a pick. In the WPILib twenty twenty-seven test dashboard, choosing a value did not write topic slash selected. It wrote topic slash selected slash tune. WPILib twenty twenty-seven's tunable values work the same way: the robot publishes the current value, and a dashboard asks for a change by writing to a topic whose name ends in tune. The Tunables API, from lesson sixty-two point three, listens in that style for you. A chooser you built by hand, listening only on selected, never hears Elastic.",
    },
    {
        'screen': _bul("Does the Pick Reach the Robot?", [
            "Published with the Tunables API: yes, it already listens for tune",
            "Topics you wrote by hand, listening on <topic>/selected: no; also listen on <topic>/selected/tune",
            "Elastic's documentation describes the chooser widgets but not their topics, so this rule comes from watching what arrived, not from a manual",
        ]),
        'speak': "Does Elastic's pick reach the robot? If you publish the chooser with the Tunables API: yes, it already listens for tune. If you wrote the topics by hand, listening on topic slash selected: no. Also listen on topic slash selected slash tune. Elastic's documentation describes the chooser widgets but not their topics, so this rule comes from watching what arrived, not from a manual.",
    },
    {
        'screen': _bul("Find Out What Arrives", [
            "The test showed one more difference: the Toggle Switch for a boolean wrote the plain topic, not tune",
            "Nobody has confirmed the rule Elastic uses to choose, so do not rely on it",
            "Find out what arrives",
            "When a control does nothing, do not change the code yet: print what the robot receives",
        ]),
        'speak': "The test showed one more difference: the Toggle Switch for a boolean wrote the plain topic, not tune. Nobody has confirmed the rule Elastic uses to choose, so do not rely on it. Find out what arrives. When a control does nothing, do not change the code yet. Print what the robot receives.",
    },
    {
        'screen': _code("Print What the Dashboard Writes", LISTEN),
        'speak': "Here is a listener. It is text only. A comment says it prints every value a dashboard writes under slash Dash. The default Network Table instance adds a listener on a string array holding slash Dash, for the set of the remote value event kind. For each event, it prints dashboard wrote, then the topic's name, then an equals sign, then the value.",
    },
    {
        'screen': _bul("Reading the Console", [
            "Pick a value in Elastic and read the console",
            "In the test, picking \"Test Path\" printed a topic name ending in selected/tune, which showed the problem in one minute",
            "Remove the listener, or leave it quiet, when you are done",
        ]),
        'speak': "Pick a value in Elastic and read the console. In the test, picking Test Path printed a topic name ending in selected slash tune, which showed the problem in one minute. Remove the listener, or leave it quiet, when you are done.",
    },
    {
        'screen': _bul("Elastic Is Not the Driver Station", [
            "Elastic 2027 has no Driver Station controls: it cannot enable the robot, and it cannot choose an opmode for you",
            "On a real robot the Driver Station does both; in simulation, the simulated Driver Station window does both (Lesson 63.5)",
            "Elastic's job is to show the state: the opmode, the alliance, the pose, the path",
            "The test project once added chooser and enable widgets of its own for simulation only; they were extra code that does not exist on a real robot. You do not need that",
        ]),
        'speak': "Elastic twenty twenty-seven has no Driver Station controls. It cannot enable the robot, and it cannot choose an op mode for you. On a real robot the Driver Station does both. In simulation, the simulated Driver Station window does both, as lesson sixty-three point five shows. Elastic's job is to show the state: the op mode, the alliance, the pose, the path. The test project once added chooser and enable widgets of its own for simulation only, and they were extra code that does not exist on a real robot. You do not need that.",
    },
    {
        'screen': _bul("Saving and Loading a Layout", [
            "Save: File > Save, Ctrl + S; keeps the layout inside the app on this computer",
            "Export: File > Export Layout, Ctrl + Shift + S; writes a JSON file where you choose",
            "Open: File > Open Layout, Ctrl + O; loads a JSON file",
        ]),
        'speak': "Three commands. Save, under File, Save, with Control S, keeps the layout inside the app on this computer. Export, under File, Export Layout, with Control Shift S, writes a JSON file where you choose. And Open, under File, Open Layout, with Control O, loads a JSON file.",
    },
    {
        'screen': _bul("Keep an Exported File", [
            "A saved layout is the app's own copy; an exported file is yours",
            "It can go in the project's repository (Lesson 30.4), be opened on another laptop, and be restored when someone clears the app's data",
            "The file records, for each widget, a title, where it sits on the grid, its type, and its topic",
            "Elastic's documentation advises against editing it by hand: change the layout in the app and export again",
        ]),
        'speak': "A saved layout is the app's own copy. An exported file is yours: it can go in the project's repository, from lesson thirty point four, be opened on another laptop, and be restored when someone clears the app's data. The file records, for each widget, a title, where it sits on the grid, its type, and its topic. Elastic's documentation advises against editing it by hand: a mistake can stop it loading. Change the layout in the app and export again.",
    },
    {
        'screen': _bul("A Layout Stores Topic Names", [
            "If a robot renames a topic, the widget stays but its card goes blank",
            "When a card is empty, compare its topic to what is actually published (Lesson 36.1)",
        ]),
        'speak': "One consequence: a layout file stores topic names. If a robot renames a topic, the widget stays but its card goes blank. When a card is empty, compare its topic to what is actually published, as in lesson thirty-six point one.",
    },
    {
        'screen': _bul("Elastic as the Driver Dashboard", [
            "Programmers want everything on screen; a driver needs very little, and every extra card is something to misread in a match",
            "A driver tab: only what changes a decision: the field view, the autonomous routine's name and the alliance, the match time, a warning or two (Alerts and Match Time widgets), and a camera if the team uses one; few, large widgets",
            "A programming tab: the numbers you use to debug: wheel speeds, path progress, error values; drivers never need to look at it",
        ]),
        'speak': "Programmers want everything on screen. A driver needs very little, and every extra card is something to misread in a match. Keep two kinds of tab. A driver tab with only what changes a decision: the field view, the autonomous routine's name and the alliance, the match time, a warning or two, since Elastic has an Alerts widget and a Match Time widget, and a camera if the team uses one. Use few, large widgets. And a programming tab with the numbers you use to debug: wheel speeds, path progress, error values. Drivers never need to look at it.",
    },
    {
        'screen': _bul("Lock the Layout", [
            "When the layout is final, use Edit > Lock Layout",
            "A locked layout cannot be moved or changed by accident, such as dragging a slider while driving",
            "Click the lock icon to unlock",
            "Before the match, read the opmode name, the alliance, and the robot's drawn pose against the start spot (Lesson 62.3)",
            "A dashboard is a way to look; it is not a way to trust: the Driver Station's own status and the field are what count",
        ]),
        'speak': "When the layout is final, use Edit, Lock Layout. A locked layout cannot be moved or changed by accident, such as dragging a slider while driving. Click the lock icon to unlock. The drive team's view of a routine, from lesson sixty-two point three, is the same idea: before the match, read the op mode name, the alliance, and the robot's drawn pose against the start spot. A dashboard is a way to look. It is not a way to trust. The Driver Station's own status and the field are what count.",
    },
    {
        'screen': _bul("Common Pitfalls (1)", [
            "Logging only a struct pose: AdvantageScope draws it, Elastic does not; publish the plain {x, y, degrees} array and set .type to Field2d",
            "Radians in the array: the third number is degrees",
            "Listening on selected only: Elastic writes selected/tune for the chooser in the test; use the Tunables API, or listen to both",
            "Expecting Elastic to enable the robot: it has no Driver Station controls",
            "Guessing when a control does nothing: print what the robot receives first",
        ]),
        'speak': "Pitfalls. Logging only a struct pose: Advantage Scope draws it, Elastic does not. Publish the plain x, y, degrees array and set dot type to Field two D. Radians in the array: the third number is degrees. Listening on selected only: Elastic writes selected slash tune for the chooser in the test, so use the Tunables API, or listen to both. Expecting Elastic to enable the robot: it has no Driver Station controls. And guessing when a control does nothing: print what the robot receives first.",
    },
    {
        'screen': _bul("Common Pitfalls (2)", [
            "Typing a field name: field_game must match a listed game exactly",
            "A crowded driver tab: put debugging cards on a separate tab",
            "Forgetting to export: a layout kept only in the app is lost with the app's data; export it and keep the file",
            "Leaving the layout unlocked in a match: one stray drag moves a widget",
        ]),
        'speak': "More pitfalls. Typing a field name: field game must match a listed game exactly. A crowded driver tab: put debugging cards on a separate tab. Forgetting to export: a layout kept only in the app is lost with the app's data, so export it and keep the file. And leaving the layout unlocked in a match: one stray drag moves a widget.",
    },
    {
        'screen': _bul("Key Takeaways", [
            "Elastic is a window onto NetworkTables topics; if a topic is missing or named differently, the widget is empty",
            "Elastic draws a field pose from a plain {x, y, degrees} array with .type set to Field2d, not from a struct; AdvantageScope reads the struct",
            "A chooser pick may arrive at <topic>/selected/tune; the Tunables API accepts that; hand-written listeners must too",
            "Elastic shows state; the Driver Station (or the simulated one) enables and selects",
            "Export the layout and keep the file; keep a small driver tab, a separate programming tab, and lock the layout",
            "When a control does nothing, log what actually arrives before changing code",
        ]),
        'speak': "Takeaways. Elastic is a window onto Network Tables topics. If a topic is missing or named differently, the widget is empty. Elastic draws a field pose from a plain x, y, degrees array with dot type set to Field two D, not from a struct. Advantage Scope reads the struct. A chooser pick may arrive at topic slash selected slash tune. The Tunables API accepts that, and hand written listeners must too. Elastic shows state, and the Driver Station, or the simulated one, enables and selects. Export the layout and keep the file. Keep a small driver tab, a separate programming tab, and lock the layout. And when a control does nothing, log what actually arrives before changing code.",
    },
    {
        'screen': _bul("Try It Yourself", [
            "Your own robot's simulation and the Elastic app; do not commit code changes you make for practice",
            "1. Start the simulation (Lesson 31.3); open Elastic, click the gear, choose localhost, confirm the bar turns green",
            "2. In + Add Widget, drag a number or boolean topic to the grid, resize it, change its title",
            "3. Find your logged pose; note whether it can be dragged as a Field (a struct cannot)",
            "4. Add the {x, y, degrees} array and the .type topic to your Drive; restart; set the widget type to Field, and set field_game, robot_width and robot_length",
            "5. Drive in simulation; swap degrees for radians once and see what happens, then fix it",
            "6. Make a Driver tab and a Debug tab; Edit > Lock Layout; try to move a widget",
            "7. Unlock, File > Export Layout into your project's folder, close and reopen with File > Open Layout",
            "8. Add the print listener for one chooser or control and read what it prints",
        ]),
        'speak': "The lesson page has steps to try, using your own robot's simulation and the Elastic app. They were not run when the lesson was written, so tell a mentor if a name differs on your version, and do not commit code changes you make for practice. One: start the simulation. Open Elastic, click the gear, choose localhost, and confirm the bar at the bottom turns green. Two: in Add Widget, find a topic your robot already publishes as a number or a boolean. Drag it to the grid, resize it, and change its title in Edit Properties. Three: find your logged pose in the list. Note whether it can be dragged onto the grid as a Field. If it is a struct, it cannot. Four: add the x, y, degrees array and the dot type topic to your Drive, as in this lesson. Restart the simulation, drag the table onto the grid, and set the widget type to Field. Set field game, robot width and robot length. Five: drive the robot in simulation and watch it move on the Field widget. Swap the array's degrees for radians once and see what happens to the heading, then fix it. Six: make a second tab named Driver with the field and two other widgets, and keep a Debug tab with the rest. Use Edit, Lock Layout, and try to move a widget. Seven: unlock, then File, Export Layout into your project's folder, close Elastic, and reopen it with File, Open Layout. Eight: add the print listener above for one chooser or control of your own and read what it prints.",
    },
]
