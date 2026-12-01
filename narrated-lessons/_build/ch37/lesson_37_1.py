BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 37 &middot; WPILib Commands</div>
      <h1>Creating Commands</h1>
      <p class="scr-sub">Three ways to build one, and how to keep hardware safe.</p>
    </div>''',
        "speak": "Lesson 25.2 showed how a command body reads, and 25.7 listed three places a command can live. This lesson goes deeper on the part you will do most in a build season: creating commands well. Which of the three ways to pick, how to keep a mechanism safe, how parameters and lambdas work, and when to write a class.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Three ways, and which to pick</span></li>
      <li><span class="num">2</span><span>Keep the hardware private, expose commands</span></li>
      <li><span class="num">3</span><span>Commands with parameters</span></li>
      <li><span class="num">4</span><span>Lambdas in command builders</span></li>
      <li><span class="num">5</span><span>One-shot commands, and why they are risky</span></li>
      <li><span class="num">6</span><span>Implementing Command yourself</span></li>
    </ul></div>''',
        "speak": "Here's the plan. Picking between the three ways. Keeping hardware private and exposing only commands. Giving a command parameters. What the lambdas inside a builder really do. Why a command that never yields is dangerous near hardware. And writing a command as a class of your own.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Three Ways</h2><ul>
      <li><span class="num">1</span><span>A factory method on a mechanism: the default choice, one mechanism</span></li>
      <li><span class="num">2</span><span>A static factory on Command: coordinates other commands, or touches only software</span></li>
      <li><span class="num">3</span><span>A class that implements Command: unusually complex logic</span></li>
    </ul></div>''',
        "speak": "Way one is a factory method on a mechanism, such as elevator dot run. That is the default, for a command that controls one mechanism. Way two is a static factory on Command, like no requirements or sequence, for coordinating other commands or touching only software. Way three is a class that implements Command. W P I lib calls it the easiest approach to get subtly wrong.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Keep the Hardware Private</h2><ul>
      <li><span class="num">1</span><span>The class implements Mechanism</span></li>
      <li><span class="num">2</span><span>Hardware fields are private</span></li>
      <li><span class="num">3</span><span>Methods that drive the hardware are private too</span></li>
      <li><span class="num">4</span><span>Everything else is a public method that returns a Command</span></li>
    </ul></div>''',
        "speak": "The scheduler can only protect hardware that is controlled through commands. If any class can set a motor directly, that call skips the requirement system, and two pieces of code can fight over one motor. So every mechanism follows one shape. It implements Mechanism. Its hardware and the methods that drive it are private. And everything the rest of the robot may do is a public method that returns a Command.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">An Elevator Mechanism</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Elevator</span> <span class="k">implements</span> <span class="t">Mechanism</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">DriveMotor</span> motor = <span class="k">new</span> <span class="t">DriveMotor</span>(<span class="n">2</span>);
    <span class="k">private</span> <span class="k">final</span> <span class="t">DigitalInput</span> topLimit = <span class="k">new</span> <span class="t">DigitalInput</span>(<span class="n">0</span>);

    <span class="c">// Reading a sensor is safe, so a Trigger can be public</span>
    <span class="k">public</span> <span class="k">final</span> <span class="t">Trigger</span> atTop = <span class="k">new</span> <span class="t">Trigger</span>(topLimit::get);

    <span class="k">public</span> <span class="t">Elevator</span>()
    {
        setDefaultCommand(stopCommand());
    }

    <span class="c">// Touches the hardware, so it is private</span>
    <span class="k">private</span> <span class="k">void</span> setThrottle(<span class="k">double</span> throttle)
    {
        motor.<span class="me">setThrottle</span>(throttle);
    }</code></pre>''',
        "speak": "Here is an elevator. The motor and limit switch are private, and set throttle is private. The at top trigger is public, because reading a sensor cannot make anything move. The constructor sets a default command, the stop command, which runs repeatedly at the lowest priority.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">An Elevator Mechanism, Continued</div>
    <pre class="code"><code>    <span class="k">public</span> <span class="t">Command</span> stopCommand()
    {
        <span class="k">return</span> runRepeatedly(() -&gt; setThrottle(<span class="n">0.0</span>))
            .<span class="me">withPriority</span>(<span class="t">Command</span>.LOWEST_PRIORITY)
            .<span class="me">named</span>(<span class="s">"Stop Elevator"</span>);
    }

    <span class="k">public</span> <span class="t">Command</span> raiseCommand()
    {
        <span class="k">return</span> run(coroutine -&gt; {
            setThrottle(<span class="n">0.5</span>);
            coroutine.<span class="me">waitUntil</span>(atTop);
            setThrottle(<span class="n">0.0</span>);
        }).<span class="me">whenExited</span>(() -&gt; setThrottle(<span class="n">0.0</span>)).<span class="me">named</span>(<span class="s">"Raise Elevator"</span>);
    }
}</code></pre>''',
        "speak": "The raise command runs a body. It sets the throttle, waits until the elevator is at top, then stops it. The when exited cleanup also stops the motor if the command is canceled early. Drive Motor is the course's invented motor from Chapter 4, and a Trigger works anywhere a boolean supplier does.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading Is Safe, Changing Is Not</h2><ul>
      <li><span class="num">1</span><span>A public sensor or Trigger cannot move anything</span></li>
      <li><span class="num">2</span><span>Every hardware-changing action goes through a command</span></li>
      <li><span class="num">3</span><span>A public motor field would let any class drive it</span></li>
      <li><span class="num">4</span><span>The scheduler would never know</span></li>
    </ul></div>''',
        "speak": "Reading is not the problem. A public sensor accessor or Trigger cannot make the elevator do anything, and other code often needs it. Changing hardware is the problem. If the motor were public, robot dot elevator dot motor dot set throttle would work from any class at any time, and the scheduler would never know. So every action that changes hardware goes through a command.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Commands With Parameters</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Command</span> driveForCommand(<span class="k">double</span> throttle, <span class="t">Time</span> duration)
{
    <span class="k">return</span> run(coroutine -&gt; {
        setThrottle(throttle);
        coroutine.<span class="me">wait</span>(duration);
    }).<span class="me">whenExited</span>(() -&gt; setThrottle(<span class="n">0.0</span>))
      .<span class="me">named</span>(<span class="s">"Drive "</span> + throttle + <span class="s">" for "</span> + duration.<span class="me">in</span>(<span class="t">Seconds</span>) + <span class="s">" s"</span>);
}</code></pre>''',
        "speak": "A factory method can take parameters, and the lambda inside can use them. This one drives at a throttle for a duration, then stops the motor when it exits. Notice the name is built from the parameters, so a log line reads Drive zero point five for two point zero s.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Habits for Parameters</h2><ul>
      <li><span class="num">1</span><span>Put the parameters in the name, so the log shows which call made it</span></li>
      <li><span class="num">2</span><span>Every call builds a new command object</span></li>
      <li><span class="num">3</span><span>A running command object cannot be started a second time</span></li>
      <li><span class="num">4</span><span>Two independent runs at once: call the factory twice</span></li>
    </ul></div>''',
        "speak": "Two habits are worth copying. First, put the parameters in the name; Lesson 37.4 shows the log that uses it. Second, every call builds a new command. A finished command object can be scheduled again, so a binding may reuse one, but a command that is still running cannot be started a second time. If you need two independent runs at once, call the factory twice.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Kinds of Lambda</h2><ul>
      <li><span class="num">1</span><span>Consumer of Coroutine: coroutine -&gt; { ... } is the body: run, noRequirements, executing</span></li>
      <li><span class="num">2</span><span>Runnable: () -&gt; { ... } for runRepeatedly, whenCanceled, whenExited</span></li>
      <li><span class="num">3</span><span>BooleanSupplier: () -&gt; expression for until, waitUntil, new Trigger</span></li>
    </ul></div>''',
        "speak": "Lesson 19.1 introduced lambdas. Command builders use three kinds. A consumer of Coroutine is the body, used by run, no requirements and executing. A Runnable, with empty parentheses, is used by run repeatedly, when canceled and when exited. And a boolean supplier, a condition, is used by until, wait until and new Trigger. Each builder method expects one specific kind.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Building Does Not Run</div>
    <pre class="code"><code><span class="t">Command</span> hello = <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; {
    <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"hello"</span>);
}).<span class="me">named</span>(<span class="s">"Hello"</span>);
<span class="c">// Nothing has printed yet. The body runs on the first scheduler loop after hello is scheduled.</span></code></pre>''',
        "speak": "The most important fact about these lambdas: building a command does not run its body. The builder only stores the lambda. This code prints nothing when the command is built. The body runs on the first scheduler loop after the command is scheduled.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Rules From Java</h2><ul>
      <li><span class="num">1</span><span>Unused coroutine: name the parameter _ (Java 22 and newer)</span></li>
      <li><span class="num">2</span><span>Example: Command.noRequirements(_ -&gt; gyro.reset()).named("Reset Gyro")</span></li>
      <li><span class="num">3</span><span>A lambda can read a local only if it is effectively final</span></li>
      <li><span class="num">4</span><span>Changing state belongs in a field, or a local declared inside the body</span></li>
    </ul></div>''',
        "speak": "Two more rules come from Java itself. If the body does not use the coroutine, name the parameter with a single underscore. That tells readers and the compiler it is deliberately unused. And a lambda can read a local variable only if it is effectively final, meaning never reassigned. To remember something that changes between loops, keep it in a field of the mechanism, or in a local declared inside the body.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One-Shot Commands</h2><ul>
      <li><span class="num">1</span><span>A body that never calls yield, wait, waitUntil, await or park</span></li>
      <li><span class="num">2</span><span>It runs start to finish in the single loop where it starts</span></li>
      <li><span class="num">3</span><span>Right for small instant jobs on software</span></li>
    </ul></div>''',
        "speak": "A command whose body never calls a yielding method, yield, wait, wait until, await or park, is a one-shot. It runs from start to finish in the single loop where it starts. That is the right tool for a small instant job on software, like resetting the gyro.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A One-Shot for Software</div>
    <pre class="code"><code><span class="t">Command</span>.<span class="me">noRequirements</span>(_ -&gt; gyro.<span class="me">reset</span>()).<span class="me">named</span>(<span class="s">"Reset Gyro"</span>);</code></pre>''',
        "speak": "Here is the gyro reset again as a complete one-shot: no requirements, no yielding, and a name for the log.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why One-Shots Should Not Move Hardware</h2><ul>
      <li><span class="num">1</span><span>It finishes at once, so a sequence thinks the mechanism arrived</span></li>
      <li><span class="num">2</span><span>It never appears in the scheduler snapshot (Lesson 37.4)</span></li>
      <li><span class="num">3</span><span>It is hard to see when something goes wrong</span></li>
    </ul></div>''',
        "speak": "It is the wrong tool for moving hardware, for two reasons. It finishes immediately, so anything waiting for it, a sequence or an await, believes the mechanism has arrived when the motor has barely started. And a one-shot appears in the log events but never in the standard snapshot, because it starts and ends inside one loop, so it is hard to see when it goes wrong.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Classic Mistake</div>
    <pre class="code"><code><span class="c">// Bad: returns at once, so a sequence starts the rollers immediately</span>
<span class="k">public</span> <span class="t">Command</span> deployWrist()
{
    <span class="k">return</span> run(_ -&gt; setWristOut(true)).<span class="me">named</span>(<span class="s">"Bad Deploy Wrist"</span>);
}</code></pre>''',
        "speak": "Here is the classic mistake, in a slap-down intake that jams if the rollers start before the wrist is fully down. This deploy wrist sets the wrist out and returns at once, so a sequence starts the rollers immediately.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Fix: Wait for a Sensor</div>
    <pre class="code"><code><span class="c">// Good: wait until a sensor says the wrist is down</span>
<span class="k">public</span> <span class="t">Command</span> deployWrist()
{
    <span class="k">return</span> run(coroutine -&gt; {
        setWristOut(true);
        coroutine.<span class="me">waitUntil</span>(<span class="k">this</span>::isWristDown);
    }).<span class="me">named</span>(<span class="s">"Deploy Wrist"</span>);
}</code></pre>''',
        "speak": "The fix is to wait until a sensor says the wrist is down. Now the command stays alive until the wrist really is down, and a sequence waits for it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Sensor First, Time Second</h2><ul>
      <li><span class="num">1</span><span>Waiting for a sensor is best</span></li>
      <li><span class="num">2</span><span>No sensor: a fixed wait of 0.35 seconds is a decent second choice</span></li>
      <li><span class="num">3</span><span>The right delay changes with air pressure and load</span></li>
      <li><span class="num">4</span><span>A sensor wait should also have a timeout (Lesson 37.3)</span></li>
    </ul></div>''',
        "speak": "Waiting for a sensor is best. With no sensor, a fixed wait, say point three five seconds, is a decent second choice, but the right delay changes with air pressure and load. And a wait that depends on a sensor should also have a timeout, in case the sensor never fires. Lesson 37.3 shows how.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Implementing Command Yourself</h2><ul>
      <li><span class="num">1</span><span>run(Coroutine coroutine): the body</span></li>
      <li><span class="num">2</span><span>name(): the command name</span></li>
      <li><span class="num">3</span><span>requirements(): a Set of EVERY mechanism it controls</span></li>
      <li><span class="num">4</span><span>Optional: priority(), onCancel(), and in alpha 8 onExit()</span></li>
    </ul></div>''',
        "speak": "When a command needs its own fields or unusually complex logic, write a class that implements Command. The interface asks for three things. Run, which is the body and reads like a builder body. Name. And requirements, a set of every mechanism the command controls. Optional extras are priority, on cancel, and, in 2027 alpha 8, on exit.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Command Class Inside the Mechanism</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Intake</span> <span class="k">implements</span> <span class="t">Mechanism</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">DriveMotor</span> motor = <span class="k">new</span> <span class="t">DriveMotor</span>(<span class="n">5</span>);
    <span class="k">private</span> <span class="k">final</span> <span class="t">DigitalInput</span> beamBreak = <span class="k">new</span> <span class="t">DigitalInput</span>(<span class="n">1</span>);

    <span class="k">private</span> <span class="k">void</span> setThrottle(<span class="k">double</span> throttle)
    {
        motor.<span class="me">setThrottle</span>(throttle);
    }

    <span class="k">public</span> <span class="t">Command</span> feedUntilLoadedCommand()
    {
        <span class="k">return</span> <span class="k">new</span> <span class="t">FeedUntilLoaded</span>();
    }</code></pre>''',
        "speak": "To keep the hardware private, declare the class inside the mechanism. A non-static nested class belongs to one intake object and can use its private methods. The intake returns it from a public factory like any other command.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Nested Command Class</div>
    <pre class="code"><code>    <span class="k">private</span> <span class="k">final</span> <span class="k">class</span> <span class="t">FeedUntilLoaded</span> <span class="k">implements</span> <span class="t">Command</span>
    {
        <span class="k">@Override</span>
        <span class="k">public</span> <span class="k">void</span> run(<span class="t">Coroutine</span> coroutine)
        {
            setThrottle(<span class="n">0.6</span>);
            coroutine.<span class="me">waitUntil</span>(beamBreak::get);
            setThrottle(<span class="n">0.0</span>);
        }

        <span class="k">@Override</span>
        <span class="k">public</span> <span class="k">void</span> onCancel()
        {
            setThrottle(<span class="n">0.0</span>);
        }

        <span class="k">@Override</span>
        <span class="k">public</span> <span class="t">String</span> name()
        {
            <span class="k">return</span> <span class="s">"Feed Until Loaded"</span>;
        }

        <span class="k">@Override</span>
        <span class="k">public</span> <span class="t">Set</span>&lt;<span class="t">Mechanism</span>&gt; requirements()
        {
            <span class="k">return</span> <span class="t">Set</span>.<span class="me">of</span>(<span class="t">Intake</span>.<span class="k">this</span>);
        }
    }
}</code></pre>''',
        "speak": "Feed until loaded sets the throttle, waits for the beam break, then stops. On cancel also stops the motor. Requirements returns a set holding Intake dot this, the intake object this command belongs to.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What the Compiler Stops Checking</h2><ul>
      <li><span class="num">1</span><span>A builder will not let you skip the name or requirements</span></li>
      <li><span class="num">2</span><span>A class compiles with requirements() returning Set.of()</span></li>
      <li><span class="num">3</span><span>That command runs without owning the intake</span></li>
      <li><span class="num">4</span><span>Fields keep their values between runs: reset them at the top of run</span></li>
    </ul></div>''',
        "speak": "Notice what the compiler no longer checks for you. A builder will not let you skip the name or the requirements, but a class compiles happily with requirements returning an empty set. That command would run without owning the intake, and the scheduler would let any other command drive it at the same moment. Also, a class is an ordinary object, so a field set in one run is still set in the next. Reset fields at the top of run.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Making a motor field public</li>
      <li><span class="check">!</span>Building a command and never using it: building does not schedule</li>
      <li><span class="check">!</span>Expecting the body to run when the command is built</li>
      <li><span class="check">!</span>Using a local variable that changes inside a lambda</li>
      <li><span class="check">!</span>A one-shot command that moves hardware</li>
      <li><span class="check">!</span>An empty requirements() in your own Command class</li>
      <li><span class="check">!</span>Reusing a command object that holds state</li>
    </ul></div>''',
        "speak": "Seven pitfalls. A public motor field. Building a command and never scheduling it, which does nothing. Expecting the body to run at build time. Using a local that changes inside a lambda, which the compiler rejects. A one-shot that moves hardware. An empty requirements in your own class. And reusing a command object that holds state.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Most commands come from mechanism factories; Command.noRequirements or requiring for coordination; a class only for complex logic.</li>
      <li><span class="check">&#10003;</span>Hardware and the methods that drive it stay private; expose public methods that return commands.</li>
      <li><span class="check">&#10003;</span>Put parameters in the name; each call builds a new command.</li>
      <li><span class="check">&#10003;</span>Builder lambdas are stored, not run, when the command is built.</li>
      <li><span class="check">&#10003;</span>A command that never yields is a one-shot: never for moving hardware.</li>
      <li><span class="check">&#10003;</span>A class command must supply run, name and requirements itself.</li>
    </ul></div>''',
        "speak": "To recap. Most commands come from mechanism factories. Keep hardware private and expose commands, so every change passes through the scheduler. Put parameters in the name. Builder lambdas are stored, not run, at build time. A command that never yields is a one-shot, so never use it to move hardware. And a class command must supply run, name and requirements itself.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Hello Command</div>
    <pre class="code"><code><span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">schedule</span>(
    <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"step 1 at "</span> + <span class="t">Timer</span>.<span class="me">getTimestamp</span>());
        coroutine.<span class="me">wait</span>(<span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">2</span>));
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"step 2 at "</span> + <span class="t">Timer</span>.<span class="me">getTimestamp</span>());
    }).<span class="me">named</span>(<span class="s">"Hello Command"</span>)
);</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. After adding four imports, you put this at the end of the Robot constructor. It schedules a command that prints, waits two seconds, and prints again.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run it: step 1 right away, step 2 about two seconds later</span></li>
      <li><span class="num">2</span><span>Delete the wait line: both lines print at the same moment</span></li>
      <li><span class="num">3</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Run it, and step one prints right away, with step two about two seconds later. Delete the wait line, and the command no longer yields. It is a one-shot, so both lines print together with the same timestamp. Then undo your changes. Next up, lesson 37.2: compositions in depth.",
    },
]
