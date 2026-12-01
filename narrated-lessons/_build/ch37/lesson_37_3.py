BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 37 &middot; WPILib Commands</div>
      <h1>Building an Autonomous Routine</h1>
      <p class="scr-sub">A routine is small commands, joined.</p>
    </div>''',
        "speak": "An autonomous routine is the best test of everything in this chapter. It runs for a short, fixed time with nobody on a joystick, it touches several mechanisms, and it must cope with a jammed wrist or a sensor that never fires. The good news: a routine is not one big piece of code. It is small commands, joined by the compositions from Lesson 37.2.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>From sentences to commands</span></li>
      <li><span class="num">2</span><span>Putting it together</span></li>
      <li><span class="num">3</span><span>Every wait needs a timeout, every timeout a decision</span></li>
      <li><span class="num">4</span><span>Leaving everything safe</span></li>
      <li><span class="num">5</span><span>Budgeting the time</span></li>
      <li><span class="num">6</span><span>Reusing pieces across autos</span></li>
    </ul></div>''',
        "speak": "Here's the plan. Turning plain sentences into small commands. Joining them into one routine. Why every wait needs a timeout and every timeout needs a decision. Leaving the robot safe however the routine ends. Budgeting the time. And reusing pieces across several autos.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Grab And Go: The Sentences</h2><ul>
      <li><span class="num">1</span><span>1. Deploy the wrist; if not on the floor within 1 second, pull it back and stop</span></li>
      <li><span class="num">2</span><span>2. Drive forward 2 seconds while the rollers run; stop the rollers early if a piece gets in</span></li>
      <li><span class="num">3</span><span>3. Retract the wrist</span></li>
      <li><span class="num">4</span><span>4. Drive backward 2 seconds</span></li>
    </ul></div>''',
        "speak": "Start with plain sentences, before any code. The routine is called Grab And Go. One: deploy the intake wrist, and if it does not reach the floor within one second, give up, pull it back and stop. Two: drive forward for two seconds while the rollers run, stopping the rollers early if a game piece gets in. Three: retract the wrist. Four: drive backward for two seconds.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Does It Do, What Ends It?</h2><ul>
      <li><span class="num">1</span><span>Deploy the wrist: wrist.deployCommand(), ends when the wrist sensor says down</span></li>
      <li><span class="num">2</span><span>Run the rollers: rollers.runCommand(), never ends (it parks)</span></li>
      <li><span class="num">3</span><span>Drive for 2 seconds: drive.driveForCommand(0.4, Seconds.of(2))</span></li>
      <li><span class="num">4</span><span>Retract the wrist: wrist.retractCommand(), ends after half a second</span></li>
    </ul></div>''',
        "speak": "Read each sentence and ask what it does and what ends it. Deploy the wrist ends when the wrist sensor says down. The rollers never end, because they park, so something else must end them. The drive ends after two seconds. Retracting the wrist ends after half a second. The rule: every command ends on a sensor or a time, never on the hope that the hardware is done.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Routine, Part One</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">final</span> <span class="k">class</span> <span class="t">Autos</span>
{
    <span class="k">public</span> <span class="k">static</span> <span class="t">Command</span> grabAndGo(<span class="t">Drive</span> drive, <span class="t">Wrist</span> wrist, <span class="t">Rollers</span> rollers)
    {
        <span class="c">// Step 2 is a deadline: the drive decides when it ends, the rollers are optional</span>
        <span class="t">Command</span> driveAndIntake = <span class="t">Command</span>.<span class="me">parallel</span>(drive.<span class="me">driveForCommand</span>(<span class="n">0.4</span>, <span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">2</span>)))
            .<span class="me">optional</span>(rollers.<span class="me">runCommand</span>().<span class="me">until</span>(rollers::hasPiece).<span class="me">named</span>(<span class="s">"Intake Until Piece"</span>))
            .<span class="me">named</span>(<span class="s">"Drive And Intake"</span>);</code></pre>''',
        "speak": "The routine lives in a static factory, as Lesson 25.7 recommended for commands that use several mechanisms. Step two is a small deadline built just above the body. The drive decides when it ends, and the rollers, running until the piece sensor says they have one, are optional.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Routine, Part Two</div>
    <pre class="code"><code>        <span class="k">return</span> <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; {
            <span class="c">// 1. Deploy the wrist, but give up after 1 second</span>
            coroutine.<span class="me">await</span>(wrist.<span class="me">deployCommand</span>().<span class="me">withTimeout</span>(<span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">1</span>)));
            <span class="k">if</span> (!wrist.<span class="me">isDown</span>())
            {
                coroutine.<span class="me">await</span>(wrist.<span class="me">retractCommand</span>());
                <span class="k">return</span>;
            }

            <span class="c">// 2. Drive forward while the rollers run (they stop early with a piece)</span>
            coroutine.<span class="me">await</span>(driveAndIntake);

            <span class="c">// 3. Retract the wrist, then drive back</span>
            coroutine.<span class="me">await</span>(wrist.<span class="me">retractCommand</span>());
            coroutine.<span class="me">await</span>(drive.<span class="me">driveForCommand</span>(-<span class="n">0.4</span>, <span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">2</span>)));
        }).<span class="me">named</span>(<span class="s">"Grab And Go"</span>);
    }
}</code></pre>''',
        "speak": "The body is a no requirements command that awaits each step in order, so each mechanism is claimed only while its step runs. Deploy the wrist with a one second timeout. If the wrist is not down, retract and return, which ends the whole routine. Otherwise await the drive and intake, retract, and drive back.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading It Top to Bottom</h2><ul>
      <li><span class="num">1</span><span>Each await is one step</span></li>
      <li><span class="num">2</span><span>return ends the whole routine</span></li>
      <li><span class="num">3</span><span>The deadline is a small named composition above the body</span></li>
      <li><span class="num">4</span><span>rollers.runCommand().until(rollers::hasPiece) is the race from Lesson 37.2</span></li>
    </ul></div>''',
        "speak": "Read it like the sentences. Each await is one step. Return ends the whole routine. The step that needs a deadline is a small named composition built just above the body. And rollers dot run command dot until has piece is the race from Lesson 37.2: the rollers run until the condition is true, and then they are canceled.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Timeout Needs a Decision</h2><ul>
      <li><span class="num">1</span><span>Without the 1-second timeout, a jammed wrist holds the routine forever</span></li>
      <li><span class="num">2</span><span>With only the timeout, the sequence carries on as if nothing happened</span></li>
      <li><span class="num">3</span><span>So the routine checks wrist.isDown() and acts on the answer</span></li>
    </ul></div>''',
        "speak": "Step one protects the match. Without the one second timeout, a jammed wrist would hold the routine forever, and the robot would sit still for the whole autonomous period. With the timeout alone, the sequence would carry on as if nothing happened. So after the timeout the routine checks, with wrist dot is down, whether the wrist really got down, and acts on the answer.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Waiting With a Timeout and a Result</div>
    <pre class="code"><code><span class="t">Coroutine</span>.<span class="t">WaitResult</span> result = coroutine.<span class="me">waitUntil</span>(wrist::isDown, <span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">1</span>));
<span class="k">if</span> (result.<span class="me">timedOut</span>())
{
    coroutine.<span class="me">await</span>(wrist.<span class="me">retractCommand</span>());
    <span class="k">return</span>;
}</code></pre>''',
        "speak": "There is a second way to write the same wait. Coroutine dot wait until, with a condition and a timeout, waits for at most that long and returns a result. If the result says timed out, retract the wrist and return. Coroutine lives in org dot W P I lib dot command three.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Which Timeout to Use</h2><ul>
      <li><span class="num">1</span><span>waitUntil with a timeout: waiting on a condition</span></li>
      <li><span class="num">2</span><span>withTimeout: bounding a whole command</span></li>
      <li><span class="num">3</span><span>Either way, a timeout leaves a question the routine must answer on purpose</span></li>
    </ul></div>''',
        "speak": "Use wait until with a timeout when you are waiting on a condition, and with timeout when you are bounding a whole command. Either way, a timeout leaves you with a question, and the routine has to answer it on purpose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Four Decisions</h2><ul>
      <li><span class="num">1</span><span>Skip the dependent steps: no shot if the flywheel never reached speed</span></li>
      <li><span class="num">2</span><span>Abort and make safe: wrist not down, retract and stop</span></li>
      <li><span class="num">3</span><span>Carry on anyway: still drive out of the starting zone</span></li>
      <li><span class="num">4</span><span>Report it: raise an alert for the pit crew (Chapter 40)</span></li>
    </ul></div>''',
        "speak": "There are four usual answers. Skip the dependent steps, like no shot if the flywheel never reached speed. Abort and make safe, like the wrist that is not down. Carry on anyway, when later steps are harmless without this one. And report it, which is worth doing in addition to one of the others. A timeout that is ignored is the most dangerous choice, because it looks like safety while it does nothing.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Leave Everything Safe</h2><ul>
      <li><span class="num">1</span><span>A routine ends by finishing, giving up with return, or being canceled when autonomous ends</span></li>
      <li><span class="num">2</span><span>A canceled command stops where it last yielded: later code never runs</span></li>
      <li><span class="num">3</span><span>Every motor command stops the motor in whenCanceled or whenExited</span></li>
      <li><span class="num">4</span><span>Anything forked is a child, so it is canceled when the routine ends</span></li>
    </ul></div>''',
        "speak": "A routine ends one of three ways: it finishes, a step gives up with return, or the scheduler cancels it when autonomous ends. Only the first two let your code run to the end. A canceled command stops where it last yielded. So every command that starts a motor stops it in its cleanup, when canceled or when exited. And anything you fork is a child, so it is canceled when the routine ends. You do not need to track it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Budget the Time</h2><ul>
      <li><span class="num">1</span><span>Wrist timeout 1.0 s + forward 2.0 s + retract 0.5 s + back 2.0 s</span></li>
      <li><span class="num">2</span><span>Worst case: 5.5 seconds</span></li>
      <li><span class="num">3</span><span>Check this year's game manual for the autonomous length</span></li>
      <li><span class="num">4</span><span>A generous timeout steals time from the steps after it</span></li>
    </ul></div>''',
        "speak": "Add up the worst case of every step. Grab And Go has a one second wrist timeout, two seconds forward, half a second to retract, and two seconds back. That is five point five seconds. The autonomous period is short, so a routine whose worst case does not fit will be cut off in the middle of a step. The budget also shows which timeout to shrink first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reusing Pieces Across Autos</h2><ul>
      <li><span class="num">1</span><span>Most teams need several autos: one per starting position, or a simple one</span></li>
      <li><span class="num">2</span><span>Keep routines as static methods in Autos that call each other</span></li>
      <li><span class="num">3</span><span>Each autonomous opmode chooses one routine and schedules it in start()</span></li>
      <li><span class="num">4</span><span>A fix to wrist.deployCommand() reaches every routine</span></li>
    </ul></div>''',
        "speak": "Most teams need several autonomous routines, one for each starting position, or a simple one when a partner needs the space. Keep them as static methods in Autos, and let them call each other. Each autonomous opmode chooses one routine in its constructor and schedules it in start. The pieces are shared, so a fix to deploy command reaches every routine at once.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Grab And Score</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">static</span> <span class="t">Command</span> grabAndScore(<span class="t">Drive</span> drive, <span class="t">Wrist</span> wrist, <span class="t">Rollers</span> rollers, <span class="t">Shooter</span> shooter)
{
    <span class="k">return</span> <span class="t">Command</span>.<span class="me">sequence</span>(
        grabAndGo(drive, wrist, rollers),
        shooter.<span class="me">shootCommand</span>()
    ).<span class="me">named</span>(<span class="s">"Grab And Score"</span>);
}</code></pre>''',
        "speak": "Here a second routine reuses the first. Grab And Score is a sequence of Grab And Go followed by the shooter's shoot command.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Test in Small Steps</h2><ul>
      <li><span class="num">1</span><span>First run each small command alone, in simulation or on blocks, disabled</span></li>
      <li><span class="num">2</span><span>Then run the routine with a sensor you can fake</span></li>
      <li><span class="num">3</span><span>Test the timeout path as well as the happy path</span></li>
      <li><span class="num">4</span><span>A routine only tested when everything worked has not been tested</span></li>
    </ul></div>''',
        "speak": "Build and test in small steps. First run each small command alone, in simulation or on blocks with the robot disabled. Then run the routine with a sensor you can fake, so you see the timeout path as well as the happy path. A routine that was only tested when everything worked has not been tested.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>A timeout with no decision</li>
      <li><span class="check">!</span>A wait with no timeout</li>
      <li><span class="check">!</span>Ending a step on the hope that hardware is done</li>
      <li><span class="check">!</span>A motor with no cleanup</li>
      <li><span class="check">!</span>Never adding up the worst case</li>
      <li><span class="check">!</span>One giant command</li>
      <li><span class="check">!</span>Testing only the path where everything works</li>
    </ul></div>''',
        "speak": "Seven pitfalls. A timeout with no decision. A wait with no timeout. Ending a step on the hope the hardware is done. A motor with no cleanup. Never adding up the worst case. One giant command that cannot be tested in pieces. And testing only the path where everything works.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Each sentence becomes a small command on one mechanism that ends on a sensor or a time.</li>
      <li><span class="check">&#10003;</span>A noRequirements body that awaits steps in order reads like the sentences.</li>
      <li><span class="check">&#10003;</span>Every sensor wait needs a timeout and every timeout needs a decision: skip, abort safely, carry on, or report.</li>
      <li><span class="check">&#10003;</span>Cleanup belongs in whenCanceled or whenExited.</li>
      <li><span class="check">&#10003;</span>Add up the worst-case time of every step.</li>
      <li><span class="check">&#10003;</span>Keep routines as static factories built from shared pieces, and test each timeout path.</li>
    </ul></div>''',
        "speak": "To recap. Each sentence becomes a small command that ends on a sensor or a time. A no requirements body that awaits steps in order reads like the sentences. Every sensor wait needs a timeout, and every timeout needs a decision: skip, abort safely, carry on, or report. Cleanup belongs in when canceled or when exited. Add up the worst case. And test every timeout path.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: A Practice Auto</div>
    <pre class="code"><code><span class="k">private</span> <span class="t">Command</span> practiceAuto()
{
    <span class="k">return</span> <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; {
        <span class="k">double</span> start = <span class="t">Timer</span>.<span class="me">getTimestamp</span>();
        <span class="t">Coroutine</span>.<span class="t">WaitResult</span> result =
            coroutine.<span class="me">waitUntil</span>(() -&gt; <span class="t">Timer</span>.<span class="me">getTimestamp</span>() - start &gt;= <span class="n">3.0</span>, <span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">2</span>));
        <span class="k">if</span> (result.<span class="me">timedOut</span>())
        {
            <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"timed out, giving up at "</span> + <span class="t">Timer</span>.<span class="me">getTimestamp</span>());
            <span class="k">return</span>;
        }
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"condition met at "</span> + <span class="t">Timer</span>.<span class="me">getTimestamp</span>());
    }).<span class="me">named</span>(<span class="s">"Practice Auto"</span>);
}</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. After adding five imports, add this method to Robot. The condition needs three seconds but the timeout is only two. Schedule it at the end of the constructor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run it: after about 2 seconds, timed out, giving up</span></li>
      <li><span class="num">2</span><span>Change 3.0 to 1.0: after about 1 second, condition met</span></li>
      <li><span class="num">3</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Run it, and after about two seconds you see timed out, giving up. Change three point zero to one point zero and run again: after about one second you see condition met instead. Then undo your changes. Next up, lesson 37.4: command telemetry and troubleshooting.",
    },
]
