BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 36 &middot; NetworkTables</div>
      <h1>Dashboard Inputs, Choosers and Struct Topics</h1>
      <p class="scr-sub">Send choices in; show richer things out.</p>
    </div>''',
        "speak": 'Lesson 36.2 published numbers and read them back. Two more jobs come up on every team. The drive team wants to send a choice to the robot from a dashboard, like a speed limit or a gain to tune. And the robot wants to show richer things than one number, such as its whole position on the field. This is lesson 36.3, and it starts with something confusing in older code.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>What changed in 2027</span></li>
      <li><span class="num">2</span><span>Tunables: values a dashboard can change</span></li>
      <li><span class="num">3</span><span>Choosers with Selectable</span></li>
      <li><span class="num">4</span><span>Telemetry: sending data out</span></li>
      <li><span class="num">5</span><span>Struct topics, and which tool for which job</span></li>
    </ul></div>''',
        "speak": "Here's the plan. What changed in 2027. Tunables, which a dashboard can change. Choosers with Selectable. Telemetry, for sending data out. Then struct topics, and which tool to use for which job. One alpha note: Tunables and Telemetry are part of the 2027 alpha library, so details may still shift before the season.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Changed in 2027</h2><ul>
      <li><span class="num">1</span><span>2026: SmartDashboard.putNumber, getNumber, SendableChooser</span></li>
      <li><span class="num">2</span><span>2027 alpha 8: those classes are gone</span></li>
      <li><span class="num">3</span><span>Tunables: values a dashboard can change; information goes in</span></li>
      <li><span class="num">4</span><span>Telemetry: data your code sends out; output only</span></li>
      <li><span class="num">5</span><span>WPILib connects both to NetworkTables for you</span></li>
    </ul></div>''',
        "speak": "In 2026 and earlier, teams used Smart Dashboard put Number to show a value, get Number to read one back, and Sendable Chooser for a drop-down. Most guides, and Team 6328's deck, still teach that. In the 2027 alpha 8 library those classes are gone. W P I lib replaced them with two small tools built on Network Tables. Tunables are values a dashboard can change; information goes in. Telemetry is output only. W P I lib connects both for you.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Tunables: Imports and Class</div>
    <pre class="code"><code><span class="k">import</span> org.wpilib.tunable.<span class="t">TunableDouble</span>;
<span class="k">import</span> org.wpilib.tunable.<span class="t">Tunables</span>;</code></pre>''',
        "speak": 'A tunable is a value that lives in your code and can also be changed from a dashboard while the robot runs. The classic use is tuning: change a gain, watch the mechanism, change it again, without redeploying each time. First the two imports, the tunable double and the Tunables class.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Tunables: Shooter</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Shooter</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">TunableDouble</span> targetRpm = <span class="t">Tunables</span>.<span class="me">addDouble</span>(<span class="s">"Shooter/targetRpm"</span>, <span class="n">3000.0</span>);
    <span class="k">private</span> <span class="k">final</span> <span class="t">TunableDouble</span> kP = <span class="t">Tunables</span>.<span class="me">addDouble</span>(<span class="s">"Shooter/kP"</span>, <span class="n">0.0004</span>);

    <span class="k">public</span> <span class="k">double</span> <span class="me">getOutput</span>(<span class="k">double</span> measuredRpm)
    {
        <span class="k">double</span> error = targetRpm.<span class="me">get</span>() - measuredRpm;
        <span class="k">return</span> kP.<span class="me">get</span>() * error;
    }
}</code></pre>''',
        "speak": 'Tunables dot add Double takes a name and an initial value, creates the tunable, publishes it, and returns an object you keep in a field. Here are target R P M and k P. Your code reads the current value with get, and when someone changes the topic from a dashboard, get returns the new value from then on.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How Tunables Behave</h2><ul>
      <li><span class="num">1</span><span>The name becomes a topic: /Tunables/Shooter/targetRpm</span></li>
      <li><span class="num">2</span><span>The framework applies dashboard changes once per loop</span></li>
      <li><span class="num">3</span><span>Factories: addBoolean, addInt, addLong, addFloat, addDouble, addValue</span></li>
      <li><span class="num">4</span><span>Your code can change one too: set(value)</span></li>
      <li><span class="num">5</span><span>Restart: back to the initial value in your code</span></li>
    </ul></div>''',
        "speak": 'The name becomes a topic under slash Tunables, so these live at slash Tunables slash Shooter slash target R P M, and slash Tunables slash Shooter slash k P. The framework applies dashboard changes once per loop; you call nothing. There is one factory for each common type, and set changes a tunable from code. A tunable keeps its value only while the program runs. After a restart it starts from the initial value, so write the number you like back into your code.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Chooser: Selectable</div>
    <pre class="code"><code><span class="k">import</span> org.wpilib.tunable.<span class="t">Selectable</span>;
<span class="k">import</span> org.wpilib.tunable.<span class="t">Tunables</span>;

<span class="k">public</span> <span class="k">class</span> <span class="t">DriveSettings</span>
{
    <span class="k">public</span> <span class="k">enum</span> <span class="t">DriveMode</span> { ARCADE, CURVATURE }

    <span class="k">private</span> <span class="k">final</span> <span class="t">Selectable</span>&lt;<span class="t">DriveMode</span>&gt; driveMode = <span class="k">new</span> <span class="t">Selectable</span>&lt;&gt;();

    <span class="k">public</span> <span class="t">DriveSettings</span>()
    {
        driveMode.<span class="me">addDefault</span>(<span class="s">"Arcade"</span>, <span class="t">DriveMode</span>.ARCADE);
        driveMode.<span class="me">add</span>(<span class="s">"Curvature"</span>, <span class="t">DriveMode</span>.CURVATURE);
        <span class="t">Tunables</span>.<span class="me">publish</span>(<span class="s">"DriveMode"</span>, driveMode);
    }

    <span class="k">public</span> <span class="t">DriveMode</span> <span class="me">getMode</span>()
    {
        <span class="k">return</span> driveMode.<span class="me">getSelected</span>();
    }
}</code></pre>''',
        "speak": "A chooser is a tunable that offers a list of named options and remembers which one is selected. W P I lib's class is Selectable, and an enum is a good fit. Add Default adds an option and marks it as the default, and add adds another. Tunables dot publish puts the chooser on Network Tables under slash Tunables slash Drive Mode. Get Selected returns the chosen value.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Selectable Details</h2><ul>
      <li><span class="num">1</span><span>A dashboard shows a drop-down</span></li>
      <li><span class="num">2</span><span>Nothing chosen: getSelected() returns the default</span></li>
      <li><span class="num">3</span><span>No default either: it returns null</span></li>
      <li><span class="num">4</span><span>So always call addDefault for one option</span></li>
      <li><span class="num">5</span><span>onChange(mode -&gt; ...): react to a choice, one listener at a time</span></li>
    </ul></div>''',
        "speak": 'A dashboard shows a drop-down, and when the drive team picks Curvature, get Selected returns Drive Mode dot Curvature. If nothing has been chosen, you get the default. If there is no default either, it returns null, so always add a default. You can also react as it happens with on Change, one listener at a time.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where Did the Auto Chooser Go?</h2><ul>
      <li><span class="num">1</span><span>2026: an autonomous routine chooser</span></li>
      <li><span class="num">2</span><span>2027: the drive team picks from the Driver Station opmode list</span></li>
      <li><span class="num">3</span><span>Lessons 25.7 and 31.4</span></li>
      <li><span class="num">4</span><span>Selectable is for other choices: drive style, practice routine</span></li>
    </ul></div>''',
        "speak": "You may notice the most common 2026 chooser, the autonomous routine chooser, is missing. In 2027 the drive team picks the autonomous routine from the Driver Station's list of opmodes, from lessons 25.7 and 31.4, so a chooser is no longer needed for that. Selectable is for other choices, such as a drive style or which practice routine to run.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Telemetry: Sending Data Out</div>
    <pre class="code"><code><span class="t">Telemetry</span>.<span class="me">log</span>(<span class="s">"Shooter/rpm"</span>, measuredRpm);
<span class="t">Telemetry</span>.<span class="me">log</span>(<span class="s">"Shooter/atSpeed"</span>, atSpeed);
<span class="t">Telemetry</span>.<span class="me">log</span>(<span class="s">"Arm/height"</span>, <span class="t">Meters</span>.<span class="me">of</span>(<span class="n">0.5</span>));</code></pre>''',
        "speak": 'For values that only flow out of the robot, use Telemetry. You create and keep no objects. You give it a name and a value. Call it from your loop. The values appear under slash Telemetry, so the first is slash Telemetry slash Shooter slash R P M. It understands the measures from Chapter 34: Meters of point five arrives as point five, with the unit stored alongside. Like a publisher, it only sends changes.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Output or Input?</h2><ul>
      <li><span class="num">1</span><span>Goes to the dashboard: Telemetry</span></li>
      <li><span class="num">2</span><span>Can be changed from the dashboard: a tunable</span></li>
      <li><span class="num">3</span><span>Telemetry has log for booleans, numbers, strings, arrays, objects</span></li>
    </ul></div>''',
        "speak": 'The rule is short. If the value goes to the dashboard, use Telemetry. If it can be changed from the dashboard, use a tunable. Telemetry has a log method for booleans, the number types, strings, arrays of these, and whole objects.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Struct Topics</h2><ul>
      <li><span class="num">1</span><span>Old way: a double[] with x, y and degrees</span></li>
      <li><span class="num">2</span><span>Every reader must remember the order and the unit</span></li>
      <li><span class="num">3</span><span>A struct is a fixed binary layout for an object</span></li>
      <li><span class="num">4</span><span>Pose2d.struct, Translation2d.struct, Rotation2d.struct, Transform2d.struct</span></li>
    </ul></div>''',
        "speak": "Lesson 36.1 listed the basic types. A robot position has three numbers. The old way to publish one was a double array holding x, y and degrees, and every reader had to remember the order and the unit. Struct topics are better. A struct is a fixed binary layout for an object, and W P I lib's geometry classes know how to turn themselves into one. Each has a field called struct: Pose two D dot struct, and so on.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Struct Topics: Imports</div>
    <pre class="code"><code><span class="k">import</span> org.wpilib.math.geometry.<span class="t">Pose2d</span>;
<span class="k">import</span> org.wpilib.math.geometry.<span class="t">Rotation2d</span>;
<span class="k">import</span> org.wpilib.networktables.<span class="t">NetworkTable</span>;
<span class="k">import</span> org.wpilib.networktables.<span class="t">NetworkTableInstance</span>;
<span class="k">import</span> org.wpilib.networktables.<span class="t">StructPublisher</span>;
<span class="k">import</span> org.wpilib.networktables.<span class="t">StructSubscriber</span>;</code></pre>''',
        "speak": 'You pass the struct when you get the topic. First the imports: Pose two D, Rotation two D, the table and instance, and the struct publisher and subscriber.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Struct Topics: Publish and Subscribe</div>
    <pre class="code"><code><span class="t">NetworkTable</span> table = <span class="t">NetworkTableInstance</span>.<span class="me">getDefault</span>().<span class="me">getTable</span>(<span class="s">"Vision"</span>);

<span class="t">StructPublisher</span>&lt;<span class="t">Pose2d</span>&gt; posePub = table.<span class="me">getStructTopic</span>(<span class="s">"robotPose"</span>, <span class="t">Pose2d</span>.struct).<span class="me">publish</span>();
posePub.<span class="me">set</span>(<span class="k">new</span> <span class="t">Pose2d</span>(<span class="n">2.5</span>, <span class="n">4.0</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>)));

<span class="t">StructSubscriber</span>&lt;<span class="t">Pose2d</span>&gt; poseSub = table.<span class="me">getStructTopic</span>(<span class="s">"robotPose"</span>, <span class="t">Pose2d</span>.struct).<span class="me">subscribe</span>(<span class="k">new</span> <span class="t">Pose2d</span>());
<span class="t">Pose2d</span> latest = poseSub.<span class="me">get</span>();</code></pre>''',
        "speak": "Get Struct Topic takes a name and Pose two D dot struct. The publisher takes a real Pose two D, and the subscriber returns one, not an array. Network Tables announces the struct's layout to every client, so a dashboard like Advantage Scope can decode the topic and draw the robot on a field.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More About Structs</h2><ul>
      <li><span class="num">1</span><span>A list of poses: getStructArrayTopic("targets", Pose2d.struct)</span></li>
      <li><span class="num">2</span><span>StructArrayPublisher&lt;Pose2d&gt; takes a Pose2d[]</span></li>
      <li><span class="num">3</span><span>Telemetry.log("Odometry/pose", pose) does it with no setup</span></li>
      <li><span class="num">4</span><span>WPILib uses a struct for ControlWord in /DriverStation</span></li>
    </ul></div>''',
        "speak": 'A list of poses uses a struct array topic, with a Struct Array Publisher that takes a Pose two D array. Telemetry does the same for you: because Pose two D is a struct, Telemetry dot log Odometry slash pose publishes a struct topic with no setup. W P I lib itself uses a struct topic for the Control Word in the Driver Station table.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Which Tool for Which Job</h2><ul>
      <li><span class="num">1</span><span>Show a value: Telemetry.log(name, value)</span></li>
      <li><span class="num">2</span><span>Let a dashboard change a value: Tunables.add... and get()</span></li>
      <li><span class="num">3</span><span>A list of choices: Selectable and Tunables.publish</span></li>
      <li><span class="num">4</span><span>A coprocessor, or an exact topic name: publishers and subscribers from 36.2</span></li>
    </ul></div>''',
        "speak": 'Which tool for which job. To show a value on a dashboard, call Telemetry log. To let a dashboard change a value, create a tunable and read it with get. To offer a list of choices, build a Selectable and publish it. To talk to a coprocessor, or when the topic name has to be exact, use the publishers and subscribers from lesson 36.2, with struct topics for geometry.',
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Copying SmartDashboard code from a 2026 guide</li>
      <li><span class="check">!</span>Not keeping the tunable in a field</li>
      <li><span class="check">!</span>Expecting a tuned value to survive a restart</li>
      <li><span class="check">!</span>A chooser with no default</li>
      <li><span class="check">!</span>A double[] for a pose</li>
      <li><span class="check">!</span>Letting any client change anything</li>
    </ul></div>''',
        "speak": 'Six pitfalls. Copying Smart Dashboard code from a 2026 guide; it is not in alpha 8. Not keeping the tunable; read it with get every loop, since reading once never sees a change. Expecting a tuned value to survive a restart. A chooser with no default. A double array for a pose. And letting any client change anything: any dashboard can change a tunable, so keep match-critical settings in code.',
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>SmartDashboard and SendableChooser are replaced by Tunables and Telemetry.</li>
      <li><span class="check">&#10003;</span>Tunables.addDouble(name, initial) returns a TunableDouble; get() includes dashboard changes.</li>
      <li><span class="check">&#10003;</span>Selectable: addDefault, add, Tunables.publish, getSelected(); autonomous uses opmodes.</li>
      <li><span class="check">&#10003;</span>Telemetry.log(name, value) sends out under /Telemetry; understands measures, arrays, structs.</li>
      <li><span class="check">&#10003;</span>A struct topic carries a whole object, such as Pose2d.struct.</li>
    </ul></div>''',
        "speak": 'To recap. In 2027, Smart Dashboard and Sendable Chooser are replaced by Tunables, going in, and Telemetry, going out. Tunables dot add Double returns an object whose get includes dashboard changes. A Selectable is a chooser, and autonomous routines use opmodes instead. Telemetry log sends values out and understands measures, arrays and structs. And a struct topic carries a whole object like a Pose two D.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add a tunable speedLimit and a Selectable mode to Robot.java</span></li>
      <li><span class="num">2</span><span>Print limit and mode once a second; Telemetry.log the loop count</span></li>
      <li><span class="num">3</span><span>Change speedLimit to 0.8 in the NetworkTables window</span></li>
      <li><span class="num">4</span><span>Change the mode to Fast</span></li>
      <li><span class="num">5</span><span>Telemetry.log a Pose2d: it appears as a struct topic</span></li>
    </ul></div>''',
        "speak": 'The lesson page has a checklist. Add a tunable speed limit and a Selectable mode to your robot, print them once a second, and log the loop count with Telemetry. In the Network Tables window, change the speed limit to point eight, and watch the console follow. Change the mode to Fast. Then log a Pose two D and see it appear as a struct topic. Next up, lesson 36.4: Network Tables on the network.',
    },
]
