BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 38 &middot; Command Scheduler</div>
      <h1>Scopes, Including Robot-Mode Scopes</h1>
      <p class="scr-sub">When something your code creates stops existing.</p>
    </div>''',
        "speak": "Lesson 25.3 gave the idea in one paragraph: the scheduler cancels a command or binding automatically when the place it was created has ended. This lesson shows exactly what a scope is, which four exist, which one your code is in at any moment, and what goes wrong when you guess.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>What a scope is for</span></li>
      <li><span class="num">2</span><span>The command scope</span></li>
      <li><span class="num">3</span><span>The opmode scope</span></li>
      <li><span class="num">4</span><span>Robot-mode scopes (alpha 8)</span></li>
      <li><span class="num">5</span><span>The global scope</span></li>
      <li><span class="num">6</span><span>Which scope am I in?</span></li>
    </ul></div>''',
        "speak": "Here's the plan. What a scope is for. Then the four scopes from narrowest to widest: the command scope, the opmode scope, the new robot-mode scopes in alpha eight, and the global scope. Finally, a quick way to tell which one your code is in.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Scope Is For</h2><ul>
      <li><span class="num">1</span><span>Commands scheduled in the scope are canceled</span></li>
      <li><span class="num">2</span><span>Triggers created in it stop being polled</span></li>
      <li><span class="num">3</span><span>Trigger bindings are deactivated, and their commands canceled</span></li>
      <li><span class="num">4</span><span>Default commands stop applying; the previous one returns</span></li>
      <li><span class="num">5</span><span>Periodic side jobs are removed</span></li>
    </ul></div>''',
        "speak": "A scope is a period of time during which something is valid. The scheduler records the scope in which each thing was created, and cleans it up when the scope ends. Commands are canceled. Triggers stop being polled. Bindings are deactivated, and any command they started is canceled. Default commands stop applying, and the previous default comes back. Periodic side jobs are removed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Scopes Help</h2><ul>
      <li><span class="num">1</span><span>No remembering to cancel autonomous when teleop starts</span></li>
      <li><span class="num">2</span><span>No removing autonomous-only bindings by hand</span></li>
      <li><span class="num">3</span><span>This only exists while X is happening: a property of where you wrote the line</span></li>
      <li><span class="num">4</span><span>The narrowest available scope is always picked</span></li>
    </ul></div>''',
        "speak": "Without scopes you would have to remember to cancel the autonomous routine when teleop starts, and remove autonomous-only bindings by hand. With them, this only exists while something is happening is a property of where you wrote the line. Whenever the library needs a scope, it picks the narrowest one available. From narrowest to widest, there are four.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Command Scope</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Command</span> driveAndIntake(<span class="t">Drive</span> drive, <span class="t">Intake</span> intake, <span class="t">Trigger</span> hasPiece)
{
    <span class="k">return</span> <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; {
        hasPiece.<span class="me">onTrue</span>(intake.<span class="me">stowCommand</span>());     <span class="c">// this binding exists only while this command runs</span>
        coroutine.<span class="me">await</span>(drive.<span class="me">driveForwardCommand</span>());
    }).<span class="me">named</span>(<span class="s">"Drive And Intake"</span>);
}</code></pre>''',
        "speak": "Code inside a command's body is in that command's scope. The binding on has piece is made when the command starts and removed when it ends, and if the stow command is running at that moment, it is canceled too. Use this for temporary controls, like while aiming, fire when the turret is on target.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Command Scope Rules</h2><ul>
      <li><span class="num">1</span><span>A command started by await or fork is in the parent scope</span></li>
      <li><span class="num">2</span><span>So a child never outlives its parent</span></li>
      <li><span class="num">3</span><span>A default command set inside a command lasts until it exits</span></li>
      <li><span class="num">4</span><span>Then the previous default is restored</span></li>
      <li><span class="num">5</span><span>The command keeps the mechanism while it runs</span></li>
    </ul></div>''',
        "speak": "A command started by another command, with await or fork, is in the parent's scope, which is why a child can never outlive its parent. A default command set from inside a command applies only until that command exits, and then the previous default is restored. The command also keeps ownership of that mechanism for as long as it runs.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The OpMode Scope</div>
    <pre class="code"><code><span class="t">@Autonomous</span>(name = <span class="s">"Drive Then Shoot"</span>)
<span class="k">public</span> <span class="k">class</span> <span class="t">DriveThenShoot</span> <span class="k">implements</span> <span class="t">OpMode</span>
{
    <span class="k">public</span> <span class="t">DriveThenShoot</span>(<span class="t">Robot</span> robot)
    {
        <span class="c">// applies only while this opmode is selected; the Robot's own default comes back afterward</span>
        robot.intake.<span class="me">setDefaultCommand</span>(robot.intake.<span class="me">stowCommand</span>());

        <span class="c">// starts the routine when the robot is enabled in autonomous</span>
        <span class="t">RobotModeTriggers</span>.<span class="me">autonomous</span>().<span class="me">onTrue</span>(<span class="t">Autos</span>.<span class="me">driveThenShoot</span>(robot.drive, robot.shooter));
    }
}</code></pre>''',
        "speak": "An opmode is one selectable mode of robot behavior, and its constructor, start and periodic, outside a command, are in the opmode scope. This opmode sets a default command that applies only while it is selected, and binds the routine to the autonomous robot mode trigger.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">OpMode Scope Details</h2><ul>
      <li><span class="num">1</span><span>Dropped when the opmode is no longer selected</span></li>
      <li><span class="num">2</span><span>RobotModeTriggers: autonomous, teleop, utility, disabled</span></li>
      <li><span class="num">3</span><span>Binding to autonomous needs no start method</span></li>
      <li><span class="num">4</span><span>The routine is canceled with no cleanup from you</span></li>
      <li><span class="num">5</span><span>The constructor runs at selection, while still disabled</span></li>
    </ul></div>''',
        "speak": "Lesson 25.7 started the routine from start. Binding it to the autonomous trigger is another way, and it needs no start at all. Its siblings are teleop, utility and disabled. Either way the routine is in the opmode scope, so when the opmode ends, the routine is canceled with no cleanup from you. But the constructor runs when the opmode is selected, while the robot is still disabled, so scheduling a command that moves a mechanism there does not work. Lesson 38.4 explains.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Robot-Mode Scopes (Alpha 8)</h2><ul>
      <li><span class="num">1</span><span>Projects built on TimedRobot have no opmode selected</span></li>
      <li><span class="num">2</span><span>From alpha 8: autonomous, teleop and utility scopes</span></li>
      <li><span class="num">3</span><span>Code outside commands gets the current robot mode scope</span></li>
      <li><span class="num">4</span><span>Disabled has no scope: code there is global</span></li>
    </ul></div>''',
        "speak": "Not every project uses opmodes. A program built on timed robot still has autonomous init, teleop init and friends, but no opmode is selected, so there is no opmode scope. From alpha eight, the scheduler fills that gap with three robot-mode scopes: autonomous, teleop and utility. Code that runs with no opmode selected, outside a command, gets the scope of the current robot mode.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Robot-Mode Scopes in Code</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Robot</span> <span class="k">extends</span> <span class="t">TimedRobot</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">CommandGamepad</span> driver = <span class="k">new</span> <span class="t">CommandGamepad</span>(<span class="n">0</span>);
    <span class="k">private</span> <span class="k">final</span> <span class="t">Drive</span> drive = <span class="k">new</span> <span class="t">Drive</span>();
    <span class="k">private</span> <span class="k">final</span> <span class="t">Shooter</span> shooter = <span class="k">new</span> <span class="t">Shooter</span>();

    <span class="t">@Override</span>
    <span class="k">public</span> <span class="k">void</span> robotPeriodic()
    {
        <span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">run</span>();
    }
</code></pre>''',
        "speak": "Here a timed robot project runs the scheduler in robot periodic.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Autonomous and Teleop Scopes</div>
    <pre class="code"><code>    <span class="t">@Override</span>
    <span class="k">public</span> <span class="k">void</span> autonomousInit()
    {
        <span class="c">// autonomous scope: canceled by the scheduler when autonomous ends</span>
        <span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">schedule</span>(<span class="t">Autos</span>.<span class="me">driveThenShoot</span>(drive, shooter));
    }

    <span class="t">@Override</span>
    <span class="k">public</span> <span class="k">void</span> teleopInit()
    {
        <span class="c">// teleop scope: this binding only works in teleop</span>
        driver.<span class="me">faceDown</span>().<span class="me">onTrue</span>(shooter.<span class="me">shootCommand</span>());
    }
}</code></pre>''',
        "speak": "In autonomous init, the scheduled routine is in the autonomous scope, so the scheduler cancels it when autonomous ends. In teleop init, the binding is in the teleop scope, so it only works in teleop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Alpha 7 Versus Alpha 8</h2><ul>
      <li><span class="num">1</span><span>Alpha 7: no mode scopes; both lines land in the global scope</span></li>
      <li><span class="num">2</span><span>The autonomous routine had to be canceled by hand</span></li>
      <li><span class="num">3</span><span>The teleop binding stayed active in every mode</span></li>
      <li><span class="num">4</span><span>A trigger object in a mode scope stays alive; its bindings use the mode scope</span></li>
    </ul></div>''',
        "speak": "In alpha seven, the same code had no mode scopes. Both lines would land in the global scope, so the autonomous routine had to be canceled by hand, and the teleop binding stayed active in every mode afterward. Disabled has no scope of its own, because it would collide with the global one. A trigger object created in a robot-mode scope is kept alive like a global, but its bindings still use the mode scope.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Global Scope</h2><ul>
      <li><span class="num">1</span><span>Always active, never cleaned up by the scheduler</span></li>
      <li><span class="num">2</span><span>Guaranteed only in the Robot constructor and field initializers</span></li>
      <li><span class="num">3</span><span>And in code they call, like mechanism constructors</span></li>
      <li><span class="num">4</span><span>Use it for default commands, driver controls, basic safety bindings</span></li>
    </ul></div>''',
        "speak": "The widest scope is global: always active, and never cleaned up. W P I lib guarantees you are in it only in the Robot class's constructor and field initializers, and the code they call, such as your mechanism constructors. Put in the global scope only what should always exist: default commands, driver controls, and basic safety bindings.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Global Default Command</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Robot</span> <span class="k">extends</span> <span class="t">OpModeRobot</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">Arm</span> arm = <span class="k">new</span> <span class="t">Arm</span>();

    <span class="k">public</span> <span class="t">Robot</span>()
    {
        arm.<span class="me">setDefaultCommand</span>(arm.<span class="me">holdPositionCommand</span>()); <span class="c">// global: stays for the whole program</span>
    }
}</code></pre>''',
        "speak": "Here the Robot constructor sets the arm's default command. It is global, so it stays for the whole program.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Warning About Periodic Code</h2><ul>
      <li><span class="num">1</span><span>robotPeriodic and the mode methods may be global or opmode</span></li>
      <li><span class="num">2</span><span>It depends on when the robot connected and when an opmode was selected</span></li>
      <li><span class="num">3</span><span>Do not create bindings there and assume a scope</span></li>
    </ul></div>''',
        "speak": "A warning from W P I lib's documentation. Code in robot periodic and the other mode methods can be in the global scope or an opmode scope, depending on when the robot connected to the Driver Station and when an opmode was selected. Do not create bindings there and assume which scope you got.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Which Scope Am I In?</h2><ul>
      <li><span class="num">1</span><span>Inside a command body: that command</span></li>
      <li><span class="num">2</span><span>Opmode constructor, start or periodic, outside a command: that opmode</span></li>
      <li><span class="num">3</span><span>Alpha 8, robot mode method, no opmode: autonomous, teleop or utility</span></li>
      <li><span class="num">4</span><span>Robot constructor and field initializers: global</span></li>
      <li><span class="num">5</span><span>Disabled, no opmode selected: global</span></li>
    </ul></div>''',
        "speak": "Inside a command's body, you are in that command. In an opmode's constructor, start or periodic, outside a command, you are in that opmode. In alpha eight, in a robot mode method with no opmode selected, you are in that robot mode. In the Robot constructor and field initializers, you are global. And while disabled with no opmode selected, you are also global.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>A long-lived binding inside a short-lived command</span></li>
      <li><span class="num">2</span><span>Mode-specific behavior in the Robot constructor</span></li>
      <li><span class="num">3</span><span>Bindings in robotPeriodic, assuming a scope</span></li>
      <li><span class="num">4</span><span>Expecting robot-mode scopes in an older project</span></li>
      <li><span class="num">5</span><span>Expecting a scope for disabled</span></li>
    </ul></div>''',
        "speak": "Pitfalls. A command that only creates a binding and returns ends at once, and the binding goes with it. Mode-specific behavior in the Robot constructor is global, so it affects every mode. Bindings in robot periodic may or may not survive a mode change. Alpha seven projects have no robot-mode scopes. And disabled has no scope; code there is global.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A scope decides when something your code creates stops existing</span></li>
      <li><span class="num">2</span><span>Narrowest first: command, opmode, robot mode (alpha 8), global</span></li>
      <li><span class="num">3</span><span>A binding made inside a command lives only while it runs</span></li>
      <li><span class="num">4</span><span>Opmode code is canceled when the opmode ends</span></li>
      <li><span class="num">5</span><span>Alpha 8 adds autonomous, teleop and utility; disabled has none</span></li>
      <li><span class="num">6</span><span>Global is guaranteed only in the Robot constructor and field initializers</span></li>
    </ul></div>''',
        "speak": "Key takeaways. A scope decides when something your code creates stops existing. The scheduler uses the narrowest scope available: command, then opmode, then, in alpha eight, robot mode, then global. A binding made inside a command lives only while the command runs. A routine scheduled in an opmode is canceled when the opmode ends. And global is guaranteed only in the Robot constructor and field initializers, which is where default commands and driver controls belong.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Binding Demo</div>
    <pre class="code"><code><span class="k">public</span> <span class="t">Command</span> bindingDemoCommand(<span class="t">Trigger</span> first)
{
    <span class="k">return</span> <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; {
        first.<span class="me">onTrue</span>(<span class="t">Command</span>.<span class="me">noRequirements</span>(inner -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"first pressed"</span>)).<span class="me">named</span>(<span class="s">"Print"</span>));
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"demo started"</span>);
        coroutine.<span class="me">park</span>();
    }).<span class="me">whenCanceled</span>(() -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"demo canceled"</span>)).<span class="me">named</span>(<span class="s">"Binding Demo"</span>);
}</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. Add this command to a mechanism. It creates a binding on the first button, prints demo started, and parks. When canceled, it prints demo canceled. In the Robot constructor, bind it so a second button toggles it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Press first a few times: nothing prints; the binding does not exist yet</span></li>
      <li><span class="num">2</span><span>Press second: demo started. Now first prints first pressed each time</span></li>
      <li><span class="num">3</span><span>Press second again: demo canceled. Press first: nothing prints</span></li>
      <li><span class="num">4</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Press the first button, and nothing prints, because the binding does not exist yet. Press the second button: demo started. Now each press of the first prints first pressed. Press the second again: demo canceled, and the first button prints nothing, because the binding left with the command that created it. Then undo your changes. Next up, lesson 38.4: scheduler gotchas.",
    },
]
