BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 36 &middot; NetworkTables</div>
      <h1>What NetworkTables Is</h1>
      <p class="scr-sub">Sharing values between robot, dashboard and camera.</p>
    </div>''',
        "speak": "Welcome to chapter 36, Network Tables. A robot is more than one computer. The Systemcore runs your robot program, the driver laptop runs a dashboard, and a small coprocessor might run a camera program. They all need to share numbers. Network Tables is W P I lib's way of sharing them. This is lesson 36.1.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Publish and subscribe</span></li>
      <li><span class="num">2</span><span>One server, many clients</span></li>
      <li><span class="num">3</span><span>Tables, topics and paths</span></li>
      <li><span class="num">4</span><span>Types, timestamps, and topics that come and go</span></li>
      <li><span class="num">5</span><span>WPILib's own tables, and how to look at them</span></li>
    </ul></div>''',
        "speak": "Here's the plan. The publish and subscribe idea. The server and its clients. How topic names work like file paths. Value types and timestamps, and why topics come and go. Then the tables W P I lib publishes for you, and how to look at them without writing any code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Publish and Subscribe</h2><ul>
      <li><span class="num">1</span><span>Nobody calls anybody else</span></li>
      <li><span class="num">2</span><span>A publisher writes a value to a named place</span></li>
      <li><span class="num">3</span><span>A subscriber to that place receives it</span></li>
      <li><span class="num">4</span><span>The camera program does not need to know the robot exists</span></li>
    </ul></div>''',
        "speak": 'Network Tables is a publish-subscribe system. Nobody calls anybody else. One program publishes a value to a named place, and any program that is interested subscribes to that place and receives the value. A camera program might publish yaw and distance. The robot program subscribes and reads them every loop. The camera never needs to know the robot exists.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Four Words to Keep Apart</h2><ul>
      <li><span class="num">1</span><span>Topic: a named data channel, with one data type</span></li>
      <li><span class="num">2</span><span>Publisher: creates a topic and sends timestamped values</span></li>
      <li><span class="num">3</span><span>Subscriber: receives the values sent to a topic</span></li>
      <li><span class="num">4</span><span>Entry: a publisher and a subscriber for one topic in one object</span></li>
    </ul></div>''',
        "speak": 'Keep four words apart. A topic is a named data channel, such as slash Shooter slash R P M, and it has one data type while it exists. A publisher creates a topic and sends timestamped values. A subscriber receives them. And an entry is a publisher and a subscriber for the same topic in one object. A subscriber can even subscribe before anyone publishes; it just gets nothing yet.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Server, Many Clients</h2><ul>
      <li><span class="num">1</span><span>One server; any number of clients</span></li>
      <li><span class="num">2</span><span>Clients only talk to the server</span></li>
      <li><span class="num">3</span><span>On a robot, your robot program is the server</span></li>
      <li><span class="num">4</span><span>The server keeps the last value of every topic</span></li>
      <li><span class="num">5</span><span>In simulation the server runs on your laptop: use localhost</span></li>
    </ul></div>''',
        "speak": 'There is one server and any number of clients, and clients only talk to the server. On a robot, your robot program is the server. When a coprocessor publishes a value, it goes to the robot program first, which passes it on to everyone subscribed, including the dashboard. The server also keeps the last value of every topic, so a late dashboard still gets the latest number. In simulation the server runs on your laptop, so a dashboard pointed at local host sees your robot.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Topics Look Like File Paths</div>
    <pre class="code"><code>/Shooter/rpm
/Shooter/atSpeed
/Intake/rollerSpeed
/Intake/Left/current</code></pre>''',
        "speak": "Topic names look like the paths of files. A topic is like a file, and a table is like a folder that groups topics. Slash Shooter slash R P M, slash Shooter slash at Speed, slash Intake slash roller Speed, and slash Intake slash Left slash current. A name that starts with a slash is the topic's absolute name.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Default Instance</div>
    <pre class="code"><code><span class="t">NetworkTableInstance</span> inst = <span class="t">NetworkTableInstance</span>.<span class="me">getDefault</span>();
<span class="t">NetworkTable</span> shooter = inst.<span class="me">getTable</span>(<span class="s">"Shooter"</span>);

<span class="t">DoubleTopic</span> rpmTopic = shooter.<span class="me">getDoubleTopic</span>(<span class="s">"rpm"</span>);
<span class="t">DoubleTopic</span> sameTopic = inst.<span class="me">getDoubleTopic</span>(<span class="s">"/Shooter/rpm"</span>);</code></pre>''',
        "speak": 'In Java, the top of everything is the Network Table Instance, and robot code uses the one that already exists: the default instance. Get Table Shooter just remembers the prefix slash Shooter. So the two topics at the bottom are the same topic, one named relative to the table, the other by its full absolute path.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Tables Are Prefixes</h2><ul>
      <li><span class="num">1</span><span>getTable("Shooter") remembers the prefix /Shooter</span></li>
      <li><span class="num">2</span><span>getSubTable("Left") is /Shooter/Left</span></li>
      <li><span class="num">3</span><span>A table cannot be published empty</span></li>
      <li><span class="num">4</span><span>A table shows on a dashboard only while topics are inside it</span></li>
    </ul></div>''',
        "speak": 'A table can contain other tables. Get Sub Table Left on the shooter table is slash Shooter slash Left. There is no way to publish an empty table; a table appears on a dashboard only while there are topics inside it.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Cleaning Up Names</div>
    <pre class="code"><code><span class="t">System</span>.out.<span class="me">println</span>(<span class="t">NetworkTable</span>.<span class="me">normalizeKey</span>(<span class="s">"Shooter//rpm"</span>));
<span class="t">System</span>.out.<span class="me">println</span>(<span class="t">NetworkTable</span>.<span class="me">getHierarchy</span>(<span class="s">"/vision/yawDegrees"</span>));</code></pre>''',
        "speak": 'Network Tables cleans up names with doubled slashes or no leading slash. Normalize Key turns Shooter, double slash, R P M into slash Shooter slash R P M. And Get Hierarchy lists every table and topic name along a path, from the root down.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">What It Prints</div>
    <pre class="code"><code>/Shooter/rpm
[/, /vision, /vision/yawDegrees]</code></pre>''',
        "speak": 'Here is the output. The cleaned name, and then the hierarchy for slash vision slash yaw Degrees: the root, slash vision, and the full topic path.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Types of Values</h2><ul>
      <li><span class="num">1</span><span>One type per topic, chosen by the first publisher</span></li>
      <li><span class="num">2</span><span>boolean, integer, float, double, string, arrays, raw bytes</span></li>
      <li><span class="num">3</span><span>The type is in the class name: DoubleTopic, BooleanTopic, StringTopic</span></li>
      <li><span class="num">4</span><span>Two publishers, two types: the first one wins</span></li>
    </ul></div>''',
        "speak": 'A topic holds one type of data, chosen by whoever publishes it first. The types are boolean, integer, float, double, string, arrays of those, and raw bytes. Each Java class has the type in its name, like Double Topic or Boolean Topic. If two publishers use the same name with different types, the first one wins. That is a common reason a value never shows up. Lesson 36.3 adds struct topics, which carry whole objects.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Timestamps</h2><ul>
      <li><span class="num">1</span><span>Every value is stamped when it is published</span></li>
      <li><span class="num">2</span><span>Server and client clocks are kept in sync</span></li>
      <li><span class="num">3</span><span>2027 timestamps are in nanoseconds</span></li>
      <li><span class="num">4</span><span>Older guides say microseconds</span></li>
    </ul></div>''',
        "speak": "Every value is stamped with the time it was published, and Network Tables keeps the clocks of the server and its clients in sync. So a robot program can tell roughly when a coprocessor's measurement was taken. In the 2027 library the timestamps are in nanoseconds; older guides say microseconds.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Topics Come and Go</h2><ul>
      <li><span class="num">1</span><span>Normal topic: exists only while someone publishes it</span></li>
      <li><span class="num">2</span><span>Camera reboots: its topics vanish until it returns</span></li>
      <li><span class="num">3</span><span>Retained: stays, with its last value, while the server runs</span></li>
      <li><span class="num">4</span><span>Persistent: also saved to a file, survives a restart</span></li>
    </ul></div>''',
        "speak": 'By default a topic exists only while someone is publishing it. When the last publisher goes away, the topic disappears. If a camera program reboots, its topics vanish until it comes back. A retained topic stays, with its last value, as long as the server runs. A persistent topic also saves its value to a file, so it survives a restart. Both are meant for settings, such as a choice the drive team made.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">WPILib's Own Tables</h2><ul>
      <li><span class="num">1</span><span>/DriverStation: GameData, EventName, MatchNumber, IsRedAlliance</span></li>
      <li><span class="num">2</span><span>/Telemetry: values your code sends to dashboards (36.3)</span></li>
      <li><span class="num">3</span><span>/Tunables: values a dashboard can change (36.3)</span></li>
      <li><span class="num">4</span><span>2026 and older: /SmartDashboard, /LiveWindow, /FMSInfo</span></li>
      <li><span class="num">5</span><span>Keep your own tables, such as /Shooter, separate</span></li>
    </ul></div>''',
        "speak": "Your robot already publishes some topics before you write any code. Slash Driver Station holds match information. Slash Telemetry and slash Tunables hold values for dashboards, which lesson 36.3 covers. Older guides mention slash Smart Dashboard, slash Live Window and slash F M S Info, but those are from 2026 and earlier. Keep your own tables, such as slash Shooter, separate from W P I lib's.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Seeing NetworkTables</h2><ul>
      <li><span class="num">1</span><span>Simulation GUI: the NetworkTables window shows the whole tree</span></li>
      <li><span class="num">2</span><span>OutlineViewer, Glass, AdvantageScope and Elastic are all clients</span></li>
      <li><span class="num">3</span><span>When a value looks wrong, look at what was actually published</span></li>
    </ul></div>''',
        "speak": "You can look at what is published without writing any code. The Network Tables window of the Simulation G U I shows the whole tree. W P I lib's Outline Viewer, and the dashboards Glass, Advantage Scope and Elastic, all read the same data, because they are all Network Tables clients. When a value looks wrong, a dashboard shows you the other side of the conversation.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Keep Your Publishers Alive</h2><ul>
      <li><span class="num">1</span><span>They work only while the Java object exists</span></li>
      <li><span class="num">2</span><span>Created inside a method, then out of scope: can be cleaned up</span></li>
      <li><span class="num">3</span><span>The topic then stops</span></li>
      <li><span class="num">4</span><span>Store them in fields that live as long as the program</span></li>
    </ul></div>''',
        "speak": 'One more thing. Publishers, subscribers and entries only work while the Java object exists. If you create one inside a method and let it go out of scope, it can be cleaned up and the topic stops. The fix is simple: store them in fields. Lesson 36.2 shows how.',
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Thinking clients talk to each other</li>
      <li><span class="check">!</span>Mixing up relative and absolute names</li>
      <li><span class="check">!</span>Publishing one name with two types</li>
      <li><span class="check">!</span>Expecting a value to outlive its publisher</li>
      <li><span class="check">!</span>Copying old table names like /SmartDashboard</li>
      <li><span class="check">!</span>Using a table as storage</li>
    </ul></div>''',
        "speak": 'Six pitfalls. Thinking clients talk to each other; everything goes through the robot program. Mixing up relative and absolute names; a name without a leading slash is relative to a table. Publishing one name with two types. Expecting a value to stay after its publisher stops. Copying old table names from 2026 guides. And using a table as storage; it shares the current value, and is not a log.',
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Publish-subscribe: publishers write to topics, subscribers read them.</li>
      <li><span class="check">&#10003;</span>The robot program is the server; dashboards and coprocessors are clients.</li>
      <li><span class="check">&#10003;</span>Topic names are paths; a NetworkTable is a folder that supplies a prefix.</li>
      <li><span class="check">&#10003;</span>One type per topic; values are timestamped; ordinary topics vanish with their publisher.</li>
      <li><span class="check">&#10003;</span>Your robot already publishes /DriverStation, /Telemetry and /Tunables.</li>
    </ul></div>''',
        "speak": 'To recap. Network Tables shares values with publish and subscribe. The robot program is the server, and clients talk only to it. Topic names are paths, and a Network Table object supplies a prefix. A topic has one type, values are timestamped, and ordinary topics vanish with their last publisher. And your robot already publishes Driver Station, Telemetry and Tunables.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Simulate Robot Code, with the Simulation GUI</span></li>
      <li><span class="num">2</span><span>Open the NetworkTables window and expand DriverStation</span></li>
      <li><span class="num">3</span><span>Look for Telemetry and Tunables: they may be empty</span></li>
      <li><span class="num">4</span><span>Write one topic as a path and name its table</span></li>
      <li><span class="num">5</span><span>Optional: Glass, with localhost as the Team/IP</span></li>
    </ul></div>''',
        "speak": 'The lesson page has a checklist, and it needs no new code. Run simulation, open the Network Tables window, and expand Driver Station. Look for Telemetry and Tunables, which may be empty for now. Pick one topic, write its path, and work out which table it lives in. Optionally, point Glass at local host and see the same tree. Next up, lesson 36.2: publishers and subscribers.',
    },
]
