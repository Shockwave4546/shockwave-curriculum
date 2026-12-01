BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 40 &middot; Robot Alerts</div>
      <h1>Alerts and Severity Levels</h1>
      <p class="scr-sub">How the robot tells people something is wrong, and keeps telling them.</p>
    </div>''',
        "speak": "Chapter 35 taught the robot to watch the clock. This chapter is about how the robot tells people that something is wrong. An encoder unplugged itself. A motor is overheating. The autonomous file failed to load. Lesson 40.1 introduces the Alert class and its three severity levels.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Why println is not enough</span></li>
      <li><span class="num">2</span><span>What an Alert is</span></li>
      <li><span class="num">3</span><span>Creating one: id, text, level</span></li>
      <li><span class="num">4</span><span>The three levels</span></li>
      <li><span class="num">5</span><span>Turning it on and off with set</span></li>
      <li><span class="num">6</span><span>What the drive team sees</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Why printing to the console fails for a fault that lasts. What an alert is. How to create one. The three severity levels. How to switch an alert on and off with one line per loop. And what the drive team actually sees, in what order.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Beyond the Console</h2><ul>
      <li><span class="num">1</span><span>println prints once, into a console that scrolls</span></li>
      <li><span class="num">2</span><span>In a match, nobody is reading the console</span></li>
      <li><span class="num">3</span><span>W P I lib: the console suits instantaneous messages</span></li>
      <li><span class="num">4</span><span>A fault that persists needs something that persists</span></li>
    </ul></div>''',
        "speak": "The obvious tool is print line. It prints once, into a console that scrolls, and in a match nobody is reading the console. W P I lib's own documentation says the Driver Station console is for instantaneous messages, and that the risk of missing important ones makes it a poor way to report a fault that persists. For that, W P I lib has the Alert class.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What an Alert Is</h2><ul>
      <li><span class="num">1</span><span>A message with two states: active and inactive</span></li>
      <li><span class="num">2</span><span>Active: the problem exists, show it</span></li>
      <li><span class="num">3</span><span>An active alert stays until your code deactivates it</span></li>
      <li><span class="num">4</span><span>Shown on the Driver Station, and in the Simulation GUI</span></li>
      <li><span class="num">5</span><span>import org.wpilib.util.Alert;</span></li>
    </ul></div>''',
        "speak": "An alert is a message with two states. Active means the problem exists, so show it. Inactive means nothing to show. Your code decides which, and an active alert stays on screen until your code deactivates it. It can appear on the F I R S T Driver Station, and in simulation it shows in the Simulation GUI. The class lives in org dot wpilib dot util.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">2026 Names Are Gone</h2><ul>
      <li><span class="num">1</span><span>2026: edu.wpi.first.wpilibj.Alert</span></li>
      <li><span class="num">2</span><span>2026: AlertType.kError, kWarning, kInfo</span></li>
      <li><span class="num">3</span><span>2027: org.wpilib.util.Alert</span></li>
      <li><span class="num">4</span><span>2027: Alert.Level.HIGH, MEDIUM, LOW</span></li>
      <li><span class="num">5</span><span>Team 6328's deck still uses the 2026 names</span></li>
    </ul></div>''',
        "speak": "A warning about old examples. In 2026 code, the class was in the edu wpi first package, and the levels were called k Error, k Warning and k Info. Team 6328's deck still uses those. They do not exist in 2027, which is what this lesson uses. In 2027 the levels are high, medium and low.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Creating an Alert</div>
    <pre class="code"><code><span class="t">Alert</span> encoderAlert = <span class="k">new</span> <span class="t">Alert</span>(<span class="s">"armEncoder"</span>, <span class="s">"Arm encoder disconnected"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.HIGH);</code></pre>''',
        "speak": "Creating an alert takes one line. A new alert, with an id, a text, and a level. The id is armEncoder, the text is Arm encoder disconnected, and the level is high.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Three Arguments</h2><ul>
      <li><span class="num">1</span><span>id: short name for the code, should be unique</span></li>
      <li><span class="num">2</span><span>text: the message people read when active</span></li>
      <li><span class="num">3</span><span>level: how urgent, one of three values</span></li>
      <li><span class="num">4</span><span>id and text are both Strings: swapping them compiles</span></li>
    </ul></div>''',
        "speak": "The three arguments, in this order. The id is a short name for the code, not for people, and it should be unique. The text is the message people read when the alert is active. The level is how urgent the problem is. Both id and text are strings, so swapping them compiles fine, and puts the short id on the Driver Station where the sentence should be. Check the order every time.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A New Alert Starts Inactive</h2><ul>
      <li><span class="num">1</span><span>Creating it shows nothing</span></li>
      <li><span class="num">2</span><span>It appears only when your code calls set(true)</span></li>
    </ul></div>''',
        "speak": "One more rule. A new alert starts inactive. Creating it shows nothing at all. The alert appears only when your code calls set with true.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Three Levels</h2><ul>
      <li><span class="num">1</span><span>HIGH: red X, shown first. Seriously affects the robot. Example: a drive motor controller gone from the CAN bus</span></li>
      <li><span class="num">2</span><span>MEDIUM: yellow !, shown second. Could affect the robot. Example: low battery</span></li>
      <li><span class="num">3</span><span>LOW: blue i, shown last. Unlikely to affect the robot. Example: practice autonomous selected</span></li>
    </ul></div>''',
        "speak": "Three levels. High shows a red X, and is displayed first. Use it for problems that will seriously affect the robot's functionality, such as a drive motor controller that has disappeared from the CAN bus. Medium shows a yellow exclamation mark, and could affect the robot, such as a low battery. Low shows a blue i, for problems unlikely to affect the robot, such as the practice autonomous being selected.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Levels Are Not Decoration</h2><ul>
      <li><span class="num">1</span><span>The level sets the order of the list</span></li>
      <li><span class="num">2</span><span>It sets how loudly the alert asks for attention</span></li>
      <li><span class="num">3</span><span>Older guides call them error, warning and info</span></li>
      <li><span class="num">4</span><span>Mark everything HIGH and drivers learn to ignore HIGH</span></li>
    </ul></div>''',
        "speak": "The level is not decoration. It controls the order of the list, and how loudly the alert asks for attention. These three correspond to what older guides call error, warning and info. A team that marks everything high has taught its drivers to ignore high.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Turning an Alert On and Off</div>
    <pre class="code"><code>encoderAlert.<span class="me">set</span>(<span class="k">true</span>);      <span class="c">// now active: people can see it</span>
<span class="k">boolean</span> on = encoderAlert.<span class="me">get</span>();   <span class="c">// true</span>
encoderAlert.<span class="me">set</span>(<span class="k">false</span>);     <span class="c">// now inactive: it disappears</span></code></pre>''',
        "speak": "Set with a boolean activates or deactivates an alert, and get tells you whether it is active. Set true makes it active, so people can see it. Get returns true. Set false makes it inactive, and it disappears.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">State the Condition</h2><ul>
      <li><span class="num">1</span><span>Do not call set(true) and set(false) in separate places</span></li>
      <li><span class="num">2</span><span>State the condition, hand it to set once per loop</span></li>
      <li><span class="num">3</span><span>Create the Alert once, as a field</span></li>
      <li><span class="num">4</span><span>Repeating the same value is safe</span></li>
    </ul></div>''',
        "speak": "You almost never call set true and set false in separate places. Instead you state the condition, and hand it to set once per loop. The alert is created once, as a field. After that, repeating the same value is safe, because W P I lib's documentation says calling set many times with the same value does not affect the order alerts are displayed.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">An Arm With an Alert</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Arm</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">ArmEncoder</span> encoder = <span class="k">new</span> <span class="t">ArmEncoder</span>(<span class="n">2</span>);
    <span class="k">private</span> <span class="k">final</span> <span class="t">Alert</span> encoderAlert =
        <span class="k">new</span> <span class="t">Alert</span>(<span class="s">"armEncoder"</span>, <span class="s">"Arm encoder disconnected"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.HIGH);

    <span class="c">// Called once every loop</span>
    <span class="k">public</span> <span class="k">void</span> periodic()
    {
        encoderAlert.<span class="me">set</span>(!encoder.<span class="me">isConnected</span>());
    }
}</code></pre>''',
        "speak": "Here is a subsystem that raises a high alert whenever its encoder is unplugged. Arm Encoder and its is connected method are invented for this lesson. The alert is a field, created once. Then periodic only asks the question. Is the encoder missing? While it is unplugged the alert is on, and a loop after it is plugged back in, the alert is off. No if, and no bookkeeping.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What the Drive Team Sees</h2><ul>
      <li><span class="num">1</span><span>Only active alerts are listed</span></li>
      <li><span class="num">2</span><span>Ordered by level first: HIGH, MEDIUM, LOW</span></li>
      <li><span class="num">3</span><span>Within a level, the most recently activated is first</span></li>
      <li><span class="num">4</span><span>Level decides the order, not time</span></li>
    </ul></div>''',
        "speak": "Only active alerts are listed. They are ordered by level first, high then medium then low, and within a level the most recently activated alert comes first. Newer and more critical alerts are at the top.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">An Example Timeline</h2><ul>
      <li><span class="num">1</span><span>10 s: LOW, Practice autonomous selected</span></li>
      <li><span class="num">2</span><span>20 s: MEDIUM, Battery below 12 V</span></li>
      <li><span class="num">3</span><span>30 s: HIGH, Arm encoder disconnected</span></li>
      <li><span class="num">4</span><span>List: HIGH encoder, MEDIUM battery, LOW practice</span></li>
      <li><span class="num">5</span><span>A second MEDIUM at 40 s sits above the battery alert, below HIGH</span></li>
    </ul></div>''',
        "speak": "Suppose three alerts become active in the pit. At ten seconds, a low practice message. At twenty, a medium battery alert. At thirty, a high encoder alert. The list, top to bottom, is the high encoder alert, the medium battery alert, then the low practice message. A second medium alert at forty seconds would sit above the battery alert, and still below the high one.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">In the Simulation GUI</h2><ul>
      <li><span class="num">1</span><span>Alerts window: under the DS menu, hidden until opened</span></li>
      <li><span class="num">2</span><span>Active alerts grouped under High, Medium and Low</span></li>
      <li><span class="num">3</span><span>Says No active alerts when the list is empty</span></li>
    </ul></div>''',
        "speak": "The Simulation GUI has the same idea. Its Alerts window is under the D S menu, and hidden until you open it. It groups the active alerts under High, Medium and Low headings, and says no active alerts when the list is empty.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Alerts Versus println</h2><ul>
      <li><span class="num">1</span><span>println: once, at one moment. Alert: the current state</span></li>
      <li><span class="num">2</span><span>println has no urgency. An Alert has a level</span></li>
      <li><span class="num">3</span><span>println never clears. An Alert clears when the condition ends</span></li>
      <li><span class="num">4</span><span>Keep println for debugging while you work</span></li>
    </ul></div>''',
        "speak": "Alerts versus print line. A print line happens once. An alert describes the current state, and is on exactly as long as the condition is true. A printed line has no urgency, while an alert has a level. And a printed line never clears, while an alert clears itself the loop after the condition ends. Keep print line for debugging while you work.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Swapping id and text: both Strings, it compiles</li>
      <li><span class="check">!</span>Using the 2026 names: AlertType, kError, edu.wpi.first</li>
      <li><span class="check">!</span>Expecting a new alert to show: it starts inactive</li>
      <li><span class="check">!</span>Only ever calling set(true): it never turns off</li>
      <li><span class="check">!</span>Marking everything HIGH</li>
      <li><span class="check">!</span>println for a fault that lasts</li>
    </ul></div>''',
        "speak": "Six pitfalls. Swapping id and text. Using the 2026 names, which do not exist in 2027. Expecting a new alert to show, when it starts inactive. Only ever calling set true, as in if fault then set true, which turns on and never turns off. Pass the condition itself instead. Marking everything high. And using print line for a fault that lasts.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>An Alert is a persistent message, active or inactive: it replaces println for faults that last.</li>
      <li><span class="check">&#10003;</span>new Alert(id, text, level): level is HIGH (red X), MEDIUM (yellow !) or LOW (blue i).</li>
      <li><span class="check">&#10003;</span>A new alert starts inactive: set(true) shows it, set(false) hides it, get() reads it.</li>
      <li><span class="check">&#10003;</span>Create it once as a field; pass the condition to set every loop.</li>
      <li><span class="check">&#10003;</span>Ordered by level first, then newest first within a level.</li>
      <li><span class="check">&#10003;</span>2026 AlertType names are gone; 2027 uses Alert.Level.</li>
    </ul></div>''',
        "speak": "To recap. An alert is a persistent message that is either active or inactive, which is why it replaces print line for faults that last. The constructor is id, text, level. A new alert starts inactive, and set shows or hides it. Create it once as a field, then pass the condition to set every loop. Active alerts are ordered by level, then newest first. And 2027 uses Alert dot Level, not the 2026 names.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Three Alerts</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">final</span> <span class="t">Timer</span> demoTimer = <span class="t">Timer</span>.<span class="me">createStarted</span>();
<span class="k">private</span> <span class="k">final</span> <span class="t">Alert</span> demoLow = <span class="k">new</span> <span class="t">Alert</span>(<span class="s">"demoLow"</span>, <span class="s">"Demo: low alert"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.LOW);
<span class="k">private</span> <span class="k">final</span> <span class="t">Alert</span> demoMedium = <span class="k">new</span> <span class="t">Alert</span>(<span class="s">"demoMedium"</span>, <span class="s">"Demo: medium alert"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.MEDIUM);
<span class="k">private</span> <span class="k">final</span> <span class="t">Alert</span> demoHigh = <span class="k">new</span> <span class="t">Alert</span>(<span class="s">"demoHigh"</span>, <span class="s">"Demo: high alert"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.HIGH);</code></pre>''',
        "speak": "The lesson page has a checklist for simulation, in your robot project's Robot dot java. Do not commit these changes. Add imports for Alert and Timer. Then add these fields to the Robot class: a started timer, and a low, a medium and a high demo alert.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Switch Them</div>
    <pre class="code"><code>demoLow.<span class="me">set</span>(<span class="k">true</span>);
demoMedium.<span class="me">set</span>(demoTimer.<span class="me">hasElapsed</span>(<span class="n">5.0</span>));
demoHigh.<span class="me">set</span>(demoTimer.<span class="me">hasElapsed</span>(<span class="n">10.0</span>));</code></pre>''',
        "speak": "Then add these three lines at the top of robot periodic. The low alert is always on. The medium alert turns on after five seconds. The high alert turns on after ten seconds.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run Simulate Robot Code; DS menu, then Alerts: Low shows at once</span></li>
      <li><span class="num">2</span><span>About 5 s: Medium appears above Low</span></li>
      <li><span class="num">3</span><span>About 10 s: High appears above both</span></li>
      <li><span class="num">4</span><span>Change the high line to if (...) set(true): what goes wrong on a real robot?</span></li>
      <li><span class="num">5</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Run the simulation and open Alerts from the D S menu. The low alert shows at once. After about five seconds, medium appears above it. After ten, high appears above both, because the highest level is always on top. Then change the high line to an if that only calls set true, and write one sentence on what would go wrong on a real robot. Undo your changes. Next, lesson 40.2: the alert lifecycle.",
    },
]
