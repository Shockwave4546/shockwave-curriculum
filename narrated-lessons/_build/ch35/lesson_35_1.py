BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 35 &middot; WPILib Timers</div>
      <h1>The Non-Blocking Rule</h1>
      <p class="scr-sub">Why robot code never waits, and what to do instead.</p>
    </div>''',
        "speak": "Chapter thirty-four gave your numbers units. This chapter is about time. Run the feeder for two seconds sounds like three lines of code: turn it on, wait two seconds, turn it off. In robot code, that exact recipe is forbidden. This lesson explains why, and the next two lessons give you the tool that replaces it, W P I lib's Timer class.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>35.1: the non-blocking rule</span></li>
      <li><span class="num">2</span><span>35.2: the Timer class</span></li>
      <li><span class="num">3</span><span>35.3: timing patterns</span></li>
      <li><span class="num">4</span><span>35.4: scheduling functions</span></li>
    </ul></div>''',
        "speak": "Here's the plan. This lesson is the rule itself. Lesson 35.2 is the Timer class, a stopwatch that never blocks. 35.3 is two patterns you will use constantly, pulsing and stable signals. And 35.4 is add periodic, plus a guide to which timing tool fits which job.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Robot Loop</h2><ul>
      <li><span class="num">1</span><span>Your code runs once per loop, not continuously like main</span></li>
      <li><span class="num">2</span><span>The default loop period is 20 ms: 50 loops every second</span></li>
      <li><span class="num">3</span><span>TimedRobot.DEFAULT_PERIOD is 0.02 seconds; OpModeRobot has the same default</span></li>
      <li><span class="num">4</span><span>Periodic code and the Commands v3 scheduler run on the same thread</span></li>
    </ul></div>''',
        "speak": "Your robot code does not run continuously like a main method. W P I lib calls it once per loop, and the default loop period is twenty milliseconds, which is fifty loops every second. Periodic methods, and the Commands v3 scheduler that runs inside them, are called synchronously on the same thread. There is one worker, and everything takes turns.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Worker, Everyone Takes Turns</h2><ul>
      <li><span class="num">1</span><span>Reading the driver's controller</span></li>
      <li><span class="num">2</span><span>Running every command and trigger</span></li>
      <li><span class="num">3</span><span>Your subsystem and sensor code</span></li>
      <li><span class="num">4</span><span>Everything else in your periodic methods</span></li>
      <li><span class="num">5</span><span>You borrow a few milliseconds, and hand them back before the next tick</span></li>
    </ul></div>''',
        "speak": "That one worker reads the driver's controller, runs every command and trigger, runs your subsystem and sensor code, and everything else you wrote in a periodic method. You do not own the loop. You borrow a few milliseconds of it each time W P I lib calls you, and you must hand it back before the next twenty millisecond tick.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Blocking With a Delay</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">void</span> <span class="me">shoot</span>()
{
    feeder.<span class="me">setThrottle</span>(<span class="n">1.0</span>);
    <span class="t">Timer</span>.<span class="me">delay</span>(<span class="n">2.0</span>);
    feeder.<span class="me">setThrottle</span>(<span class="n">0.0</span>);
}</code></pre>''',
        "speak": "Suppose a shot should run the feeder for two seconds. The obvious version waits right where it stands. Turn the feeder on, call Timer dot delay with two seconds, then turn it off. It reads nicely. It is also the code this lesson tells you never to write.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Delay Really Does</h2><ul>
      <li><span class="num">1</span><span>Timer.delay wraps Java's Thread.sleep</span></li>
      <li><span class="num">2</span><span>It sleeps the one thread the loop runs on</span></li>
      <li><span class="num">3</span><span>Two seconds is 100 skipped loops</span></li>
      <li><span class="num">4</span><span>No controller input is read, and the scheduler does not run</span></li>
      <li><span class="num">5</span><span>No sensor is checked, and motors keep their last value</span></li>
    </ul></div>''',
        "speak": "Timer dot delay is a wrapper around Java's Thread dot sleep. It sleeps the one thread the loop runs on. For two seconds, which is a hundred skipped loops, no controller input is read, the scheduler never runs, and your code checks no sensor. Worst of all, motors keep running at the last value you gave them, so a moving drivetrain keeps moving, and your code cannot stop it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Watchdog Notices</h2><ul>
      <li><span class="num">1</span><span>WPILib times every loop with a watchdog</span></li>
      <li><span class="num">2</span><span>A TimedRobot reports Loop time of 0.02s overrun to the Driver Station</span></li>
      <li><span class="num">3</span><span>In OpModeRobot, the same condition is raised as an alert</span></li>
      <li><span class="num">4</span><span>Seeing it means something in your code blocked: find it</span></li>
    </ul></div>''',
        "speak": "W P I lib notices, too. It times every loop with a watchdog. When a loop takes longer than its period, a Timed Robot reports a warning, loop time of point zero two seconds overrun, to the Driver Station. In the command based Op Mode Robot framework, the same condition is raised as an alert. If you see that message in your logs, something in your code blocked, and you should find it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Busy Loops: Waiting by Spinning</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">void</span> <span class="me">raiseArm</span>()
{
    arm.<span class="me">setThrottle</span>(<span class="n">0.5</span>);
    <span class="k">while</span> (!<span class="me">armIsAtTop</span>())
    {
        <span class="c">// do nothing, just keep checking</span>
    }
    arm.<span class="me">setThrottle</span>(<span class="n">0.0</span>);
}</code></pre>''',
        "speak": "A busy loop waits by repeating a check until it passes, instead of sleeping. Here the arm moves up while a while loop keeps asking whether it is at the top. It blocks exactly like a delay, and the empty loop body just spins.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Busy Loop Can Hang Forever</h2><ul>
      <li><span class="num">1</span><span>It blocks exactly like delay</span></li>
      <li><span class="num">2</span><span>If the value it checks is updated by code in a later loop...</span></li>
      <li><span class="num">3</span><span>...that loop cannot start until this one ends</span></li>
      <li><span class="num">4</span><span>...and this one cannot end until the value changes</span></li>
      <li><span class="num">5</span><span>The robot code hangs</span></li>
    </ul></div>''',
        "speak": "A busy loop can be even worse. Suppose the value it checks is updated by code that would only run in a later loop. That later loop cannot start until this loop ends, and this loop cannot end until the value changes. Neither can ever happen, so the robot code simply hangs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Rule: Remember, Return, Check Again</h2><ul>
      <li><span class="num">1</span><span>Never wait inside a periodic method</span></li>
      <li><span class="num">2</span><span>Record what you are waiting for, return, and check again next loop</span></li>
      <li><span class="num">3</span><span>You do not pause time: you write down where you are in the job</span></li>
      <li><span class="num">4</span><span>That information must live in fields, not local variables</span></li>
    </ul></div>''',
        "speak": "The non-blocking rule is one sentence. Never wait inside a periodic method. Record what you are waiting for, return, and check again next loop. You do not pause time. You write down where you are in the job, finish in a few microseconds, and let the framework call you again. That written down information must live in fields, because local variables vanish when the method returns.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Feeder, Non-Blocking</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Feeder</span>
{
    <span class="k">private</span> <span class="k">static</span> <span class="k">final</span> <span class="k">int</span> RUN_LOOPS = <span class="n">100</span>; <span class="c">// 100 loops x 20 ms = 2 seconds</span>
    <span class="k">private</span> <span class="k">final</span> <span class="t">DriveMotor</span> motor = <span class="k">new</span> <span class="t">DriveMotor</span>(<span class="n">4</span>);
    <span class="k">private</span> <span class="k">int</span> loopsLeft = <span class="n">0</span>;

    <span class="k">public</span> <span class="k">void</span> <span class="me">shoot</span>()
    {
        motor.<span class="me">setThrottle</span>(<span class="n">1.0</span>);
        loopsLeft = RUN_LOOPS;
    }

    <span class="c">// Called once every loop</span>
    <span class="k">public</span> <span class="k">void</span> <span class="me">update</span>()
    {
        <span class="k">if</span> (loopsLeft &gt; <span class="n">0</span>)
        {
            loopsLeft--;
            <span class="k">if</span> (loopsLeft == <span class="n">0</span>)
            {
                motor.<span class="me">setThrottle</span>(<span class="n">0.0</span>);
            }
        }
    }
}</code></pre>''',
        "speak": "Here is the feeder done the right way, with a counter. Run loops is one hundred, because a hundred loops of twenty milliseconds is two seconds. The shoot method turns the motor on and sets the counter. The update method, called every loop, counts down and turns the motor off when the counter reaches zero.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How the Counter Works</h2><ul>
      <li><span class="num">1</span><span>shoot() turns the motor on and returns at once</span></li>
      <li><span class="num">2</span><span>update() runs every loop and counts down</span></li>
      <li><span class="num">3</span><span>On the hundredth call it turns the motor off</span></li>
      <li><span class="num">4</span><span>The other 99 loops run at full speed: steering, scheduler, everything</span></li>
      <li><span class="num">5</span><span>Weakness: it counts loops and assumes each is exactly 20 ms</span></li>
    </ul></div>''',
        "speak": "Shoot returns at once. Update counts down, and on the hundredth call it turns the motor off. In between, the other ninety-nine loops run at full speed. The driver can steer, the scheduler runs, and a second shoot call can even restart the countdown. The weakness is that it counts loops and treats each as exactly twenty milliseconds. If a loop runs late, two seconds of loops take longer than two real seconds. Lesson 35.2 fixes that with a Timer.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Commands Follow the Same Rule</h2><ul>
      <li><span class="num">1</span><span>A Commands v3 command body looks like a straight-line script</span></li>
      <li><span class="num">2</span><span>It is tempting to write Thread.sleep or Timer.delay in it</span></li>
      <li><span class="num">3</span><span>Do not: the scheduler runs on the robot loop, so every command freezes</span></li>
      <li><span class="num">4</span><span>The v3 way to wait is the coroutine</span></li>
    </ul></div>''',
        "speak": "The rule applies inside commands too. A Commands v3 command body looks like a straight line script, so writing Thread dot sleep or Timer dot delay in it is tempting. Do not. A command runs on the scheduler, and the scheduler runs on the robot loop, so a sleeping command freezes every other command. The v3 way to wait is the coroutine.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Waiting With a Coroutine</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Command</span> <span class="me">shootCommand</span>()
{
    <span class="k">return</span> <span class="me">run</span>(coroutine -&gt; {
        motor.<span class="me">setThrottle</span>(<span class="n">1.0</span>);
        coroutine.<span class="me">wait</span>(<span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">2.0</span>));
        motor.<span class="me">setThrottle</span>(<span class="n">0.0</span>);
    }).<span class="me">named</span>(<span class="s">"Shoot"</span>);
}</code></pre>''',
        "speak": "This command turns the feeder on, calls coroutine dot wait with two seconds, then turns it off. The wait does not sleep the thread. It yields.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Yielding, Not Sleeping</h2><ul>
      <li><span class="num">1</span><span>coroutine.wait yields to the scheduler</span></li>
      <li><span class="num">2</span><span>It means: pause me here, resume me after two seconds</span></li>
      <li><span class="num">3</span><span>Everything else keeps running meanwhile</span></li>
      <li><span class="num">4</span><span>The wait is rounded up to a multiple of the scheduler loop: 20 ms</span></li>
    </ul></div>''',
        "speak": "Coroutine dot wait tells the scheduler, pause me here, and resume me once two seconds have passed. The scheduler goes on running everything else, so the waiting is non-blocking by construction. That is the whole reason commands are built on coroutines. One consequence: the wait is only as precise as the scheduler loop, so with twenty milliseconds, a wait is rounded up to a multiple of twenty milliseconds.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Calling Timer.delay or Thread.sleep in periodic code or a command</li>
      <li><span class="check">!</span>Waiting with a while loop: it blocks, and can hang forever</li>
      <li><span class="check">!</span>Keeping the wait state in a local variable instead of a field</li>
      <li><span class="check">!</span>Treating a loop count as exact time</li>
      <li><span class="check">!</span>Ignoring the loop overrun message</li>
    </ul></div>''',
        "speak": "Five pitfalls. Calling Timer dot delay or Thread dot sleep in periodic code or a command; even a hundred milliseconds is five skipped loops. Waiting with a while loop. Keeping wait state in a local variable that disappears on return. Treating a loop count as exact time. And ignoring the loop overrun message in your logs.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Periodic code runs once per loop, 20 ms by default, on a single thread.</li>
      <li><span class="check">&#10003;</span>Timer.delay and Thread.sleep pause that thread; motors keep their last values.</li>
      <li><span class="check">&#10003;</span>A busy while loop blocks the same way, and can hang forever.</li>
      <li><span class="check">&#10003;</span>Never wait in a periodic method: record it in fields, return, check next loop.</li>
      <li><span class="check">&#10003;</span>In a Commands v3 command, wait with coroutine.wait, which yields.</li>
    </ul></div>''',
        "speak": "To recap. Periodic code runs once per loop on a single thread. Timer dot delay and Thread dot sleep pause that thread while motors keep their last values. A busy loop blocks the same way and can hang forever. The rule is never wait; record it in fields, return, and check next loop. And inside a command, wait with coroutine dot wait.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Count the Loops</div>
    <pre class="code"><code>loopCount++;
<span class="k">if</span> (loopCount % <span class="n">50</span> == <span class="n">0</span>)
{
    <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"loops so far: "</span> + loopCount);
}</code></pre>''',
        "speak": "Now try it. The lesson page has a checklist to run in simulation. You add a loop counter to robot periodic, using the lines on screen.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add a field loopCount and the lines above to robotPeriodic()</span></li>
      <li><span class="num">2</span><span>Simulate: you should see 50 loops per second</span></li>
      <li><span class="num">3</span><span>Add Timer.delay(0.5) and watch each loop take half a second</span></li>
      <li><span class="num">4</span><span>Delete the delay: that difference is the cost of one blocking line</span></li>
      <li><span class="num">5</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "The checklist on the lesson page walks you through it. You count loops and see fifty per second. Then you add one half second delay and watch each loop crawl. Delete it, and undo everything before you finish; do not commit these changes. Next up, lesson 35.2: the Timer class.",
    },
]
