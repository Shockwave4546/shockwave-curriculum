BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 38 &middot; Command Scheduler</div>
      <h1>How the Scheduler Runs Commands</h1>
      <p class="scr-sub">One thread, taking turns, and the pause that makes it work.</p>
    </div>''',
        "speak": "Lesson 25.3 listed the six steps of one scheduler run. This lesson zooms in on the last step, run every running command, and on the trick that makes it possible: a command is a method that can pause in the middle and continue later. Everything in this chapter builds on that.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>One thread, taking turns</span></li>
      <li><span class="num">2</span><span>A command is a method that can pause</span></li>
      <li><span class="num">3</span><span>What counts as a yield point</span></li>
      <li><span class="num">4</span><span>The order inside one loop</span></li>
      <li><span class="num">5</span><span>Queued, running, finished</span></li>
      <li><span class="num">6</span><span>When a command throws</span></li>
      <li><span class="num">7</span><span>Staying on the thread, and timing it</span></li>
    </ul></div>''',
        "speak": "Here's the plan. How one thread shares the robot between commands. How a command can pause and resume with its local variables intact. Which calls count as a pause. The order commands run in. A command's three states. What happens when one throws. And how to measure where the loop time goes.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Thread, Taking Turns</h2><ul>
      <li><span class="num">1</span><span>Step 6 calls the commands one at a time</span></li>
      <li><span class="num">2</span><span>On the same thread that called run</span></li>
      <li><span class="num">3</span><span>A command keeps the robot until it hands control back</span></li>
      <li><span class="num">4</span><span>That is cooperative scheduling</span></li>
      <li><span class="num">5</span><span>Only one command runs at a time: no locks needed</span></li>
    </ul></div>''',
        "speak": "The scheduler gives no command its own thread. At step six it calls the commands one at a time, on the thread that called run. A command has the robot to itself until it hands control back, and nothing else can happen meanwhile, not another command, a trigger check, or a controller read. That is cooperative scheduling. The good news: two commands can never change a field at the same instant, so you need no locks.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Yield Means</h2><ul>
      <li><span class="num">1</span><span>Co-routine yield: I am done for this loop</span></li>
      <li><span class="num">2</span><span>Run the next command</span></li>
      <li><span class="num">3</span><span>Come back to me in the next loop</span></li>
    </ul></div>''',
        "speak": "Handing control back is what co-routine yield does. It means: I am done for this loop, run the next command, and come back to me in the next loop.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Pulsing Command</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Command</span> pulseCommand(<span class="k">int</span> count)
{
    <span class="k">return</span> run(coroutine -&gt; {
        <span class="k">int</span> pulses = <span class="n">0</span>;
        <span class="k">while</span> (pulses &lt; count)
        {
            pulses++;
            motor.<span class="me">setThrottle</span>(pulses % <span class="n">2</span> == <span class="n">1</span> ? <span class="n">0.5</span> : <span class="n">0.0</span>);
            coroutine.<span class="me">yield</span>();
        }
        motor.<span class="me">setThrottle</span>(<span class="n">0.0</span>);
    }).<span class="me">named</span>(<span class="s">"Pulse Motor"</span>);
}</code></pre>''',
        "speak": "A normal Java method runs top to bottom and returns. This command body can stop in the middle and, twenty milliseconds later, carry on from the same line with every local variable intact. Pulses is a local variable, not a field. It survives because the yield freezes the command's whole call stack, and the scheduler thaws it in the next loop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Life of Pulse Command 3</h2><ul>
      <li><span class="num">1</span><span>Loop 1: starts, pulses is 1, motor 0.5, yields</span></li>
      <li><span class="num">2</span><span>Loop 2: resumes, pulses is 2, motor 0.0, yields</span></li>
      <li><span class="num">3</span><span>Loop 3: resumes, pulses is 3, motor 0.5, yields</span></li>
      <li><span class="num">4</span><span>Loop 4: resumes, the condition is false, motor 0.0, the body ends</span></li>
    </ul></div>''',
        "speak": "Follow pulse command with a count of three. Loop one: it starts, sets pulses to one, the motor to half power, and yields. Loop two: it resumes, pulses is two, motor off, yields. Loop three: pulses is three, motor on, yields. Loop four: it resumes, the loop condition is false, the motor stops, and the body ends.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Mounted: Freeze and Thaw</h2><ul>
      <li><span class="num">1</span><span>Mounted means running its turn</span></li>
      <li><span class="num">2</span><span>Load the frozen stack, run to the next yield, freeze again</span></li>
      <li><span class="num">3</span><span>Built on Java continuations, which Java 17 lacks</span></li>
      <li><span class="num">4</span><span>v2 needed a field and initialize; v3 needs only a local variable</span></li>
      <li><span class="num">5</span><span>It starts fresh every time it is scheduled</span></li>
    </ul></div>''',
        "speak": "The scheduler calls a command mounted while it runs its turn: it loads the frozen stack, lets the code run to the next yield, then freezes it again. W P I lib builds this on a Java feature called continuations, which Java seventeen does not have. In version two you stored pulses in a field and reset it in initialize. In version three a local variable is enough, and it starts fresh every time the command is scheduled.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Counts as a Yield Point</h2><ul>
      <li><span class="num">1</span><span>coroutine.yield: pause until the next loop</span></li>
      <li><span class="num">2</span><span>wait and waitUntil: pause until time passes or a condition is true</span></li>
      <li><span class="num">3</span><span>await, awaitAll, awaitAny: pause until other commands finish</span></li>
      <li><span class="num">4</span><span>park: pause until something cancels the command</span></li>
    </ul></div>''',
        "speak": "Co-routine yield is not the only pause. Wait and wait until pause for a time or a condition. Await, await all and await any pause until other commands finish. Park pauses until something cancels the command. A while loop in a command must reach one of these on every pass. W P I lib's build has a compiler check that reports a missing co-routine yield, but the safest habit is to find the yield in every loop you write.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Order Inside One Loop</h2><ul>
      <li><span class="num">1</span><span>Newest command first, oldest last</span></li>
      <li><span class="num">2</span><span>A finished child lets its parent resume in the same loop</span></li>
      <li><span class="num">3</span><span>Without this, every level of nesting would cost 20 ms</span></li>
      <li><span class="num">4</span><span>Do not depend on which of two unrelated commands runs first</span></li>
    </ul></div>''',
        "speak": "Inside step six, the scheduler runs commands from newest to oldest. The reason: when a child finishes, its parent can notice in the same loop, instead of waiting an extra twenty milliseconds at every level of nesting. But the order is a detail of today's implementation, and the source says it may be refined. So never write a command that only works if it runs before or after another.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Parent That Awaits a Child</div>
    <pre class="code"><code><span class="t">Command</span> parent = <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; {
    <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"parent: start"</span>);
    coroutine.<span class="me">await</span>(feeder.<span class="me">pulseCommand</span>(<span class="n">1</span>));
    <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"parent: child finished"</span>);
}).<span class="me">named</span>(<span class="s">"Parent"</span>);</code></pre>''',
        "speak": "Here a parent awaits a child. When the parent first runs, await schedules the child. A command started from inside another command skips the queue, so the child takes its first turn immediately, inside the parent's turn. Then the parent pauses until the child ends.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">What Prints</div>
    <pre class="code"><code>loop 1: parent: start, then the child's first turn
loop 2: the child finishes, then the parent resumes: parent: child finished</code></pre>''',
        "speak": "Loop one: the parent starts, then the child's first turn. Loop two: the child finishes, and then the parent resumes and prints that the child finished. The child runs before the parent in loop two, because newest goes first, so the parent sees the child is done and carries on right away.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Asking About a Command</div>
    <pre class="code"><code><span class="t">Scheduler</span> scheduler = <span class="t">Scheduler</span>.<span class="me">getDefault</span>();
scheduler.<span class="me">isScheduled</span>(command);   <span class="c">// queued, waiting to be promoted: true only before it starts</span>
scheduler.<span class="me">isRunning</span>(command);     <span class="c">// started, mounted every loop</span>
scheduler.<span class="me">isScheduledOrRunning</span>(command);</code></pre>''',
        "speak": "The scheduler can answer for each state. Is scheduled is true only while a command is queued, waiting to be promoted. Is running is true once it has started and is mounted every loop. Is scheduled or running covers both.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Queued, Running, Finished</h2><ul>
      <li><span class="num">1</span><span>Scheduled from outside a command: queued</span></li>
      <li><span class="num">2</span><span>Next promotion step starts it, first turn in that same run</span></li>
      <li><span class="num">3</span><span>Body returns: removed, cleanup runs, mechanisms released</span></li>
    </ul></div>''',
        "speak": "Scheduling a command from outside any command, say from a trigger or an opmode's start, queues it. The next promotion step, step five in lesson 25.3, starts it, and it takes its first turn in that same run. When its body returns, the scheduler removes it, runs its cleanup, when exited or when canceled, and releases its mechanisms.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When a Command Throws</h2><ul>
      <li><span class="num">1</span><span>The scheduler removes that command</span></li>
      <li><span class="num">2</span><span>It cancels every command above and below it in the tree</span></li>
      <li><span class="num">3</span><span>It reports the failure, then rethrows out of run</span></li>
      <li><span class="num">4</span><span>Uncaught, the robot program crashes</span></li>
      <li><span class="num">5</span><span>Fix the bug; do not wrap run in a try</span></li>
    </ul></div>''',
        "speak": "If a command's body throws an exception, the scheduler removes it, cancels every command above and below it in the same tree, reports the failure, and rethrows the exception out of run. If nothing catches it, the robot program crashes. W P I lib rewrites the stack trace to point at the line that scheduled the command. Find and fix the exception, instead of hiding it with a try around run.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Stay on the Scheduler Thread</h2><ul>
      <li><span class="num">1</span><span>Schedule and cancel from the thread that calls run</span></li>
      <li><span class="num">2</span><span>That means robot periodic code, triggers and commands</span></li>
      <li><span class="num">3</span><span>No virtual threads for commands</span></li>
      <li><span class="num">4</span><span>No locks or atomics: they do not make co-routine commands safe</span></li>
    </ul></div>''',
        "speak": "The scheduler is designed for a single thread. Schedule and cancel commands from the same thread that calls run, which in a robot project means from periodic code, triggers and commands. Do not run commands in virtual threads, and do not reach for locks or atomics: W P I lib's documentation says they do not make co-routine commands safe. It is the same rule as lesson 35.1: one loop, no blocking, no extra threads.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">How Long Did That Take?</div>
    <pre class="code"><code><span class="k">double</span> wholeLoopMs = scheduler.<span class="me">lastRuntimeMs</span>();                 <span class="c">// the last run() call</span>
<span class="k">double</span> oneCommandMs = scheduler.<span class="me">lastCommandRuntimeMs</span>(command);  <span class="c">// that command's last turn</span>
<span class="k">double</span> totalMs = scheduler.<span class="me">totalRuntimeMs</span>(command);             <span class="c">// all its turns since it was scheduled</span></code></pre>''',
        "speak": "A command that does too much in one turn delays everything after it, so the scheduler measures itself. Last runtime is the whole last run call. Last command runtime is one command's last turn. Total runtime is all its turns since it was scheduled.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Numbers</h2><ul>
      <li><span class="num">1</span><span>Per-command numbers return minus 1 for a command that is not running</span></li>
      <li><span class="num">2</span><span>Last runtime near 20 ms: the loop is about to overrun</span></li>
      <li><span class="num">3</span><span>The per-command numbers show where to look</span></li>
    </ul></div>''',
        "speak": "The per-command numbers return minus one for a command that is not running. If last runtime is regularly near twenty milliseconds, the loop is about to overrun, as in lesson 35.1, and the per-command numbers tell you where to look.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Reading a yield as stop the command</span></li>
      <li><span class="num">2</span><span>A loop with no yield point</span></li>
      <li><span class="num">3</span><span>Expecting locals to last across scheduled runs</span></li>
      <li><span class="num">4</span><span>Depending on the order of two unrelated commands</span></li>
      <li><span class="num">5</span><span>Catching an exception around run to keep the robot alive</span></li>
    </ul></div>''',
        "speak": "Pitfalls. A yield only pauses a command; the code after it still runs. A loop with no yield makes everything else wait, and a loop that never ends hangs the robot. Locals survive yields inside one run, but start fresh each time the command is scheduled. Never depend on the order of unrelated commands. And never catch an exception around run: the failed tree is already canceled, and the real bug is hidden.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>One thread, one command at a time: cooperative scheduling</span></li>
      <li><span class="num">2</span><span>yield freezes the call stack; the scheduler resumes it next loop</span></li>
      <li><span class="num">3</span><span>Yield, wait, waitUntil, await, awaitAll, awaitAny, park: every loop needs one</span></li>
      <li><span class="num">4</span><span>Newest first; a child started inside a command runs at once</span></li>
      <li><span class="num">5</span><span>An exception cancels its tree and is rethrown from run</span></li>
      <li><span class="num">6</span><span>The runtime methods show where loop time goes</span></li>
    </ul></div>''',
        "speak": "Key takeaways. The scheduler runs one command at a time on one thread, and a command keeps the robot until it yields. Yield freezes the call stack, locals included, and the scheduler resumes it next loop. Every loop in a command needs a yield point. Commands run newest first. An exception cancels its tree and is rethrown. And the runtime methods show where loop time goes.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Count Command</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Command</span> countCommand()
{
    <span class="k">return</span> run(coroutine -&gt; {
        <span class="k">int</span> loop = <span class="n">1</span>;
        <span class="k">while</span> (loop &lt;= <span class="n">5</span>)
        {
            <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"count "</span> + loop);
            loop++;
            coroutine.<span class="me">yield</span>();
        }
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"count done"</span>);
    }).<span class="me">named</span>(<span class="s">"Count"</span>);
}</code></pre>''',
        "speak": "The lesson page has a checklist for desktop simulation. Add this command to a mechanism. It only prints, so it needs no hardware. Schedule it from a button binding.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run it: count 1 to 5 about 20 ms apart, then count done</span></li>
      <li><span class="num">2</span><span>Delete the yield line: the build should stop with a missing yield message, or all lines print at once</span></li>
      <li><span class="num">3</span><span>Print the last runtime in robot periodic: far below 20 ms</span></li>
      <li><span class="num">4</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Run it, and count one through five print about twenty milliseconds apart, then count done. Delete the yield line, and the compiler check should stop the build; if it builds anyway, everything prints in a single loop. Then print the last runtime from robot periodic, and it should be far below twenty milliseconds. Undo your changes. Next up, lesson 38.2: requirements, priorities and interruption.",
    },
]
