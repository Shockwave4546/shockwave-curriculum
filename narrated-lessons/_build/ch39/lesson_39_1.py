BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 39 &middot; WPILib Triggers</div>
      <h1>Triggers from Sensors and Suppliers</h1>
      <p class="scr-sub">Where the true or false comes from, and when it is read.</p>
    </div>''',
        "speak": "Lesson 25.6 showed what a trigger is for and how to bind commands to one, mostly using controller buttons. This lesson is the other half: where the true or false comes from, and when it is read. A limit switch, a beam break, an elevator height, even whether the Driver Station is connected can all become triggers.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>A trigger is a cached signal</span></li>
      <li><span class="num">2</span><span>The first poll has no past</span></li>
      <li><span class="num">3</span><span>Triggers from sensors</span></li>
      <li><span class="num">4</span><span>Let the mechanism own its triggers</span></li>
      <li><span class="num">5</span><span>The event loop underneath</span></li>
    </ul></div>''',
        "speak": "Here is the plan. A trigger is a cached signal. The first poll has no past. Four sources of true and false. Letting a mechanism own its triggers. And the event loop underneath, which also serves code that is not command based.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Trigger Is a Cached Signal</h2><ul>
      <li><span class="num">1</span><span>The scheduler polls every trigger once per run</span></li>
      <li><span class="num">2</span><span>It caches the answer</span></li>
      <li><span class="num">3</span><span>getAsBoolean returns the cached value, not the live sensor</span></li>
      <li><span class="num">4</span><span>Before the first poll it returns false</span></li>
      <li><span class="num">5</span><span>Edge bindings compare new cached value with the previous one</span></li>
    </ul></div>''',
        "speak": "A trigger does not read its condition when you ask. The scheduler polls every trigger once, at the start of each run, and caches the answer. Get as boolean returns the value from the most recent poll, not the live sensor, and false before the first poll. Edge bindings compare the new cached value with the previous one. That is how on true knows the signal just changed.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Combined Triggers Read the Cache</div>
    <pre class="code"><code><span class="t">Trigger</span> button = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; intakeButtonHeld());    <span class="c">// polled first</span>
<span class="t">Trigger</span> pieceIn = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; beamBroken());         <span class="c">// polled second</span>
<span class="t">Trigger</span> canIntake = button.<span class="me">and</span>(pieceIn.<span class="me">negate</span>());          <span class="c">// polled last: reads both caches</span></code></pre>''',
        "speak": "Triggers built from other triggers read their parents' cached values. The scheduler polls triggers in the order they were created, and can intake is created last, so both parents are already fresh. You do not manage the order, as long as you build a combined trigger from trigger objects you already made.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The First Poll Has No Past</h2><ul>
      <li><span class="num">1</span><span>First poll true: on true and while true start their commands</span></li>
      <li><span class="num">2</span><span>First poll false: on false and while false start their commands</span></li>
      <li><span class="num">3</span><span>On false can run once at boot, with nothing changed</span></li>
      <li><span class="num">4</span><span>Think about each binding at boot</span></li>
    </ul></div>''',
        "speak": "An edge needs a previous value, and the first poll has none, so it counts as a change. A trigger that starts true fires on true and while true. One that starts false fires on false and while false. So on false on a sensor that reads false at boot runs its command once, in the very first loop. Bind on false only where that is harmless.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Four Sources of True and False</h2><ul>
      <li><span class="num">1</span><span>Digital sensors: DigitalInput.get()</span></li>
      <li><span class="num">2</span><span>Number sensors: compare to a limit</span></li>
      <li><span class="num">3</span><span>Robot state: RobotModeTriggers, RobotState</span></li>
      <li><span class="num">4</span><span>Your own state: intake::hasPiece</span></li>
      <li><span class="num">5</span><span>All they need is a BooleanSupplier</span></li>
    </ul></div>''',
        "speak": "A trigger needs only a boolean supplier, any lambda or method reference that returns a boolean. Four sources cover almost everything: digital sensors, number sensors compared to a limit, robot state, and your own methods, such as intake has piece.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Digital Sensors: Watch the Polarity</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">final</span> <span class="t">DigitalInput</span> topSwitch = <span class="k">new</span> <span class="t">DigitalInput</span>(<span class="n">0</span>);
<span class="k">public</span> <span class="k">final</span> <span class="t">Trigger</span> atTop = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; !topSwitch.<span class="me">get</span>()); <span class="c">// this switch reads false when pressed</span></code></pre>''',
        "speak": "Digital sensors first. Whether true means triggered depends on how the switch is wired, and many read false when pressed. Print the value with the switch pressed and released. Then put the inversion in exactly one place, where the trigger is made. Here the trigger negates the reading, because this switch reads false when pressed.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Number Sensors</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">final</span> <span class="t">Trigger</span> tooHigh = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; heightMeters() &gt; <span class="n">1.2</span>);</code></pre>''',
        "speak": "An encoder, a distance sensor or a potentiometer gives a number. Compare it to a limit, in the unit its getter returns, as lesson 34.1 taught. This trigger is true while the height is above one point two meters.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Robot State</div>
    <pre class="code"><code><span class="t">RobotModeTriggers</span>.<span class="me">disabled</span>().<span class="me">onTrue</span>(leds.<span class="me">idleCommand</span>());
<span class="k">new</span> <span class="t">Trigger</span>(<span class="t">RobotState</span>::isDSAttached).<span class="me">whileFalse</span>(leds.<span class="me">commsWarningCommand</span>());</code></pre>''',
        "speak": "Robot mode triggers has ready-made triggers for autonomous, teleop and disabled, each true while the robot is in that mode. Robot state has simple checks you can wrap yourself. Here the LEDs go idle when the robot is disabled, and show a comms warning while the Driver Station is not attached.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Mechanism That Publishes Triggers</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Elevator</span> <span class="k">implements</span> <span class="t">Mechanism</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">DigitalInput</span> topSwitch = <span class="k">new</span> <span class="t">DigitalInput</span>(<span class="n">0</span>);
    <span class="k">private</span> <span class="k">final</span> <span class="t">DriveMotor</span> motor = <span class="k">new</span> <span class="t">DriveMotor</span>(<span class="n">2</span>);

    <span class="k">public</span> <span class="k">final</span> <span class="t">Trigger</span> atTop = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; !topSwitch.<span class="me">get</span>());
    <span class="k">public</span> <span class="k">final</span> <span class="t">Trigger</span> tooHigh = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; heightMeters() &gt; <span class="n">1.2</span>);
    <span class="k">public</span> <span class="k">final</span> <span class="t">Trigger</span> unsafe = tooHigh.<span class="me">and</span>(atTop.<span class="me">negate</span>());

    <span class="k">private</span> <span class="k">double</span> heightMeters()
    {
        <span class="k">return</span> <span class="n">0.0</span>; <span class="c">// read the encoder here</span>
    }
}</code></pre>''',
        "speak": "Lesson 37.1 kept hardware private and exposed commands. Reading a sensor is safe, so a mechanism may publish triggers as public final fields. This elevator keeps the switch and motor private, and publishes at top, too high, and unsafe, which is too high and not at top. The rest of the robot never sees a digital input.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Binding Them in Robot</div>
    <pre class="code"><code><span class="c">// In Robot, during setup</span>
elevator.atTop.<span class="me">onTrue</span>(elevator.<span class="me">stopCommand</span>());
elevator.unsafe.<span class="me">whileTrue</span>(leds.<span class="me">warningCommand</span>());</code></pre>''',
        "speak": "In Robot, during setup, the bindings read in plain words. When the elevator is at top, run its stop command. While it is unsafe, show the warning on the LEDs. The inversion lives in one line, the field order guarantees the parents are polled first, and every binding reuses the same three trigger objects.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Build Triggers Once</h2><ul>
      <li><span class="num">1</span><span>Build them during setup</span></li>
      <li><span class="num">2</span><span>A trigger made every loop is a new trigger every loop</span></li>
      <li><span class="num">3</span><span>Each one is another condition to poll</span></li>
      <li><span class="num">4</span><span>Controller methods return a stored trigger: calling driver.a() twice is fine</span></li>
    </ul></div>''',
        "speak": "Build triggers once, during setup. A trigger made inside a method that runs every loop is a new trigger every loop, and every one of them is another condition for the scheduler to poll. The controller methods in lesson 39.2 hand back a stored trigger for the same input, so calling the a button method twice is fine.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Triggers Sit on an Event Loop</h2><ul>
      <li><span class="num">1</span><span>A trigger is registered with an EventLoop</span></li>
      <li><span class="num">2</span><span>The scheduler polls its default loop in run</span></li>
      <li><span class="num">3</span><span>You never call poll yourself in command-based code</span></li>
      <li><span class="num">4</span><span>BooleanEvent: the same idea without commands</span></li>
    </ul></div>''',
        "speak": "Under the hood, a trigger is registered with an event loop, a container of conditions that run when the loop is polled. The scheduler owns a default event loop and polls it in run, which is why you never call poll yourself in command based code. W P I lib offers the same idea for code that is not command based, called a boolean event.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Boolean Event</div>
    <pre class="code"><code><span class="t">EventLoop</span> loop = <span class="k">new</span> <span class="t">EventLoop</span>();
<span class="k">new</span> <span class="t">BooleanEvent</span>(loop, () -&gt; sensor.<span class="me">get</span>()).<span class="me">rising</span>().<span class="me">ifHigh</span>(() -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"rose"</span>));

<span class="c">// somewhere that runs every loop</span>
loop.<span class="me">poll</span>();</code></pre>''',
        "speak": "A boolean event wraps a condition and a loop. It has rising and falling, debounce, and, or and negate. If high attaches a plain runnable. Somewhere that runs every loop, you call poll on the loop. Here, the first time the sensor goes high, it prints rose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Loop of Your Own</h2><ul>
      <li><span class="num">1</span><span>new Trigger(scheduler, loop, condition) puts a trigger on your loop</span></li>
      <li><span class="num">2</span><span>You must poll that loop every cycle</span></li>
      <li><span class="num">3</span><span>A loop nobody polls never fires anything</span></li>
      <li><span class="num">4</span><span>Do not share one rising or falling instance between places</span></li>
    </ul></div>''',
        "speak": "If you need triggers on a loop of your own, for example one polled at a different rate, you can build a trigger on it. Then you are responsible for polling that loop every cycle. A loop nobody polls never fires anything. And rising and falling remember the previous value, so do not share one instance between several places.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Expecting a live sensor value from getAsBoolean</span></li>
      <li><span class="num">2</span><span>Calling it before the first poll: false</span></li>
      <li><span class="num">3</span><span>Forgetting the first poll fires on false</span></li>
      <li><span class="num">4</span><span>Wrong polarity: put the not in one place</span></li>
      <li><span class="num">5</span><span>Creating triggers in periodic code</span></li>
      <li><span class="num">6</span><span>Side effects in a condition</span></li>
      <li><span class="num">7</span><span>An event loop nobody polls</span></li>
    </ul></div>''',
        "speak": "The pitfalls. Expecting getAsBoolean to be live: it is the last poll. Calling it before the first poll, which gives false. Forgetting that on false fires at boot. Getting the polarity backwards, so print the raw value once. Creating triggers in periodic code. Putting side effects in a condition; keep conditions read only. And an event loop nobody polls.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Polled once per run, cached; false before the first poll</span></li>
      <li><span class="num">2</span><span>Combined triggers read parents; creation order keeps them fresh</span></li>
      <li><span class="num">3</span><span>The first poll counts as a change</span></li>
      <li><span class="num">4</span><span>Any BooleanSupplier feeds a trigger</span></li>
      <li><span class="num">5</span><span>A mechanism can publish read-only triggers</span></li>
      <li><span class="num">6</span><span>Triggers sit on an EventLoop; BooleanEvent is the no-command version</span></li>
    </ul></div>''',
        "speak": "Key takeaways. The scheduler polls each trigger once per run and caches the result. Combined triggers read their parents' cached values, and creation order keeps them fresh. The first poll counts as a change. Any boolean supplier can feed a trigger. A mechanism can publish read only triggers. And triggers sit on an event loop; a custom loop must be polled by you.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: A Counting Trigger</div>
    <pre class="code"><code><span class="k">int</span>[] polls = {<span class="n">0</span>};
<span class="t">Trigger</span> window = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; ++polls[<span class="n">0</span>] &gt;= <span class="n">4</span> &amp;&amp; polls[<span class="n">0</span>] &lt; <span class="n">9</span>);
window.<span class="me">onTrue</span>(<span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"rose at poll "</span> + polls[<span class="n">0</span>])).<span class="me">named</span>(<span class="s">"Rose"</span>));
window.<span class="me">onFalse</span>(<span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"fell at poll "</span> + polls[<span class="n">0</span>])).<span class="me">named</span>(<span class="s">"Fell"</span>));</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. Add the two imports, then put this at the end of the Robot constructor. A counter inside the condition makes the trigger true for polls four through eight. The counter is only for this demo; real conditions should not change anything.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run Simulate Robot Code</span></li>
      <li><span class="num">2</span><span>See: fell at poll 1, rose at poll 4, fell at poll 9</span></li>
      <li><span class="num">3</span><span>Change the 4 to a 1 and run again</span></li>
      <li><span class="num">4</span><span>See: rose at poll 1, and no fell at poll 1</span></li>
      <li><span class="num">5</span><span>Undo your changes; do not commit</span></li>
    </ul></div>''',
        "speak": "Run Simulate Robot Code. You should see fell at poll one right away, because the condition is false on the first poll. Then rose at poll four, then fell at poll nine. Stop, change four to one, and run again: now it is true at the first poll, so rose at poll one and no fell. Then undo your changes. That is lesson 39.1. Next up, joystick axes as triggers.",
    },
]
