BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 38 &middot; Command Scheduler</div>
      <h1>Scheduler Gotchas</h1>
      <p class="scr-sub">Five behaviors that look like bugs the first time you meet them.</p>
    </div>''',
        "speak": "Lessons 38.1 to 38.3 explained how the scheduler works. This lesson is a field guide to the ways that knowledge fails in practice: five behaviors that each look like a bug the first time, with the symptom, the cause, and the fix. Lesson 37.4 shows how to watch the scheduler's events while you debug.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Gotcha 1: the same instance does not restart</span></li>
      <li><span class="num">2</span><span>Gotcha 2: triggers are cached for the loop</span></li>
      <li><span class="num">3</span><span>Gotcha 3: a disabled robot refuses most mechanisms</span></li>
      <li><span class="num">4</span><span>Gotcha 4: calling schedule every loop</span></li>
      <li><span class="num">5</span><span>Gotcha 5: two schedulers, and nothing runs</span></li>
      <li><span class="num">6</span><span>A symptom guide</span></li>
    </ul></div>''',
        "speak": "Here's the plan. Five gotchas. The same command instance does not restart. Triggers are cached for the whole loop. A disabled robot refuses most mechanisms. Calling schedule every loop. And two schedulers, where nothing runs. Then a symptom guide to check in order.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Gotcha 1: The Same Instance</div>
    <pre class="code"><code><span class="t">Command</span> spin = shooter.<span class="me">spinCommand</span>();   <span class="c">// parks until canceled</span>

first.<span class="me">onTrue</span>(spin);</code></pre>''',
        "speak": "A command object is one scheduled job. Here a long-running command is built once and bound to a button. Pressing the button a second time while spin is running changes nothing, and that is correct, not a bug. The scheduler does not rewind it, start it over, or make a copy.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Same Instance: Two Rules</h2><ul>
      <li><span class="num">1</span><span>Scheduled or running: scheduling it again is ignored (AlreadyRunning)</span></li>
      <li><span class="num">2</span><span>Finished or canceled: it can be scheduled again, from the top</span></li>
      <li><span class="num">3</span><span>Fresh start: cancel and schedule again, or ask the factory for a new instance</span></li>
      <li><span class="num">4</span><span>Held button restart: retryWhileTrue, Lesson 25.6</span></li>
    </ul></div>''',
        "speak": "Two rules explain everything. While an instance is scheduled or running, scheduling it again is ignored. After it has finished or been canceled, it can be scheduled again, and starts from the top. To get a fresh start, cancel and schedule again, or ask the factory method for a new instance each time. If you want a restart while the button is held, the trigger has retry while true, from lesson 25.6.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Gotcha 2: A Cached Trigger</div>
    <pre class="code"><code><span class="t">Trigger</span> atSetpoint = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; <span class="t">Math</span>.<span class="me">abs</span>(getPosition() - setpoint) &lt;= <span class="n">0.01</span>);

<span class="k">public</span> <span class="t">Command</span> moveTo(<span class="k">double</span> target)
{
    <span class="k">return</span> run(coroutine -&gt; {
        setpoint = target;
        coroutine.<span class="me">waitUntil</span>(atSetpoint);   <span class="c">// may return at once!</span>
    }).<span class="me">named</span>(<span class="s">"Move To Setpoint"</span>);
}</code></pre>''',
        "speak": "The scheduler reads each trigger once per loop and keeps that answer until the next loop. Here the command changes the setpoint, then waits until the at setpoint trigger. If the mechanism was already at the old setpoint, the saved answer is true, so wait until sees it before the trigger is polled again, and the command ends instantly without moving.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Fix: A Plain Supplier</div>
    <pre class="code"><code>coroutine.<span class="me">waitUntil</span>(() -&gt; <span class="t">Math</span>.<span class="me">abs</span>(getPosition() - setpoint) &lt;= <span class="n">0.01</span>);</code></pre>''',
        "speak": "The fix is to wait on a plain boolean supplier that is evaluated right now, or on a trigger that reads a real sensor instead of a variable your own command just changed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Gotcha 3: A Disabled Robot (Alpha 8)</h2><ul>
      <li><span class="num">1</span><span>Mechanism has controllableDuringDisabled, false by default</span></li>
      <li><span class="num">2</span><span>Scheduling a command that requires one is refused</span></li>
      <li><span class="num">3</span><span>A running command that requires one is canceled at disable</span></li>
      <li><span class="num">4</span><span>Its default command is not queued</span></li>
      <li><span class="num">5</span><span>Safety: a stray command cannot spin a motor in the pit</span></li>
    </ul></div>''',
        "speak": "From alpha eight, the scheduler will not let a mechanism move while the robot is disabled, unless the mechanism says it may. The method controllable during disabled returns false by default. While disabled, scheduling a command that requires such a mechanism is refused. A running one is canceled when the robot becomes disabled. And its default command is not queued. It is a safety feature: a stray command cannot spin a motor in the pit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Confusing Symptom</h2><ul>
      <li><span class="num">1</span><span>A command bound in an opmode constructor never starts</span></li>
      <li><span class="num">2</span><span>The constructor runs while the robot is still disabled</span></li>
      <li><span class="num">3</span><span>Schedule from start, or from a trigger on the enabled mode</span></li>
      <li><span class="num">4</span><span>In alpha 7, commands could run while disabled</span></li>
    </ul></div>''',
        "speak": "It also explains a confusing symptom: a command bound in an opmode's constructor, which runs while the robot is still disabled, never starts. Schedule it from start, or from a trigger on the enabled mode, as in lesson 38.3. In alpha seven, commands could run while disabled.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Opting In: Harmless Mechanisms</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">StatusLeds</span> <span class="k">implements</span> <span class="t">Mechanism</span>
{
    <span class="t">@Override</span>
    <span class="k">public</span> <span class="k">boolean</span> controllableDuringDisabled()
    {
        <span class="k">return</span> <span class="k">true</span>; <span class="c">// LEDs may show the robot's state even while disabled</span>
    }
}</code></pre>''',
        "speak": "A mechanism that is harmless while disabled, such as an L E D strip, opts in by overriding controllable during disabled to return true. Teams that took the safe default should not override this method for anything with a motor.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Gotcha 4: Schedule Every Loop</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">void</span> teleopPeriodic()
{
    <span class="k">if</span> (driver.<span class="me">faceDown</span>().<span class="me">getAsBoolean</span>())
    {
        <span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">schedule</span>(shooter.<span class="me">shootOnceCommand</span>());
    }
}</code></pre>''',
        "speak": "Scheduler schedule queues a command now. It is not a binding. Put it in code that runs every loop, and it is called every loop. A one-shot command finishes in the same loop it starts, so it is not already running next loop, and is scheduled again: the shot fires fifty times a second while the button is held.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Fix: Bind Once</h2><ul>
      <li><span class="num">1</span><span>schedule is a one-time request, not a binding</span></li>
      <li><span class="num">2</span><span>Bind it once with onTrue, Lesson 25.6</span></li>
      <li><span class="num">3</span><span>Let the trigger edge detection fire it one time</span></li>
    </ul></div>''',
        "speak": "The fix is the one the whole chapter points to: bind it once with on true, and let the trigger's edge detection fire it one time.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Gotcha 5: Two Schedulers</h2><ul>
      <li><span class="num">1</span><span>Mechanisms and triggers register with the default scheduler</span></li>
      <li><span class="num">2</span><span>A test may create an independent scheduler</span></li>
      <li><span class="num">3</span><span>Running only that one: default commands and triggers never run</span></li>
      <li><span class="num">4</span><span>The test looks as if the mechanism is dead</span></li>
    </ul></div>''',
        "speak": "Mechanisms and triggers register with the default scheduler unless you say otherwise. In a unit test you may create a separate, independent scheduler so tests do not disturb each other. But if you run that scheduler, the default commands and triggers registered with the default one never run, and the test looks as if the mechanism is dead.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Telling a Mechanism Its Scheduler</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Intake</span> <span class="k">implements</span> <span class="t">Mechanism</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">Scheduler</span> scheduler;

    <span class="k">public</span> <span class="t">Intake</span>(<span class="t">Scheduler</span> scheduler)
    {
        <span class="k">this</span>.scheduler = scheduler;
    }

    <span class="t">@Override</span>
    <span class="k">public</span> <span class="t">Scheduler</span> getRegisteredScheduler()
    {
        <span class="k">return</span> scheduler;
    }
}</code></pre>''',
        "speak": "The mechanism has to be told which scheduler it belongs to, by overriding get registered scheduler.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Telling a Trigger Its Scheduler</div>
    <pre class="code"><code><span class="t">Scheduler</span> testScheduler = <span class="t">Scheduler</span>.<span class="me">createIndependentScheduler</span>();
<span class="t">Intake</span> intake = <span class="k">new</span> <span class="t">Intake</span>(testScheduler);
<span class="t">Trigger</span> pieceLoaded = <span class="k">new</span> <span class="t">Trigger</span>(testScheduler, () -&gt; sensorValue);</code></pre>''',
        "speak": "In the test, create the independent scheduler, give it to the intake, and pass it to the trigger as an argument. In the robot program itself, always use the default scheduler: one scheduler, one run call.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Symptom Guide</h2><ul>
      <li><span class="num">1</span><span>Button does nothing: refused, or disabled</span></li>
      <li><span class="num">2</span><span>Starts once, never again: same instance still running</span></li>
      <li><span class="num">3</span><span>Binding works, then stops: its command or opmode ended</span></li>
      <li><span class="num">4</span><span>Wait until at target ends at once: cached trigger</span></li>
      <li><span class="num">5</span><span>One-shot fires over and over: schedule in a loop</span></li>
      <li><span class="num">6</span><span>In a test nothing runs: different schedulers</span></li>
    </ul></div>''',
        "speak": "A symptom guide. A button does nothing: look for a refused command, a lower priority or a disabled robot. It starts once and never again: the same instance is still running. A binding works and then stops: its command or opmode ended. A wait until target command ends at once: a cached trigger. A one-shot fires over and over: schedule inside a loop. In a test nothing runs: different schedulers.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Reusing one long-running command and expecting a restart</span></li>
      <li><span class="num">2</span><span>Waiting on a trigger that reads state your command just changed</span></li>
      <li><span class="num">3</span><span>Scheduling from a constructor while disabled</span></li>
      <li><span class="num">4</span><span>Overriding controllableDuringDisabled to silence a refusal</span></li>
      <li><span class="num">5</span><span>schedule in periodic code instead of binding</span></li>
      <li><span class="num">6</span><span>Mixing schedulers in tests</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Do not expect a running command object to restart on each press. Do not wait on a trigger that reads state your own command just changed. Do not schedule from a constructor while disabled. Do not override controllable during disabled to make a refusal go away: it is a safety rule. Do not call schedule from periodic code. And do not mix schedulers in tests.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>An instance already scheduled or running is ignored; a factory gives a fresh one</span></li>
      <li><span class="num">2</span><span>Triggers are read once per loop: use a plain supplier</span></li>
      <li><span class="num">3</span><span>Alpha 8: not controllable during disabled means refused, canceled, no default</span></li>
      <li><span class="num">4</span><span>schedule is a request, not a binding</span></li>
      <li><span class="num">5</span><span>Mechanisms and triggers belong to one scheduler</span></li>
      <li><span class="num">6</span><span>Debug order: refused, disabled, binding scope, same instance, cached trigger</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Scheduling an instance already running has no effect, and a factory method gives a fresh one. Triggers are cached per loop. From alpha eight, commands for mechanisms that are not controllable during disabled are refused, canceled, and get no default. Schedule is a request, not a binding. Mechanisms and triggers belong to one scheduler. And when something does not run, check in order: refused, disabled, binding scope, same instance, cached trigger.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Spin Command</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Command</span> spinCommand()
{
    <span class="k">return</span> run(coroutine -&gt; {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"spin start"</span>);
        coroutine.<span class="me">park</span>();
    }).<span class="me">whenCanceled</span>(() -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"spin canceled"</span>)).<span class="me">named</span>(<span class="s">"Spin"</span>);
}</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. Add this command to a mechanism. It prints spin start, parks, and prints spin canceled if canceled.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Bind It</div>
    <pre class="code"><code><span class="t">Command</span> spin = shooter.<span class="me">spinCommand</span>();
first.<span class="me">onTrue</span>(spin);
second.<span class="me">onTrue</span>(<span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; <span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">cancel</span>(spin)).<span class="me">named</span>(<span class="s">"Cancel Spin"</span>));</code></pre>''',
        "speak": "Build it once in the Robot file. The first button schedules it. The second button cancels that same instance.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Press first: spin start. Press first again: nothing, same instance</span></li>
      <li><span class="num">2</span><span>Press second: spin canceled. Press first: spin start again</span></li>
      <li><span class="num">3</span><span>Alpha 8 only: set the robot to Disabled and press first: nothing prints</span></li>
      <li><span class="num">4</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Press first, and spin start prints. Press it again, and nothing prints, because the same instance is still running. Press second, and spin canceled prints; press first again, and spin start prints, because a canceled instance can be scheduled again. On alpha eight or newer, disable the robot and press first: nothing prints, because the command is refused. Then undo your changes. That is chapter thirty-eight. Next up, chapter thirty-nine: triggers.",
    },
]
