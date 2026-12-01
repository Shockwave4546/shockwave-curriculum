BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 38 &middot; Command Scheduler</div>
      <h1>Requirements, Priorities and Interruption</h1>
      <p class="scr-sub">What the scheduler really does when commands collide, and default commands in depth.</p>
    </div>''',
        "speak": "Lesson 25.3 gave the short version: the higher or equal priority wins, and a default command runs when nothing else does. This lesson fills in what really happens when commands collide, including cases that surprise teams: a refused command that never says so, a routine a lower-priority button cannot break, and a canceled step that takes its whole routine with it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>A mechanism is a lock</span></li>
      <li><span class="num">2</span><span>The conflict rule, precisely</span></li>
      <li><span class="num">3</span><span>Effective priority</span></li>
      <li><span class="num">4</span><span>What interruption does to the loser</span></li>
      <li><span class="num">5</span><span>Canceling on purpose</span></li>
      <li><span class="num">6</span><span>Default commands in depth</span></li>
    </ul></div>''',
        "speak": "Here's the plan. A mechanism as a lock. The exact conflict rule, and how a refusal shows up. How a parent's priority protects its children. What happens to the command that loses. Canceling on purpose. And the details that decide how a default command behaves.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Mechanism Is a Lock</h2><ul>
      <li><span class="num">1</span><span>Only one command can hold it at a time</span></li>
      <li><span class="num">2</span><span>A command takes it by requiring the mechanism</span></li>
      <li><span class="num">3</span><span>Held until the command ends or is canceled</span></li>
      <li><span class="num">4</span><span>Keep hardware private; expose commands and read-only getters</span></li>
    </ul></div>''',
        "speak": "A mechanism is a lock that only one command can hold at a time. A command takes the lock by requiring the mechanism, and keeps it until the command ends or is canceled. The lock only works if every action goes through it. So keep a mechanism's hardware private and expose commands instead. If a command moves another mechanism's motor directly, the scheduler cannot see the conflict.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Who Holds the Lock?</div>
    <pre class="code"><code><span class="k">for</span> (<span class="t">Command</span> command : intake.<span class="me">getRunningCommands</span>())
{
    <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"intake is owned by "</span> + command.<span class="me">name</span>());
}</code></pre>''',
        "speak": "You can always ask who holds a mechanism. Get running commands returns the commands that currently require it, and this loop prints each one's name.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Conflict Rule</h2><ul>
      <li><span class="num">1</span><span>Compare priorities: default is 0, set with priority</span></li>
      <li><span class="num">2</span><span>Equal or higher wins; on a tie the newer command takes over</span></li>
      <li><span class="num">3</span><span>Lower is refused: it never starts</span></li>
      <li><span class="num">4</span><span>The running command is not disturbed, and nothing is thrown</span></li>
      <li><span class="num">5</span><span>Same rule for two commands queued in the same loop</span></li>
    </ul></div>''',
        "speak": "When a command asks for a mechanism that another command holds, the scheduler compares priorities. The newcomer only has to be equal or higher to win, and on a tie the newer command takes over. A lower priority is simply refused: it never starts, the running command is not disturbed, and no exception is thrown. The same rule applies between two commands queued in the same loop.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Is It Schedulable?</div>
    <pre class="code"><code><span class="t">Scheduler</span> scheduler = <span class="t">Scheduler</span>.<span class="me">getDefault</span>();
<span class="t">Scheduler</span>.<span class="t">ScheduleResult</span> result = scheduler.<span class="me">isSchedulable</span>(eject);

<span class="k">if</span> (result <span class="k">instanceof</span> <span class="t">Scheduler</span>.<span class="t">ScheduleResult</span>.<span class="t">LowerPriorityThanRunningCommand</span> refused)
{
    <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"eject would be refused by "</span> + refused.<span class="me">alreadyRunning</span>().<span class="me">name</span>());
}</code></pre>''',
        "speak": "Because a refusal is silent, schedule returns a result, and is schedulable asks the same question without scheduling anything. Here, if eject would be refused as lower priority than a running command, we print which command would refuse it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Refusal Types</h2><ul>
      <li><span class="num">1</span><span>LowerPriorityThanRunningCommand: the other is already running</span></li>
      <li><span class="num">2</span><span>LowerPriorityThanQueuedCommand: the other is queued this loop</span></li>
      <li><span class="num">3</span><span>RequiresUnsafeMechanisms: new in alpha 8, Lesson 38.4</span></li>
      <li><span class="num">4</span><span>AlreadyRunning: nothing changes</span></li>
    </ul></div>''',
        "speak": "The refusals are lower priority than running command, lower priority than queued command, and, new in alpha 8, requires unsafe mechanisms, which lesson 38.4 covers. A command that is already scheduled or running gives an already running result, and nothing changes. You will use this mostly in tests and debugging. If a button seems dead, a refusal is the first thing to suspect.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Effective Priority</h2><ul>
      <li><span class="num">1</span><span>A child awaited by a parent is not judged by its own priority alone</span></li>
      <li><span class="num">2</span><span>Effective priority: the highest of the child and all its parents</span></li>
      <li><span class="num">3</span><span>A newcomer must match that number</span></li>
    </ul></div>''',
        "speak": "Lesson 25.2 showed commands that await other commands. A child started that way is not judged by its own priority alone. Its effective priority is the highest priority among the child and all of its parents. A newcomer that conflicts with the child has to match that number.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Guarded Hold</div>
    <pre class="code"><code><span class="t">Command</span> hold = arm.<span class="me">run</span>(coroutine -&gt; coroutine.<span class="me">park</span>()).<span class="me">named</span>(<span class="s">"Hold"</span>);

<span class="t">Command</span> guarded = <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; coroutine.<span class="me">await</span>(hold))
    .<span class="me">withPriority</span>(<span class="n">5</span>)
    .<span class="me">named</span>(<span class="s">"Guarded Hold"</span>);</code></pre>''',
        "speak": "The guarded command requires nothing, but its child, hold, requires the arm at priority zero. Because the parent has priority five, hold now defends the arm at priority five.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Challengers</h2><ul>
      <li><span class="num">1</span><span>Priority 3: refused; guarded and hold keep running</span></li>
      <li><span class="num">2</span><span>Priority 5: accepted; hold is interrupted, guarded canceled with it</span></li>
      <li><span class="num">3</span><span>Priority 6: accepted; same outcome</span></li>
    </ul></div>''',
        "speak": "Three challengers that each require the arm. Priority three is below the effective five, so it is refused. Priority five is equal, and equal wins: hold is interrupted, and guarded is canceled with it. Priority six does the same. That is how a whole routine is made hard to interrupt without changing any step: put the priority on the command that owns the routine.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Interruption Does</h2><ul>
      <li><span class="num">1</span><span>The loser stops right where it last yielded</span></li>
      <li><span class="num">2</span><span>Code after its loop never runs</span></li>
      <li><span class="num">3</span><span>Cleanup belongs in a hook</span></li>
      <li><span class="num">4</span><span>The hook is a plain Runnable: it cannot yield</span></li>
    </ul></div>''',
        "speak": "When a command loses its mechanism, it stops right where it last yielded. The code after its loop never runs, which is why cleanup belongs in a hook. The hook is a plain runnable: it cannot yield, so do one quick thing, like setting a motor to zero.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Cleanup on Cancel</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Command</span> shootCommand()
{
    <span class="k">return</span> run(coroutine -&gt; {
        flywheel.<span class="me">setThrottle</span>(<span class="n">1.0</span>);
        coroutine.<span class="me">park</span>();
    }).<span class="me">whenCanceled</span>(() -&gt; flywheel.<span class="me">setThrottle</span>(<span class="n">0.0</span>)).<span class="me">withPriority</span>(<span class="n">5</span>).<span class="me">named</span>(<span class="s">"Shoot"</span>);
}</code></pre>''',
        "speak": "The shoot command spins the flywheel and parks. An interruption is a cancellation, so the when canceled hook runs and stops the flywheel. In alpha 8, when exited also runs, and it runs first; lesson 25.2 explains the difference.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Bigger Than One Command</h2><ul>
      <li><span class="num">1</span><span>Children never outlive their parent</span></li>
      <li><span class="num">2</span><span>Cancel a command and everything it started is canceled</span></li>
      <li><span class="num">3</span><span>Interrupt a step and the scheduler cancels the routine root</span></li>
      <li><span class="num">4</span><span>A sequence cannot quietly lose its middle step</span></li>
    </ul></div>''',
        "speak": "Two more rules when the loser is part of something bigger. Children never outlive their parent: cancel a command and everything it started is canceled too. And the interrupted command takes its whole routine with it. If a newcomer takes a mechanism from a step, the scheduler cancels the routine's root command, not just the step.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Canceling on Purpose</h2><ul>
      <li><span class="num">1</span><span>scheduler.cancel stops one command, running its cleanup</span></li>
      <li><span class="num">2</span><span>Does nothing if it was not scheduled</span></li>
      <li><span class="num">3</span><span>cancelAll stops everything: rarely what you want</span></li>
      <li><span class="num">4</span><span>To free one mechanism, cancel the commands that hold it</span></li>
    </ul></div>''',
        "speak": "You can cancel a command yourself. Cancel stops it, running its cleanup, and does nothing if it was not scheduled. Cancel all stops everything on every mechanism, which is rarely what you want. To free just one mechanism, cancel the commands that hold it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Release One Mechanism</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">void</span> release(<span class="t">Mechanism</span> mechanism)
{
    <span class="k">for</span> (<span class="t">Command</span> command : mechanism.<span class="me">getRunningCommands</span>())
    {
        <span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">cancel</span>(command);
    }
}</code></pre>''',
        "speak": "Get running commands hands back a copy of the list, so canceling inside the loop is safe. After the cancel, the mechanism is unowned until the next run, which is when its default command comes back.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Default Commands: Priority and Queueing</h2><ul>
      <li><span class="num">1</span><span>Its priority is the minimum another command needs to take over</span></li>
      <li><span class="num">2</span><span>Normally lowest priority, so anything can replace it</span></li>
      <li><span class="num">3</span><span>A high-priority default can block ordinary commands</span></li>
      <li><span class="num">4</span><span>Queued only when nothing running or queued requires the mechanism</span></li>
    </ul></div>''',
        "speak": "A default command is an ordinary command the scheduler starts for you. Its priority is the minimum another command needs to take the mechanism, so a default normally has lowest priority, and anything can replace it. W P I lib warns that a high-priority default can block ordinary commands from ever starting. It is queued only when nothing running or queued requires the mechanism.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Default Commands: Restarts and Rules</h2><ul>
      <li><span class="num">1</span><span>Comes back on the next run after the previous command ends</span></li>
      <li><span class="num">2</span><span>Starts over from the top every time: keep state in the mechanism</span></li>
      <li><span class="num">3</span><span>Can only require its own mechanism, or an exception is thrown</span></li>
      <li><span class="num">4</span><span>getDefaultCommand returns null if none was ever set</span></li>
    </ul></div>''',
        "speak": "It comes back on the next run. If another command finishes during a run, the default starts in the following run. It starts over from the top every time, so anything it must remember belongs in a field of the mechanism. It can only require its own mechanism, or set default command throws. And get default command returns null if none was ever set.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Hold-Position Default</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Arm</span>()
{
    setDefaultCommand(holdPositionCommand());
}

<span class="k">private</span> <span class="t">Command</span> holdPositionCommand()
{
    <span class="k">return</span> runRepeatedly(() -&gt; motor.<span class="me">setThrottle</span>(gravityCompensation()))
        .<span class="me">withPriority</span>(<span class="t">Command</span>.LOWEST_PRIORITY)
        .<span class="me">named</span>(<span class="s">"Hold Position"</span>);
}</code></pre>''',
        "speak": "A default that holds a position, like an arm fighting gravity, is a good fit, because the mechanism is always safe when no one else is commanding it. Setting the default does not start it. The scheduler starts it in its normal queueing step, the first loop in which nothing else owns the arm.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Every command at the same priority: button order decides</span></li>
      <li><span class="num">2</span><span>Reading a silent refusal as a broken button</span></li>
      <li><span class="num">3</span><span>A high-priority default command</span></li>
      <li><span class="num">4</span><span>cancelAll to free one mechanism</span></li>
      <li><span class="num">5</span><span>Expecting an interrupted command to finish its body</span></li>
      <li><span class="num">6</span><span>Expecting a default to remember where it was</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Same priority everywhere means that on a tie, the order buttons are pressed decides. A silent refusal is not a broken button: check the result first. A high-priority default refuses lower commands. Do not use cancel all to free one mechanism. An interrupted command stops at its last yield, so use when canceled. And a default command starts over each time, so keep its state in the mechanism.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A mechanism is a lock; getRunningCommands says who holds it</span></li>
      <li><span class="num">2</span><span>Equal or higher wins, newer on a tie; lower is silently refused</span></li>
      <li><span class="num">3</span><span>A parent priority protects the whole routine</span></li>
      <li><span class="num">4</span><span>Interrupted: stops at last yield, cancel hook runs, routine canceled</span></li>
      <li><span class="num">5</span><span>cancel stops one command; free a mechanism by canceling its commands</span></li>
      <li><span class="num">6</span><span>A default is queued only when the mechanism is free, and starts from the top</span></li>
    </ul></div>''',
        "speak": "Key takeaways. A mechanism is a lock. Equal or higher priority takes it, newer on a tie, and lower is silently refused, with a result that says so. A parent's priority protects its children. An interrupted command stops at its last yield, its cancel hook runs, and a newcomer that interrupts a step cancels the whole routine. And a default command is queued only when the mechanism is free, and starts from the top each time.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Slow Command</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Command</span> slowCommand()
{
    <span class="k">return</span> run(coroutine -&gt; {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"slow start"</span>);
        coroutine.<span class="me">park</span>();
    }).<span class="me">whenCanceled</span>(() -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"slow canceled"</span>)).<span class="me">withPriority</span>(<span class="n">2</span>).<span class="me">named</span>(<span class="s">"Slow"</span>);
}</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. Add these two commands to one of your mechanisms, and bind each to its own driver button with on true. Here is the slow command, at priority two.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Fast Command</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Command</span> fastCommand()
{
    <span class="k">return</span> run(coroutine -&gt; {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"fast start"</span>);
        coroutine.<span class="me">park</span>();
    }).<span class="me">whenCanceled</span>(() -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"fast canceled"</span>)).<span class="me">withPriority</span>(<span class="n">2</span>).<span class="me">named</span>(<span class="s">"Fast"</span>);
}</code></pre>''',
        "speak": "And the fast command, also priority two. Each prints when it starts and when it is canceled.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Slow then fast, both priority 2: slow start, slow canceled, fast start</span></li>
      <li><span class="num">2</span><span>Fast at priority 1: only slow start; the fast command is refused</span></li>
      <li><span class="num">3</span><span>Fast first, then slow: fast start, fast canceled, slow start</span></li>
      <li><span class="num">4</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Press slow, then fast: slow start, slow canceled, fast start, because the newer command wins the tie. Change fast to priority one, and you see only slow start, because fast was silently refused. Press fast first and slow second, and slow beats the running fast. Then undo your changes. Next up, lesson 38.3: scopes, including robot-mode scopes.",
    },
]
