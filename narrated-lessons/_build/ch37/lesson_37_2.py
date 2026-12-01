BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 37 &middot; WPILib Commands</div>
      <h1>Compositions in Depth</h1>
      <p class="scr-sub">Who ends the group, and what it owns.</p>
    </div>''',
        "speak": "Lesson 25.2 introduced sequence, parallel and race, plus until and with timeout. An autonomous routine needs more precision. A fourth shape. Exact rules for when a group ends. What a timeout really does. And which mechanisms a group holds while it runs. This lesson fills those in.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Four shapes, decided by who ends the group</span></li>
      <li><span class="num">2</span><span>A composition is fork and await</span></li>
      <li><span class="num">3</span><span>Names</span></li>
      <li><span class="num">4</span><span>Timeouts and until, precisely</span></li>
      <li><span class="num">5</span><span>What a group owns</span></li>
    </ul></div>''',
        "speak": "Here's the plan. The four shapes, each decided by what ends the group. How a composition is just a command that uses fork and await. Naming groups. Timeouts and until in exact detail. And what a group owns while it runs, which surprises many teams.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Four Shapes</h2><ul>
      <li><span class="num">1</span><span>Sequence: finishes when the last step finishes</span></li>
      <li><span class="num">2</span><span>Parallel: finishes when EVERY member finishes</span></li>
      <li><span class="num">3</span><span>Race: finishes when the FIRST member finishes</span></li>
      <li><span class="num">4</span><span>Deadline: finishes when the REQUIRED members finish</span></li>
    </ul></div>''',
        "speak": "Every composition answers one question: what makes the group finish? A sequence ends when its last step ends. A parallel group ends when every member ends. A race ends when the first member ends. And the fourth shape, a deadline, ends when its required members end. Lesson 25.2 left the deadline out.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How to Build Each Shape</h2><ul>
      <li><span class="num">1</span><span>Sequence: Command.sequence(a, b, c) or a.andThen(b)</span></li>
      <li><span class="num">2</span><span>Parallel: Command.parallel(a, b) or a.alongWith(b)</span></li>
      <li><span class="num">3</span><span>Race: Command.race(a, b) or a.raceWith(b)</span></li>
      <li><span class="num">4</span><span>Deadline: Command.parallel(a).optional(b, c)</span></li>
    </ul></div>''',
        "speak": "Sequence is Command dot sequence, or and then. Parallel is Command dot parallel, or along with. Race is Command dot race, or race with. And a deadline is Command dot parallel of the required member, then dot optional with the members that are only along for the ride.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Deadline</div>
    <pre class="code"><code><span class="t">Command</span> pickUp = <span class="t">Command</span>.<span class="me">parallel</span>(drive.<span class="me">driveForCommand</span>(<span class="n">0.4</span>, <span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">2</span>)))
    .<span class="me">optional</span>(intake.<span class="me">runCommand</span>())
    .<span class="me">named</span>(<span class="s">"Drive And Intake"</span>);</code></pre>''',
        "speak": "Drive to the game piece while the intake runs. The drive decides when the group ends. When every required member has finished, the optional ones still running are canceled. Intake run command would run forever on its own, so a plain parallel group could never finish. As an optional member, it is canceled when the drive ends.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Class Behind All Three</h2><ul>
      <li><span class="num">1</span><span>ParallelGroup is built from two sets: required and optional</span></li>
      <li><span class="num">2</span><span>Parallel: only required members</span></li>
      <li><span class="num">3</span><span>Race: only optional members</span></li>
      <li><span class="num">4</span><span>Deadline: some of each</span></li>
      <li><span class="num">5</span><span>alongWith adds required; raceWith adds optional</span></li>
    </ul></div>''',
        "speak": "Behind the scenes, all three parallel shapes are one class, Parallel Group, built from two sets, required members and optional members. A parallel group has only required members. A race has only optional members. A deadline has some of each. In chained form, along with adds required members and race with adds optional ones.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Composition Is a Command</h2><ul>
      <li><span class="num">1</span><span>A sequence is a loop that awaits each step in order</span></li>
      <li><span class="num">2</span><span>A parallel group forks its optional members, then awaits every required member</span></li>
      <li><span class="num">3</span><span>A race awaits the first optional member to finish</span></li>
      <li><span class="num">4</span><span>When the body returns, the scheduler cancels any child still running</span></li>
    </ul></div>''',
        "speak": "You already know coroutine fork and await from Lesson 25.2. The built-in groups are nothing more than commands whose body uses them. A sequence awaits each step in order. A parallel group forks its optional members, then awaits every required member. And when a group's body returns, the scheduler cancels any child still running. That is the deadline rule, and it means you can rewrite any group by hand.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Deadline in the Await Style</div>
    <pre class="code"><code><span class="t">Command</span> pickUp = <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; {
    coroutine.<span class="me">fork</span>(intake.<span class="me">runCommand</span>());
    coroutine.<span class="me">await</span>(drive.<span class="me">driveForCommand</span>(<span class="n">0.4</span>, <span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">2</span>)));
}).<span class="me">named</span>(<span class="s">"Drive And Intake"</span>);</code></pre>''',
        "speak": "Here is the same deadline written by hand. Fork the intake, then await the drive. When the body returns, the forked intake is canceled, exactly like an optional member. The difference between the two versions is ownership, covered shortly.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Names</h2><ul>
      <li><span class="num">1</span><span>Write one with .named("...")</span></li>
      <li><span class="num">2</span><span>Or let the builder write one: .withAutomaticName()</span></li>
      <li><span class="num">3</span><span>The automatic name shows the structure in the log</span></li>
      <li><span class="num">4</span><span>For a list the drive team picks from, write a short name yourself</span></li>
    </ul></div>''',
        "speak": "Every command needs a name, and a group is no exception. Write one with named, or let the builder write one from its members with with automatic name. The automatic name is useful while you are building a routine, because it shows the structure in the log. For a routine the drive team picks from a list, write a short name yourself.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Automatic Names</div>
    <pre class="code"><code><span class="t">Command</span>.<span class="me">sequence</span>(a, b).<span class="me">withAutomaticName</span>();               <span class="c">// named: A -&gt; B</span>
<span class="t">Command</span>.<span class="me">parallel</span>(a, b).<span class="me">withAutomaticName</span>();               <span class="c">// named: (A &amp; B)</span>
<span class="t">Command</span>.<span class="me">race</span>(a, b).<span class="me">withAutomaticName</span>();                   <span class="c">// named: (A | B)</span>
<span class="t">Command</span>.<span class="me">parallel</span>(a).<span class="me">optional</span>(b, c).<span class="me">withAutomaticName</span>();   <span class="c">// named: [(A) * (B | C)]</span></code></pre>''',
        "speak": "A sequence is named with arrows, A arrow B. A parallel group joins members with an ampersand in parentheses. A race uses a vertical bar. And a deadline shows the required members first, then a star, then the optional ones in a bracket.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">withTimeout, Precisely</h2><ul>
      <li><span class="num">1</span><span>A race between your command and Command.waitFor(Seconds.of(2))</span></li>
      <li><span class="num">2</span><span>Named: Your Command [2.0 Second timeout]</span></li>
      <li><span class="num">3</span><span>When the timeout wins, your command is canceled, so its cleanup runs</span></li>
      <li><span class="num">4</span><span>The timed command itself finishes normally, not as a failure</span></li>
    </ul></div>''',
        "speak": "With timeout is a race between your command and Command dot wait for the time. When the timeout wins, your command is canceled, so its when canceled cleanup runs and a motor it started is stopped. But the timed command itself finishes normally, not as a failure. In a sequence, the next step runs right away, even though the step before never reached its goal.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Timeout Is a Decision</h2><ul>
      <li><span class="num">1</span><span>After a timeout, check whether the step succeeded</span></li>
      <li><span class="num">2</span><span>Lesson 37.3 shows how</span></li>
      <li><span class="num">3</span><span>until(condition) is a race against Command.waitUntil(condition)</span></li>
      <li><span class="num">4</span><span>On a group, until goes on the group builder before named</span></li>
    </ul></div>''',
        "speak": "That second point is why a timeout should be a decision, not a habit. After one, the code usually has to check whether it succeeded; Lesson 37.3 shows how. Until condition is a race against Command dot wait until, so the command is canceled when the condition becomes true. On a group, put it on the group's builder, and the finished group is wrapped in a race with a command named Until Condition.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Until on a Group</div>
    <pre class="code"><code><span class="t">Command</span> routine = <span class="t">Command</span>.<span class="me">sequence</span>(raise, score, lower)
    .<span class="me">until</span>(() -&gt; robotIsTipping())
    .<span class="me">named</span>(<span class="s">"Score Unless Tipping"</span>);</code></pre>''',
        "speak": "A sequence of raise, score and lower, ended early if the robot is tipping. If you ask for an automatic name here, the wrapper shows in it: raise arrow score arrow lower, bar, Until Condition.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Group Owns</h2><ul>
      <li><span class="num">1</span><span>A built-in group requires every mechanism that any member requires</span></li>
      <li><span class="num">2</span><span>...for as long as the group runs</span></li>
      <li><span class="num">3</span><span>Anything taking any one of them interrupts the WHOLE group</span></li>
      <li><span class="num">4</span><span>An unused mechanism is still held: its default command is blocked</span></li>
    </ul></div>''',
        "speak": "A built-in group requires every mechanism that any member requires, for as long as the group runs. Two things follow. First, anything that takes any of those mechanisms interrupts the whole sequence, even while it is still on an earlier step. Second, a mechanism the group is not using yet is still held, so its default command cannot run until the group is done.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Built-In Group vs Await Style</h2><ul>
      <li><span class="num">1</span><span>Built-in group holds a mechanism for the whole group; await style only during its step</span></li>
      <li><span class="num">2</span><span>Defaults: blocked on every member mechanism; run between steps</span></li>
      <li><span class="num">3</span><span>Interrupted by: any member mechanism; only the step now running</span></li>
      <li><span class="num">4</span><span>Built-in: short routines. Await style: long routines and important defaults</span></li>
    </ul></div>''',
        "speak": "Compare the two. A built-in group holds a mechanism for the whole group, and blocks its default command. The await style, inside no requirements, claims a mechanism only while its step runs, so default commands keep running in between, and only a command taking the mechanism of the current step can interrupt. Built-in groups suit short routines. The await style suits long routines and mechanisms with important defaults.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two More Rules</h2><ul>
      <li><span class="num">1</span><span>Parallel members cannot share a mechanism: IllegalArgumentException at named or withAutomaticName</span></li>
      <li><span class="num">2</span><span>The error appears at build time, not at a match</span></li>
      <li><span class="num">3</span><span>Steps of a sequence can share a mechanism</span></li>
      <li><span class="num">4</span><span>A group takes the highest priority among its members</span></li>
    </ul></div>''',
        "speak": "Two more rules. Members of one parallel group cannot share a mechanism. Building such a group throws an illegal argument exception when you call named, not at a match. Steps of a sequence can share a mechanism, because they never run at the same time. And a group's priority is the highest among its members, so one priority ten step makes the whole sequence priority ten for its whole life.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>A race when you meant a deadline</li>
      <li><span class="check">!</span>A command that never ends in a parallel group</li>
      <li><span class="check">!</span>Sharing a mechanism between parallel members</li>
      <li><span class="check">!</span>Reading a timeout as a failure</li>
      <li><span class="check">!</span>Forgetting a group holds all of its mechanisms</li>
      <li><span class="check">!</span>Mixing priorities inside a group by accident</li>
    </ul></div>''',
        "speak": "Six pitfalls. Using a race when you meant a deadline, so a short member ends everything. Putting a command that never ends in a parallel group. Sharing a mechanism between parallel members. Reading a timeout as a failure. Forgetting a group holds all its mechanisms. And mixing priorities by accident.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>A composition is defined by what ends it.</li>
      <li><span class="check">&#10003;</span>All parallel shapes are one group with required and optional members.</li>
      <li><span class="check">&#10003;</span>A group is a command that uses fork and await; children are canceled when the body returns.</li>
      <li><span class="check">&#10003;</span>withTimeout cancels your command but the timed command finishes normally; until races a condition.</li>
      <li><span class="check">&#10003;</span>A group requires every member mechanism, takes the highest priority, and is interrupted as a whole.</li>
      <li><span class="check">&#10003;</span>The await style claims each mechanism only while its step runs.</li>
    </ul></div>''',
        "speak": "To recap. Every composition is defined by what ends it. All parallel shapes are one group with required and optional members. A group is a command using fork and await. With timeout cancels your command, but the timed command finishes normally. A group requires every member's mechanisms, takes the highest priority, and is interrupted as a whole. And the await style claims each mechanism only while its step runs.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: A Timed Helper</div>
    <pre class="code"><code><span class="k">private</span> <span class="t">Command</span> timed(<span class="t">String</span> name, <span class="k">double</span> seconds)
{
    <span class="k">return</span> <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; {
        coroutine.<span class="me">wait</span>(<span class="t">Seconds</span>.<span class="me">of</span>(seconds));
        <span class="t">System</span>.out.<span class="me">println</span>(name + <span class="s">" ended at "</span> + <span class="t">Timer</span>.<span class="me">getTimestamp</span>());
    }).<span class="me">named</span>(name);
}</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. After adding four imports, add this helper method to Robot. It waits the given seconds, then prints when it ended.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: A Parallel Group</div>
    <pre class="code"><code><span class="t">Command</span> group = <span class="t">Command</span>.<span class="me">parallel</span>(timed(<span class="s">"A"</span>, <span class="n">1</span>), timed(<span class="s">"B"</span>, <span class="n">2</span>), timed(<span class="s">"C"</span>, <span class="n">3</span>)).<span class="me">withAutomaticName</span>();
<span class="t">System</span>.out.<span class="me">println</span>(group.<span class="me">name</span>());
<span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">schedule</span>(group);</code></pre>''',
        "speak": "Then put this in the Robot constructor. It builds a parallel group of A, B and C, prints its automatic name, and schedules it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Parallel: the name (A &amp; B &amp; C), three ended lines about one second apart</span></li>
      <li><span class="num">2</span><span>Race: (A | B | C), and only A ended</span></li>
      <li><span class="num">3</span><span>Deadline: [(B) * (A | C)], A then B, and no C</span></li>
      <li><span class="num">4</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Run it as a parallel group and you see the name, then three ended lines about a second apart. Change it to race: only A ends, because B and C were canceled. Make it a deadline with B required: A ends, then B a second later, and C never prints. Then undo your changes. Next up, lesson 37.3: building an autonomous routine.",
    },
]
