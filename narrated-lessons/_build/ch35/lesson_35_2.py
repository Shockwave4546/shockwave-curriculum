BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 35 &middot; WPILib Timers</div>
      <h1>The Timer Class</h1>
      <p class="scr-sub">A stopwatch that never blocks.</p>
    </div>''',
        "speak": "Lesson 35.1 gave the rule: never wait; record when something started and check again next loop. W P I lib's Timer is that record. It is a stopwatch that never blocks. You start it, and any time you ask, it tells you how many seconds have passed. This lesson covers every method you need.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Start it and read it</span></li>
      <li><span class="num">2</span><span>hasElapsed: has enough time passed?</span></li>
      <li><span class="num">3</span><span>start, stop, reset and restart</span></li>
      <li><span class="num">4</span><span>Timers inside a state machine</span></li>
      <li><span class="num">5</span><span>Reading the robot clock directly</span></li>
    </ul></div>''',
        "speak": "Here's the plan. Starting and reading a Timer. Asking whether a period is over. The four control methods and what each one does to the value. Using timers in a state machine. And reading the robot clock directly, to measure how long a loop took.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where the Timer Lives</h2><ul>
      <li><span class="num">1</span><span>Timer is in org.wpilib.system</span></li>
      <li><span class="num">2</span><span>Add: import org.wpilib.system.Timer;</span></li>
      <li><span class="num">3</span><span>It is a non-blocking stopwatch</span></li>
      <li><span class="num">4</span><span>The docs site has no page for it: everything here comes from the source</span></li>
    </ul></div>''',
        "speak": "Timer lives in the package org dot W P I lib dot system, so add the import. W P I lib's documentation site has no page for this class, so everything in this lesson was checked against the actual source code.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Start It and Read It</div>
    <pre class="code"><code><span class="t">Timer</span> timer = <span class="k">new</span> <span class="t">Timer</span>();
timer.<span class="me">start</span>();

<span class="k">double</span> seconds = timer.<span class="me">get</span>();</code></pre>''',
        "speak": "A new Timer is not running. It sits at zero until you call start. Once started, get returns the seconds that have passed as a double. Reading it costs almost nothing and never pauses anything.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Create and Start Together</div>
    <pre class="code"><code><span class="t">Timer</span> timer = <span class="t">Timer</span>.<span class="me">createStarted</span>();</code></pre>''',
        "speak": "If you will use the timer right away, Timer dot create started does both steps in one call.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Has Enough Time Passed?</div>
    <pre class="code"><code><span class="k">boolean</span> done = timer.<span class="me">hasElapsed</span>(<span class="n">1.5</span>);</code></pre>''',
        "speak": "You rarely want the number itself. You want to know whether a period is over, and has elapsed answers that. It is true once the timer's value is at least one point five seconds. There is also an overload taking a Time measure from Chapter 34, but the plain double version, in seconds, is the one you will see most.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Timed Ejector</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Intake</span>
{
    <span class="k">private</span> <span class="k">static</span> <span class="k">final</span> <span class="k">double</span> EJECT_SECONDS = <span class="n">0.75</span>;
    <span class="k">private</span> <span class="k">final</span> <span class="t">DriveMotor</span> roller = <span class="k">new</span> <span class="t">DriveMotor</span>(<span class="n">5</span>);
    <span class="k">private</span> <span class="k">final</span> <span class="t">Timer</span> ejectTimer = <span class="k">new</span> <span class="t">Timer</span>();

    <span class="k">public</span> <span class="k">void</span> <span class="me">eject</span>()
    {
        roller.<span class="me">setThrottle</span>(-<span class="n">1.0</span>);
        ejectTimer.<span class="me">restart</span>();
    }

    <span class="c">// Called once every loop</span>
    <span class="k">public</span> <span class="k">void</span> <span class="me">update</span>()
    {
        <span class="k">if</span> (ejectTimer.<span class="me">isRunning</span>() &amp;&amp; ejectTimer.<span class="me">hasElapsed</span>(EJECT_SECONDS))
        {
            roller.<span class="me">setThrottle</span>(<span class="n">0.0</span>);
            ejectTimer.<span class="me">stop</span>();
        }
    }
}</code></pre>''',
        "speak": "Here is the feeder idea as a timed ejector on an intake. Eject starts the roller backward and restarts the timer. Update runs every loop and asks one cheap question. If the timer is running and point seven five seconds have passed, it stops the roller and stops the timer so it does not fire again.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Real Time, Not Loop Count</h2><ul>
      <li><span class="num">1</span><span>eject() starts the roller and starts a fresh timing</span></li>
      <li><span class="num">2</span><span>update() asks one cheap question every loop</span></li>
      <li><span class="num">3</span><span>After 0.75 real seconds it stops the roller</span></li>
      <li><span class="num">4</span><span>Then it stops the timer so it does not fire again</span></li>
      <li><span class="num">5</span><span>A late loop no longer stretches the eject</span></li>
    </ul></div>''',
        "speak": "The timer measures real time, so a late loop no longer stretches the eject. Eject starts a fresh timing. Update checks it every loop. After point seven five real seconds, the roller stops, and then the timer stops so the action cannot fire a second time.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Five Control Methods</h2><ul>
      <li><span class="num">1</span><span>start(): count, continuing from the current value; no effect if running</span></li>
      <li><span class="num">2</span><span>stop(): freeze the value; get() returns the same number until start()</span></li>
      <li><span class="num">3</span><span>reset(): set the value to 0.0; does not change running or stopped</span></li>
      <li><span class="num">4</span><span>restart(): stop if running, reset, then start: a fresh timing</span></li>
      <li><span class="num">5</span><span>isRunning(): is it counting?</span></li>
    </ul></div>''',
        "speak": "A Timer remembers its value, and five methods control it. Start makes it count, continuing from the current value. Stop freezes it. Reset sets the value back to zero, but does not change whether it is running. Restart is stop, then reset, then start: a fresh timing from zero. And is running tells you whether it is counting.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Following One Timer</div>
    <pre class="code"><code><span class="t">Timer</span> timer = <span class="k">new</span> <span class="t">Timer</span>();   <span class="c">// not running, get() is 0.0</span>
timer.<span class="me">start</span>();
<span class="c">// 0.5 seconds pass</span>
timer.<span class="me">get</span>();                 <span class="c">// 0.5</span>
timer.<span class="me">stop</span>();
<span class="c">// 5 seconds pass</span>
timer.<span class="me">get</span>();                 <span class="c">// still 0.5: a stopped timer is frozen</span>
timer.<span class="me">start</span>();
<span class="c">// 0.25 seconds pass</span>
timer.<span class="me">get</span>();                 <span class="c">// 0.75: start() resumed from 0.5</span>
timer.<span class="me">reset</span>();               <span class="c">// back to 0.0, and still running</span>
<span class="c">// 0.25 seconds pass</span>
timer.<span class="me">get</span>();                 <span class="c">// 0.25</span></code></pre>''',
        "speak": "Follow one timer through all of them. Start, half a second passes, get returns point five. Stop, five seconds pass, and get still returns point five. Start again, a quarter second passes, and get returns point seven five. Reset, and it is back to zero but still running.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Surprising Second start()</h2><ul>
      <li><span class="num">1</span><span>The second start() did not begin a new measurement</span></li>
      <li><span class="num">2</span><span>It resumed the old one</span></li>
      <li><span class="num">3</span><span>New measurement from zero: restart()</span></li>
      <li><span class="num">4</span><span>Pause and continue: stop() and start()</span></li>
    </ul></div>''',
        "speak": "The line that surprises people is the second start. It did not begin a new measurement. It resumed the old one. When you want a new measurement from zero, call restart. When you want to pause and continue, use stop and start.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Timers Inside a State Machine</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">void</span> <span class="me">enterState</span>(<span class="t">State</span> next)
{
    state = next;
    stateTimer.<span class="me">restart</span>();
}</code></pre>''',
        "speak": "A common use is stay in this state for some seconds. Restart the timer when you enter the state, and test it while you are in it. Restarting in one place, enter state, means no state can forget to reset its stopwatch. A state that lasts point three seconds then ends with a has elapsed check on the state timer.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Robot Clock</h2><ul>
      <li><span class="num">1</span><span>Timer.getTimestamp() returns the robot's current time in seconds</span></li>
      <li><span class="num">2</span><span>Use it to measure how long a loop really took: dt</span></li>
      <li><span class="num">3</span><span>Not System.currentTimeMillis(): a wall clock that can jump</span></li>
      <li><span class="num">4</span><span>The robot clock is monotonic: it only moves forward</span></li>
      <li><span class="num">5</span><span>Timer.getMonotonicTimestamp() reads the monotonic clock directly</span></li>
    </ul></div>''',
        "speak": "Sometimes you want the clock itself, not a stopwatch. Timer dot get timestamp returns the robot's current time in seconds. Do not use System dot current time millis for robot timing. That is the computer's wall clock, which can be adjusted and can jump. W P I lib's robot clock is based on a monotonic clock that only moves forward.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Measuring dt</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">double</span> lastTimestamp = <span class="t">Timer</span>.<span class="me">getTimestamp</span>();

<span class="k">public</span> <span class="k">void</span> <span class="me">update</span>()
{
    <span class="k">double</span> now = <span class="t">Timer</span>.<span class="me">getTimestamp</span>();
    <span class="k">double</span> dt = now - lastTimestamp;
    lastTimestamp = now;
}</code></pre>''',
        "speak": "A typical use is measuring how long a loop actually took, called d t. Read the timestamp, subtract the last one, then remember the new one. Set last timestamp when you create the object. If it started at zero, the first d t would be the robot's entire running time.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Name Changed</h2><ul>
      <li><span class="num">1</span><span>2026 code and Team 6328's deck: Timer.getFPGATimestamp()</span></li>
      <li><span class="num">2</span><span>2027 name: Timer.getTimestamp()</span></li>
      <li><span class="num">3</span><span>Timer.getMatchTime() is approximate, not an official time</span></li>
      <li><span class="num">4</span><span>Never use it to decide anything a referee could dispute</span></li>
    </ul></div>''',
        "speak": "One name has changed. In 2026 code, you will see Timer dot get F P G A timestamp. The 2027 name is Timer dot get timestamp. Timer also has get match time, but W P I lib's documentation warns that it is not an official time, so never use it for anything a referee could dispute.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Forgetting start(): a new Timer is stopped at 0.0</li>
      <li><span class="check">!</span>Using start() to begin a new measurement: use restart()</li>
      <li><span class="check">!</span>Never stopping or restarting a finished timer</li>
      <li><span class="check">!</span>Thinking reset() stops the timer</li>
      <li><span class="check">!</span>Comparing get() with ==</li>
      <li><span class="check">!</span>Using System.currentTimeMillis() for robot timing</li>
      <li><span class="check">!</span>Starting lastTimestamp at zero</li>
    </ul></div>''',
        "speak": "Seven pitfalls. Forgetting start, so has elapsed stays false forever. Using start for a fresh measurement instead of restart. Never stopping or restarting a finished timer, so it fires on every loop. Thinking reset stops it. Comparing get with double equals; use has elapsed. Using the wall clock. And starting last timestamp at zero.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>A Timer is a non-blocking stopwatch: start it, then get() or hasElapsed().</li>
      <li><span class="check">&#10003;</span>A new Timer is not running; start() resumes, restart() begins fresh from zero.</li>
      <li><span class="check">&#10003;</span>stop() freezes, reset() zeroes without stopping, isRunning() tells you which.</li>
      <li><span class="check">&#10003;</span>A timer past its period stays elapsed: stop it, restart it, or change state.</li>
      <li><span class="check">&#10003;</span>Timer.getTimestamp() is the robot clock, the right tool for dt.</li>
    </ul></div>''',
        "speak": "To recap. A Timer is a non-blocking stopwatch. A new Timer is not running, and start resumes, so use restart for a fresh timing. Stop freezes, reset zeroes without stopping. A timer that passed its period stays elapsed, so stop it, restart it, or change state when the action fires. And Timer dot get timestamp is the robot clock.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: A One-Second Timer</div>
    <pre class="code"><code><span class="k">if</span> (demoTimer.<span class="me">hasElapsed</span>(<span class="n">1.0</span>))
{
    <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"one second passed, get() = "</span> + demoTimer.<span class="me">get</span>());
    demoTimer.<span class="me">restart</span>();
}</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. You add a started timer and the lines on screen to robot periodic.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run it: a line about once per second, get() just above 1.0</span></li>
      <li><span class="num">2</span><span>Change restart() to stop(): the message prints every loop</span></li>
      <li><span class="num">3</span><span>Change it back and print Timer.getTimestamp(): about 1.0 apart</span></li>
      <li><span class="num">4</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Run it, and the message prints about once per second, with get just above one, because the loop only checks every twenty milliseconds. Swap restart for stop and you get a flood of lines, the never restarted pitfall. Then print timestamps, and undo your changes. Next up, lesson 35.3: timing patterns.",
    },
]
