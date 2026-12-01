BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 40 &middot; Robot Alerts</div>
      <h1>Alert Lifecycle, Text, Groups and Best Practices</h1>
      <p class="scr-sub">The rest of an alert's life, and the habits that keep alerts useful.</p>
    </div>''',
        "speak": "Lesson 40.1 created an alert and switched it with set. This lesson covers the rest of an alert's life. When it is created and when it ends, how to change its message, how to sort alerts into groups, and the habits that make alerts useful instead of noisy.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Create once, set many times</span></li>
      <li><span class="num">2</span><span>Reactivating counts as new</span></li>
      <li><span class="num">3</span><span>Alerts that only happen once, and closing</span></li>
      <li><span class="num">4</span><span>Changing the text</span></li>
      <li><span class="num">5</span><span>Groups</span></li>
      <li><span class="num">6</span><span>Best practices, and testing alerts</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Creating an alert once and setting it many times. How reactivating counts as new. One-time alerts, and closing an alert. Changing the text. Groups. And then the best practices, including how to test alerts in a unit test.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Create Once, Set Many Times</h2><ul>
      <li><span class="num">1</span><span>Create it once, when its owner is created</span></li>
      <li><span class="num">2</span><span>Set it active or inactive as often as you like</span></li>
      <li><span class="num">3</span><span>It lasts as long as the robot program does</span></li>
    </ul></div>''',
        "speak": "An alert has a life in three parts. You create it once, when the object that owns it is created. Then you set it, active or inactive, as often as you like. In practice it simply lasts as long as the robot program does.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Shooter With an Alert</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Shooter</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">ShooterMotor</span> motor = <span class="k">new</span> <span class="t">ShooterMotor</span>(<span class="n">6</span>);
    <span class="k">private</span> <span class="k">final</span> <span class="t">Alert</span> hotAlert = <span class="k">new</span> <span class="t">Alert</span>(<span class="s">"shooterHot"</span>, <span class="s">"Shooter motor hot"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.MEDIUM);

    <span class="c">// Called once every loop</span>
    <span class="k">public</span> <span class="k">void</span> periodic()
    {
        hotAlert.<span class="me">set</span>(motor.<span class="me">getTemperatureCelsius</span>() &gt; <span class="n">80.0</span>);
    }
}</code></pre>''',
        "speak": "Here is a shooter. Shooter Motor and its get temperature Celsius method are invented for this lesson. The constructor runs once, so the alert is created once. Periodic runs every loop and only calls set, with the condition that the temperature is above eighty degrees.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Not Inside periodic()?</h2><ul>
      <li><span class="num">1</span><span>An alert is registered with WPILib when constructed</span></li>
      <li><span class="num">2</span><span>Same group, id and level twice: an error</span></li>
      <li><span class="num">3</span><span>The constructor throws AlertException: Alert already allocated</span></li>
      <li><span class="num">4</span><span>Works on the first loop, crashes on the second</span></li>
    </ul></div>''',
        "speak": "Why not create the alert inside periodic? An alert is registered with W P I lib when it is constructed, under its group, id and level. A second alert with the same group, id and level is an error. The constructor throws an Alert Exception, with the message Alert already allocated. So creating it inside periodic works on the first loop, and crashes on the second.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">WRONG: A New Alert Every Loop</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">void</span> periodic()
{
    <span class="c">// WRONG: a new alert on every loop</span>
    <span class="t">Alert</span> hotAlert = <span class="k">new</span> <span class="t">Alert</span>(<span class="s">"shooterHot"</span>, <span class="s">"Shooter motor hot"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.MEDIUM);
    hotAlert.<span class="me">set</span>(motor.<span class="me">getTemperatureCelsius</span>() &gt; <span class="n">80.0</span>);
}</code></pre>''',
        "speak": "Here is that wrong version. A new alert is built on every loop. An id only has to be unique among alerts of the same group and level. In a small robot program, simply give each alert its own id.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Repeats Are Free</h2><ul>
      <li><span class="num">1</span><span>WPILib remembers when an alert became active</span></li>
      <li><span class="num">2</span><span>set(true) on an active alert: no change, keeps its place</span></li>
      <li><span class="num">3</span><span>set(false) clears it</span></li>
      <li><span class="num">4</span><span>If the fault returns, set(true) makes it newly activated: top of its level</span></li>
    </ul></div>''',
        "speak": "Because set is called every loop, W P I lib remembers when an alert became active. Calling set true on an alert that is already active changes nothing. It keeps its original activation time, so it keeps its place in the list. Set false clears the alert. If the fault comes back later, set true makes it newly activated, and newly activated alerts go to the top of their level.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">An Alert That Only Happens Once</div>
    <pre class="code"><code><span class="k">new</span> <span class="t">Alert</span>(<span class="s">"autoPathsFailed"</span>, <span class="s">"Failed to load auto paths"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.HIGH).<span class="me">set</span>(<span class="k">true</span>);</code></pre>''',
        "speak": "Some problems are noticed once, at startup, and never change, such as a failed file load. W P I lib's documentation shows creating and activating such an alert in one line, in the robot's constructor. You do not even need to keep the object, because the alert stays registered with W P I lib.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Closing an Alert</h2><ul>
      <li><span class="num">1</span><span>Alert implements AutoCloseable</span></li>
      <li><span class="num">2</span><span>close() removes the alert from the list</span></li>
      <li><span class="num">3</span><span>In a test: try-with-resources (Chapter 12)</span></li>
      <li><span class="num">4</span><span>A robot program almost never closes its alerts</span></li>
    </ul></div>''',
        "speak": "Alert implements auto closeable. Calling close removes the alert from the list, and in a test it lets you use try with resources from Chapter 12, so the alert is gone when the test ends. A robot program almost never closes its alerts, since they live as long as the program does.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Changing the Text</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">void</span> periodic()
{
    <span class="k">double</span> temp = motor.<span class="me">getTemperatureCelsius</span>();
    <span class="k">boolean</span> hot = temp &gt; <span class="n">80.0</span>;
    <span class="k">if</span> (hot)
    {
        hotAlert.<span class="me">setText</span>(<span class="s">"Shooter motor hot: "</span> + <span class="t">Math</span>.<span class="me">round</span>(temp) + <span class="s">" C"</span>);
    }
    hotAlert.<span class="me">set</span>(hot);
}</code></pre>''',
        "speak": "The message does not have to be fixed. Set text changes it at any time, and get text reads the current text. While the motor is hot, the text is refreshed each loop with the latest temperature. The pit crew sees Shooter motor hot, eighty four C, then eighty six C, instead of a vague warning.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Text and State Are Separate</h2><ul>
      <li><span class="num">1</span><span>setText changes the message only</span></li>
      <li><span class="num">2</span><span>It does not change the active state or the place in the list</span></li>
      <li><span class="num">3</span><span>When the motor cools, set(false) hides the alert</span></li>
      <li><span class="num">4</span><span>The last text stays stored until next time</span></li>
    </ul></div>''',
        "speak": "Changing the text does not change the alert's active state, or its place in the list. When the motor cools down, set false hides the alert, and the last text stays stored until the next time it is needed. That leads to a pitfall. Set text changes the message only. The alert is shown only while set true is in effect.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Groups</h2><ul>
      <li><span class="num">1</span><span>Default group is named Alerts</span></li>
      <li><span class="num">2</span><span>Four-argument constructor: group, id, text, level</span></li>
      <li><span class="num">3</span><span>One group per subsystem keeps the list organized</span></li>
      <li><span class="num">4</span><span>Also: separate sets such as Auto and Teleop on separate widgets</span></li>
    </ul></div>''',
        "speak": "So far every alert has been in the default group, named Alerts. The four argument constructor takes a group name first. The order is group, id, text, level. Putting each subsystem's alerts in a group keeps the list organized. W P I lib's documentation also describes groups as the way to display separate sets of alerts, such as an Auto set and a Teleop set.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Alerts in a Group</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Shooter</span>
{
    <span class="k">private</span> <span class="k">static</span> <span class="k">final</span> <span class="t">String</span> GROUP = <span class="s">"Shooter"</span>;

    <span class="k">private</span> <span class="k">final</span> <span class="t">Alert</span> hotAlert =
        <span class="k">new</span> <span class="t">Alert</span>(GROUP, <span class="s">"shooterHot"</span>, <span class="s">"Shooter motor hot"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.MEDIUM);
    <span class="k">private</span> <span class="k">final</span> <span class="t">Alert</span> jamAlert =
        <span class="k">new</span> <span class="t">Alert</span>(GROUP, <span class="s">"shooterJam"</span>, <span class="s">"Shooter is jammed"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.HIGH);
}</code></pre>''',
        "speak": "Here the shooter keeps its hot alert and its jam alert in one group, named Shooter. A group is just a string, so Shooter with a capital and shooter in lower case are two different groups. Put the name in one constant, as this code does.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where Do Groups Show Up?</h2><ul>
      <li><span class="num">1</span><span>Simulation GUI: alerts listed under their group's name</span></li>
      <li><span class="num">2</span><span>Docs say groups are published to NetworkTables</span></li>
      <li><span class="num">3</span><span>Only found in the documentation, not in alpha-8 source</span></li>
      <li><span class="num">4</span><span>Check where your own dashboard shows them</span></li>
    </ul></div>''',
        "speak": "One caution. W P I lib's documentation says groups are published to Network Tables. We found that statement only in the documentation. In the 2027 alpha eight source, Alert hands alerts to W P I lib's alert system, which the Driver Station and the Simulation GUI read. Check where your own dashboard shows them, rather than assuming.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Best Practice: Latch Faults That Flicker</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">final</span> <span class="t">Timer</span> sinceFault = <span class="k">new</span> <span class="t">Timer</span>();

<span class="k">public</span> <span class="k">void</span> periodic()
{
    <span class="k">boolean</span> faulty = !encoder.<span class="me">isConnected</span>();
    <span class="k">if</span> (faulty)
    {
        sinceFault.<span class="me">restart</span>();
    }
    encoderAlert.<span class="me">set</span>(faulty || (sinceFault.<span class="me">isRunning</span>() &amp;&amp; !sinceFault.<span class="me">hasElapsed</span>(<span class="n">3.0</span>)));
}</code></pre>''',
        "speak": "A loose connector can drop out for a few loops and come back. An alert that follows the condition exactly would blink, and nobody would see it. So use a Timer from lesson 35.2 to hold the alert on after the last time the fault was seen. Every loop that sees the fault restarts the timer. The alert stays on for three seconds after the last bad loop. Is running is false until the first fault, so a healthy encoder never turns it on.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Best Practices</h2><ul>
      <li><span class="num">1</span><span>Write messages a person can act on: what failed, where to look</span></li>
      <li><span class="num">2</span><span>Match the level to the consequence: HIGH sparingly</span></li>
      <li><span class="num">3</span><span>Describe a condition, not an event: no reset button</span></li>
      <li><span class="num">4</span><span>Agree on a pre-match rule: fix HIGH alerts first</span></li>
    </ul></div>''',
        "speak": "More habits. Write messages a person can act on. Error twelve tells the pit crew nothing, but Arm encoder disconnected, check the cable on port two, says what failed and where to look. Match the level to the consequence. Describe a condition, not an event, so a fixed fault is gone without anybody pressing reset. And agree on a pre-match rule, such as fixing any high alert first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Test Them</h2><ul>
      <li><span class="num">1</span><span>AlertSim is in org.wpilib.simulation</span></li>
      <li><span class="num">2</span><span>AlertSim.getActive(): active alerts with group, id, text, level</span></li>
      <li><span class="num">3</span><span>AlertSim.resetData(): removes all of them</span></li>
      <li><span class="num">4</span><span>Reset after each test, in @AfterEach</span></li>
    </ul></div>''',
        "speak": "Test your alerts. W P I lib's Alert Sim class lets a unit test, from Chapter 32, look at the alerts. Get active returns the active ones, each with its group, id, text and level. Reset data removes all of them. Reset after each test, so one test's alerts do not leak into the next.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Testing an Alert</div>
    <pre class="code"><code>@<span class="t">AfterEach</span>
<span class="k">void</span> clearAlerts()
{
    <span class="t">AlertSim</span>.<span class="me">resetData</span>();
}

@<span class="t">Test</span>
<span class="k">void</span> unpluggedEncoderRaisesHighAlert()
{
    <span class="t">Arm</span> arm = <span class="k">new</span> <span class="t">Arm</span>(<span class="k">new</span> <span class="t">FakeArmIO</span>(<span class="k">false</span>));
    arm.<span class="me">periodic</span>();

    <span class="t">AlertSim</span>.<span class="t">AlertInfo</span>[] active = <span class="t">AlertSim</span>.<span class="me">getActive</span>();
    assertEquals(<span class="n">1</span>, active.length);
    assertEquals(<span class="t">Alert</span>.<span class="t">Level</span>.HIGH, active[<span class="n">0</span>].level);
}</code></pre>''',
        "speak": "Here is a test. After each test, reset the alert data. The test builds an Arm with a fake I O object whose encoder reports not connected, from the pattern in lesson 32.4. It runs periodic once, and checks that exactly one alert is active, at the high level. Alerts that existed before the reset can no longer be used, so each test creates a fresh Arm.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Creating the alert inside periodic(): AlertException</li>
      <li><span class="check">!</span>Reusing a group, id and level</li>
      <li><span class="check">!</span>A flickering alert: hold it with a Timer</li>
      <li><span class="check">!</span>A message with no detail</li>
      <li><span class="check">!</span>Group name typed differently in two places</li>
      <li><span class="check">!</span>Updating text but forgetting set</li>
      <li><span class="check">!</span>Calling AlertSim.resetData() while an alert is in use</li>
    </ul></div>''',
        "speak": "Seven pitfalls. Creating the alert inside periodic. Reusing a group, id and level. A flickering alert. A message with no detail. Typing the group name differently in two places. Updating the text but forgetting set. And resetting with Alert Sim while an alert is still in use, because the existing Alert objects stop working.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Create each alert once, then call set every loop; the same group, id and level twice throws AlertException.</li>
      <li><span class="check">&#10003;</span>set(true) on an active alert keeps its place; after set(false), the next set(true) moves it to the top of its level.</li>
      <li><span class="check">&#10003;</span>setText changes the message at any time without changing the alert's state.</li>
      <li><span class="check">&#10003;</span>new Alert(group, id, text, level); the default group is Alerts, and group names are plain strings.</li>
      <li><span class="check">&#10003;</span>Latch flickering faults with a Timer, say what failed and where to look, use HIGH sparingly.</li>
      <li><span class="check">&#10003;</span>AlertSim.getActive() and resetData() let unit tests check alerts.</li>
    </ul></div>''',
        "speak": "To recap. Create each alert once, then call set every loop. Set true on an active alert keeps its place, and after set false, the next set true moves it to the top of its level. Set text changes the message without changing the state. The four argument constructor adds a group, and group names are plain strings. Latch flickering faults with a Timer. And Alert Sim lets unit tests check alerts.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: A Counting Alert</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">final</span> <span class="t">Timer</span> demoTimer = <span class="t">Timer</span>.<span class="me">createStarted</span>();
<span class="k">private</span> <span class="k">final</span> <span class="t">Alert</span> demoAlert = <span class="k">new</span> <span class="t">Alert</span>(<span class="s">"Demo"</span>, <span class="s">"demoCount"</span>, <span class="s">"Demo alert"</span>, <span class="t">Alert</span>.<span class="t">Level</span>.MEDIUM);</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. Do not commit these changes. Add imports for Alert and Timer, then add these two fields to the Robot class. A started timer, and a medium alert in a group named Demo.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Drive the Alert</div>
    <pre class="code"><code><span class="k">int</span> seconds = (<span class="k">int</span>) demoTimer.<span class="me">get</span>();
demoAlert.<span class="me">setText</span>(<span class="s">"Demo alert, running for "</span> + seconds + <span class="s">" s"</span>);
demoAlert.<span class="me">set</span>(seconds % <span class="n">10</span> &lt; <span class="n">5</span>);</code></pre>''',
        "speak": "Then add these three lines at the top of robot periodic. They read the seconds from the timer, put the count in the alert's text, and set the alert on for the first five seconds of every ten.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Simulate; DS, then Alerts: Medium, group Demo, text counting up</span></li>
      <li><span class="num">2</span><span>About 5 s: gone, No active alerts; about 10 s: back as new</span></li>
      <li><span class="num">3</span><span>Move the new Alert line inside robotPeriodic(): AlertException, Alert already allocated</span></li>
      <li><span class="num">4</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Run the simulation and open Alerts from the D S menu. You should see a Medium heading with a Demo group, and the text counting up each second. After about five seconds the alert disappears, and after ten it comes back as new. Then move the new Alert line inside robot periodic, and run again. The program should stop with an Alert Exception. Undo your changes. That finishes Chapter 40.",
    },
]
