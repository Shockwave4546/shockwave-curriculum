BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 35 &middot; WPILib Timers</div>
      <h1>Scheduling Functions</h1>
      <p class="scr-sub">addPeriodic, and which timing tool to use when.</p>
    </div>''',
        "speak": "A Timer lets your code ask whether time has passed. Sometimes you want the opposite: to hand W P I lib a function and say, call this every ten milliseconds. Feedback controllers are the classic case. W P I lib's add periodic does that, and this lesson also pulls the whole chapter together: which tool to reach for, and when.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>addPeriodic on TimedRobot, OpModeRobot, PeriodicOpMode</span></li>
      <li><span class="num">2</span><span>Why Notifier is the older way</span></li>
      <li><span class="num">3</span><span>The Commands v3 scheduler's own addPeriodic</span></li>
      <li><span class="num">4</span><span>Which tool for which job</span></li>
    </ul></div>''',
        "speak": "Here's the plan. Add periodic in its three homes. Why Notifier is the older way. The Commands v3 scheduler's own add periodic, which is a different method with a different job. And a guide to which tool fits which job.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why addPeriodic?</h2><ul>
      <li><span class="num">1</span><span>A flywheel controller works better faster than the 20 ms loop</span></li>
      <li><span class="num">2</span><span>addPeriodic registers a function on its own schedule</span></li>
      <li><span class="num">3</span><span>Arguments in TimedRobot: the function, the period, an optional offset</span></li>
      <li><span class="num">4</span><span>All in seconds</span></li>
    </ul></div>''',
        "speak": "A flywheel speed controller works better when it updates faster than the twenty millisecond robot loop. Add periodic registers a function to run on its own schedule, in step with the normal periodic methods. In a Timed Robot it takes the function, the period, and an optional offset, all in seconds.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">addPeriodic in TimedRobot</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Robot</span> <span class="k">extends</span> <span class="t">TimedRobot</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">Flywheel</span> flywheel = <span class="k">new</span> <span class="t">Flywheel</span>();

    <span class="k">public</span> <span class="t">Robot</span>()
    {
        <span class="c">// Every 10 ms, offset 5 ms from the main loop's timeslot</span>
        <span class="me">addPeriodic</span>(() -&gt; flywheel.<span class="me">updateControl</span>(), <span class="n">0.01</span>, <span class="n">0.005</span>);
    }

    @<span class="t">Override</span>
    <span class="k">public</span> <span class="k">void</span> <span class="me">teleopPeriodic</span>()
    {
        <span class="c">// runs every 20 ms</span>
    }
}</code></pre>''',
        "speak": "In the constructor, add periodic gets a lambda that calls update control, a period of point zero one seconds, and an offset of point zero zero five. Flywheel is an invented class. The lambda is a function you hand over to be called later, as in lesson 25.2.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Period and Offset</h2><ul>
      <li><span class="num">1</span><span>Call addPeriodic once, in the constructor</span></li>
      <li><span class="num">2</span><span>The period is how often the function runs</span></li>
      <li><span class="num">3</span><span>The offset moves its timeslot so jobs do not pile up</span></li>
      <li><span class="num">4</span><span>teleopPeriodic at 0, 20, 40 ms...; the controller at 5, 15, 25 ms...</span></li>
    </ul></div>''',
        "speak": "Call add periodic once, in the constructor. The period is how often the function runs. The offset moves its timeslot relative to the others, so two jobs do not pile up at the same instant. W P I lib's documentation shows this exact setup: teleop periodic at zero, twenty, forty milliseconds, and the controller at five, fifteen, twenty-five, so they never collide.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Synchronous: One Thread</h2><ul>
      <li><span class="num">1</span><span>The callback runs on the robot's own notifier</span></li>
      <li><span class="num">2</span><span>TimedRobot and the callback run synchronously, one after another</span></li>
      <li><span class="num">3</span><span>They can never run at the same moment</span></li>
      <li><span class="num">4</span><span>So they can share variables without thread-safety work</span></li>
    </ul></div>''',
        "speak": "The important property is that the callback is scheduled on the robot's own notifier, so the Timed Robot and the callback run synchronously, one after another on the same thread. Your periodic methods and your add periodic function can never run at the same moment, so they can share variables with no thread-safety work.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two More Homes for addPeriodic</h2><ul>
      <li><span class="num">1</span><span>OpModeRobot: addPeriodic(callback, period); no offset; runs as soon as registered</span></li>
      <li><span class="num">2</span><span>PeriodicOpMode: both versions, with and without offset</span></li>
      <li><span class="num">3</span><span>Its callbacks run while that opmode is enabled</span></li>
      <li><span class="num">4</span><span>Do not run TimedRobot faster than 20 ms: use addPeriodic for the one fast job</span></li>
    </ul></div>''',
        "speak": "Two more places have add periodic. Op Mode Robot, the base of the command based template from lesson 25.7, has it with a period but no offset, and the callback starts as soon as you register it. Periodic Op Mode has both versions, and its callbacks run while that opmode is enabled. And do not speed up the main loop; W P I lib's guide advises against it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">addPeriodic in OpModeRobot</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Robot</span> <span class="k">extends</span> <span class="t">OpModeRobot</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">Flywheel</span> flywheel = <span class="k">new</span> <span class="t">Flywheel</span>();

    <span class="k">public</span> <span class="t">Robot</span>()
    {
        <span class="me">addPeriodic</span>(flywheel::updateControl, <span class="n">0.01</span>);
    }
}</code></pre>''',
        "speak": "Here the constructor registers the flywheel's update control method with a period of point zero one seconds. Keep the loop at its default and use add periodic for the one job that needs speed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Older Way: Notifier</h2><ul>
      <li><span class="num">1</span><span>A Notifier calls your function on its own thread</span></li>
      <li><span class="num">2</span><span>new Notifier(runnable), then startPeriodic(seconds)</span></li>
      <li><span class="num">3</span><span>Its callback can run at the same moment as your periodic code</span></li>
      <li><span class="num">4</span><span>Two pieces of code can corrupt a shared variable</span></li>
      <li><span class="num">5</span><span>Prefer addPeriodic; treat Notifier as older code you meet</span></li>
    </ul></div>''',
        "speak": "Before add periodic, teams made a Notifier, a W P I lib class that calls your function on its own thread. Its callback can run at the same moment as your periodic code, so two pieces of code can read and write the same variable at once and corrupt it. Add periodic exists to remove that hazard. Prefer it, and treat a Notifier as something you meet in older code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Commands v3 Has Its Own addPeriodic</h2><ul>
      <li><span class="num">1</span><span>Lesson 25.3 showed Scheduler.getDefault().addPeriodic(...)</span></li>
      <li><span class="num">2</span><span>A different method with a different job</span></li>
      <li><span class="num">3</span><span>You give it only a function: no period</span></li>
      <li><span class="num">4</span><span>It runs every time the scheduler runs, before the commands</span></li>
      <li><span class="num">5</span><span>For data work with no mechanism, such as odometry or an LED buffer</span></li>
    </ul></div>''',
        "speak": "Lesson 25.3 showed the scheduler's add periodic. It is a different method with a different job. You give it only a function, with no period, and the function runs every time the scheduler runs, before the commands do. Use it for work that updates data and controls no mechanism, such as odometry or an L E D buffer.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Scheduler.addPeriodic</div>
    <pre class="code"><code><span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">addPeriodic</span>(() -&gt; drive.<span class="me">updateOdometry</span>());</code></pre>''',
        "speak": "One line registers the drive's update odometry method with the default scheduler.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Which Tool for Which Job</h2><ul>
      <li><span class="num">1</span><span>Has N seconds passed since something happened? A Timer</span></li>
      <li><span class="num">2</span><span>A function at its own rate? addPeriodic(callback, period)</span></li>
      <li><span class="num">3</span><span>Update data every loop, no motor? Scheduler addPeriodic(callback)</span></li>
      <li><span class="num">4</span><span>A sequence with pauses? Command waits</span></li>
      <li><span class="num">5</span><span>Wait right here until it is done? Never</span></li>
    </ul></div>''',
        "speak": "Pick the tool by the question. Has some time passed since something happened? Use a Timer, checked each loop. Need a function at its own rate, like a hundred times a second? Use add periodic with a period. Updating data every loop with no motor? The scheduler's add periodic. A sequence with pauses in it? Command waits. And wait right here until it is done? Never.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Command Waits</h2><ul>
      <li><span class="num">1</span><span>coroutine.wait(Seconds.of(2.0)) inside a command</span></li>
      <li><span class="num">2</span><span>Command.waitFor(Seconds.of(2.0)) as a step</span></li>
      <li><span class="num">3</span><span>.withTimeout(Seconds.of(2.0)) to cut a command off</span></li>
      <li><span class="num">4</span><span>Rounded up to the scheduler loop: 20 ms by default</span></li>
      <li><span class="num">5</span><span>Part of a sequence of robot actions: a command</span></li>
      <li><span class="num">6</span><span>Part of a mechanism's own behavior: a Timer inside it</span></li>
    </ul></div>''',
        "speak": "For sequences, command waits have three forms. Coroutine dot wait inside a command, Command dot wait for as a step, and with timeout on a command that should be cut off, as in lesson 25.2. A wait is rounded up to the scheduler's loop. The rule of thumb: if the timing is part of a sequence of robot actions, put it in a command. If it is part of a mechanism's own behavior, like a blink or a timed eject, keep the Timer inside that mechanism.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Passing milliseconds: the period is in seconds</li>
      <li><span class="check">!</span>Calling addPeriodic more than once for the same job</li>
      <li><span class="check">!</span>Doing slow work in a callback</li>
      <li><span class="check">!</span>Controlling a motor from Scheduler.addPeriodic</li>
      <li><span class="check">!</span>Speeding up the main loop</li>
      <li><span class="check">!</span>Reaching for a Notifier</li>
    </ul></div>''',
        "speak": "Six pitfalls. Passing milliseconds: add periodic with ten means every ten seconds, so write point zero one. Registering the same job more than once, which runs it twice. Slow work in a callback, which delays the main loop. Controlling a motor from the scheduler's add periodic, which skips the requirement system. Speeding up the main loop. And reaching for a Notifier.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>addPeriodic(callback, period) runs a function on its own period, in seconds, in step with the periodic methods.</li>
      <li><span class="check">&#10003;</span>Callbacks and periodic methods share one thread; a Notifier does not.</li>
      <li><span class="check">&#10003;</span>Scheduler.getDefault().addPeriodic(callback) runs a data-only function once per scheduler loop.</li>
      <li><span class="check">&#10003;</span>Timer for time inside a mechanism, addPeriodic for its own rate, command waits for sequences.</li>
      <li><span class="check">&#10003;</span>Never block: no Timer.delay, no Thread.sleep, no busy loops.</li>
    </ul></div>''',
        "speak": "To recap. Add periodic runs a function on its own period, in seconds, synchronously with the periodic methods. A Notifier runs on its own thread and lacks that guarantee. The scheduler's add periodic runs a data only function once per scheduler loop. Use a Timer inside a mechanism, add periodic for its own rate, command waits for sequences. And never block.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: A Half-Second Callback</div>
    <pre class="code"><code><span class="me">addPeriodic</span>(() -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"callback at "</span> + <span class="t">Timer</span>.<span class="me">getTimestamp</span>()), <span class="n">0.5</span>);</code></pre>''',
        "speak": "The lesson page has a simulation checklist. You add this one line to the constructor of your Robot class, plus the Timer import if it is missing.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>A line about every half second, even while disabled</span></li>
      <li><span class="num">2</span><span>Change 0.5 to 0.1: about ten lines per second</span></li>
      <li><span class="num">3</span><span>Change it to 5: about five seconds to the first line</span></li>
      <li><span class="num">4</span><span>The period is in seconds, so 5 is five seconds</span></li>
      <li><span class="num">5</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Run it, and a line prints about every half second, even while the robot is disabled. Change to point one for ten lines a second. Then change to five and wait about five seconds, because the period is in seconds. Undo your change afterward. That finishes the chapter; next is chapter thirty-six, Network Tables.",
    },
]
