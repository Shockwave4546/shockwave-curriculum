BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 39 &middot; WPILib Triggers</div>
      <h1>Joystick Axes as Triggers and the Xbox-Controller Helpers</h1>
      <p class="scr-sub">Buttons, sticks, thresholds, and the deadband trap.</p>
    </div>''',
        "speak": "Lesson 25.6 used a handful of buttons. A gamepad has more: two sticks, two analog triggers, a d-pad and a couple of menu buttons. Buttons are already on or off, but a stick reports a number, so turning one into a trigger means choosing a threshold. This lesson covers the helpers, axis triggers, and one trap that catches almost every team: the deadband.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>On or off, versus continuous</span></li>
      <li><span class="num">2</span><span>The CommandXboxController helpers</span></li>
      <li><span class="num">3</span><span>Axis triggers</span></li>
      <li><span class="num">4</span><span>The deadband trap</span></li>
      <li><span class="num">5</span><span>D-pad, flight sticks, a disconnected controller</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Two kinds of input. The full set of controller helpers. Axis triggers, with three details that matter. The deadband trap. And the d-pad, flight sticks, and a trigger that warns you when the controller is unplugged.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Kinds of Input</h2><ul>
      <li><span class="num">1</span><span>On or off: a button, a d-pad direction, a pulled trigger</span></li>
      <li><span class="num">2</span><span>That is a Trigger, bound to a command</span></li>
      <li><span class="num">3</span><span>A continuous value: how far a stick is pushed</span></li>
      <li><span class="num">4</span><span>That is not a trigger: pass it as a DoubleSupplier</span></li>
    </ul></div>''',
        "speak": "A controller gives two kinds of information, and they go to different places. On or off, like a button, a d-pad direction, or an analog trigger pulled past a threshold, is a trigger, bound to a command. A continuous value, like how far a stick is pushed, is not a trigger. It goes straight into a command as a double supplier, and the command reads it every loop.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Stick Goes Into the Command</div>
    <pre class="code"><code>drive.<span class="me">setDefaultCommand</span>(drive.<span class="me">arcadeCommand</span>(() -&gt; -driver.<span class="me">getLeftY</span>(), () -&gt; -driver.<span class="me">getRightX</span>()));</code></pre>''',
        "speak": "Drive and arcade command are the course's made-up names. On W P I lib's controllers, a stick pushed forward or left reads negative, so drive code usually negates the readings, because the robot frame has forward and left as positive, as lesson 33.1 said. The rest of this lesson is about the first kind: using a number to decide yes or no.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Command Xbox Controller Helpers</h2><ul>
      <li><span class="num">1</span><span>Face buttons: a, b, x, y</span></li>
      <li><span class="num">2</span><span>Bumpers: leftBumper, rightBumper</span></li>
      <li><span class="num">3</span><span>Center: view, menu, xbox</span></li>
      <li><span class="num">4</span><span>Stick presses: leftStick, rightStick</span></li>
      <li><span class="num">5</span><span>D-pad: dpadUp, dpadDown, dpadLeft, dpadRight</span></li>
      <li><span class="num">6</span><span>Analog triggers: leftTrigger, rightTrigger, optional threshold, default 0.5</span></li>
      <li><span class="num">7</span><span>Axis values: getLeftX, getLeftY and so on</span></li>
    </ul></div>''',
        "speak": "Each controller class comes in a command version whose methods return triggers. For an Xbox layout, that is Command Xbox Controller. It has the four face buttons, two bumpers, three center buttons, two stick presses, four d-pad directions, and two analog triggers, true when the pull is greater than a threshold, default one half. The number getters are numbers, not triggers.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Built from a Port Number</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">final</span> <span class="t">CommandXboxController</span> driver = <span class="k">new</span> <span class="t">CommandXboxController</span>(<span class="n">0</span>);</code></pre>''',
        "speak": "You build it from the Driver Station port number. Prefer the named methods over raw button numbers: the right bumper method can be read and checked at a glance on match day, and a bare button seven cannot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Names and Other Controllers</h2><ul>
      <li><span class="num">1</span><span>view and menu: older code says back and start</span></li>
      <li><span class="num">2</span><span>xbox is the logo button</span></li>
      <li><span class="num">3</span><span>CommandDualSenseController, CommandDualShock4Controller, CommandLogitechF310Controller, CommandJoystick</span></li>
      <li><span class="num">4</span><span>CommandGamepad names face buttons by position: faceDown, faceRight, faceLeft, faceUp</span></li>
      <li><span class="num">5</span><span>Use the class that matches the device in the slot</span></li>
    </ul></div>''',
        "speak": "The two small center buttons are view and menu. Older code and 2026 guides call them back and start. Other controllers have their own classes with the same pattern, for P S five, P S four, Logitech and flight sticks. Use the class that matches the device in the Driver Station slot. W P I lib 2027 also has a generic Command Gamepad, which names the face buttons by position, so the same code fits any layout.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">One Method for Every Binding</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">void</span> configureBindings()
{
    driver.<span class="me">rightTrigger</span>().<span class="me">whileTrue</span>(shooter.<span class="me">shootCommand</span>());      <span class="c">// pull to shoot</span>
    driver.<span class="me">leftBumper</span>().<span class="me">whileTrue</span>(intake.<span class="me">runCommand</span>());           <span class="c">// hold to intake</span>
    driver.<span class="me">y</span>().<span class="me">onTrue</span>(arm.<span class="me">raiseCommand</span>());                        <span class="c">// tap to raise</span>
    driver.<span class="me">dpadDown</span>().<span class="me">onTrue</span>(arm.<span class="me">lowerCommand</span>());
}</code></pre>''',
        "speak": "Mapping ideas on one page is a good habit. Keep every binding in one method, and write the button next to the idea. Pull the right trigger to shoot, hold the left bumper to intake, tap y to raise the arm, and the d-pad down lowers it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Axis Triggers</div>
    <pre class="code"><code><span class="k">int</span> leftY = <span class="t">XboxController</span>.<span class="t">Axis</span>.LEFT_Y.value;

<span class="t">Trigger</span> pushedForward = driver.<span class="me">getHID</span>().<span class="me">axisLessThan</span>(leftY, -<span class="n">0.5</span>);          <span class="c">// reading below -0.5</span>
<span class="t">Trigger</span> pushedBack = driver.<span class="me">getHID</span>().<span class="me">axisGreaterThan</span>(leftY, <span class="n">0.5</span>);           <span class="c">// reading above 0.5</span>
<span class="t">Trigger</span> pushedEitherWay = driver.<span class="me">getHID</span>().<span class="me">axisMagnitudeGreaterThan</span>(leftY, <span class="n">0.5</span>); <span class="c">// |reading| above 0.5</span>

pushedForward.<span class="me">whileTrue</span>(intake.<span class="me">runCommand</span>());</code></pre>''',
        "speak": "To make a trigger from a stick axis, ask the controller's underlying generic H I D for one of three kinds, giving the axis number and a threshold. Axis less than is true below a value, axis greater than above a value, and axis magnitude greater than ignores the sign. Axis numbers come from the controller's axis enum.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Details</h2><ul>
      <li><span class="num">1</span><span>The sign: pushed forward is negative on Y axes</span></li>
      <li><span class="num">2</span><span>axisGreaterThan(leftY, 0.5) fires when pulled back</span></li>
      <li><span class="num">3</span><span>axisMagnitudeGreaterThan ignores the sign</span></li>
      <li><span class="num">4</span><span>Same axis and threshold returns the same Trigger object</span></li>
      <li><span class="num">5</span><span>Analog triggers: 0 to 1, use leftTrigger(threshold)</span></li>
    </ul></div>''',
        "speak": "Three details matter. First, the sign: pushed forward is a negative reading on the Y axes, so axis greater than one half fires when the stick is pulled back, the opposite of what a beginner expects. When in doubt, print the axis and push the stick. Second, magnitude ignores the sign. Third, asking twice for the same axis and threshold returns the same trigger, so two bindings share one signal.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Or Build the Trigger Yourself</div>
    <pre class="code"><code><span class="t">Trigger</span> pushedForward = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; driver.<span class="me">getLeftY</span>() &lt; -<span class="n">0.5</span>);</code></pre>''',
        "speak": "You can also skip the helper and build the trigger yourself. That is sometimes clearer, and it gives you a place to add logic, which lesson 39.3 uses. This one reads the deadbanded getter instead of the raw axis, and that difference leads to the next trap.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Deadband Trap</h2><ul>
      <li><span class="num">1</span><span>A stick at rest drifts a few percent</span></li>
      <li><span class="num">2</span><span>The number getters apply a deadband: 0.1, and 0.01 for analog triggers</span></li>
      <li><span class="num">3</span><span>Then they rescale, so full push still reaches 1.0</span></li>
      <li><span class="num">4</span><span>The axis triggers read the raw axis: no deadband</span></li>
    </ul></div>''',
        "speak": "A stick nobody is touching does not read exactly zero; it drifts by a few percent. So the controller's number getters apply a deadband: they return zero whenever the raw reading is within one tenth of zero, then rescale what is left so full push still reaches one. The trap: the axis triggers read the raw axis, with no deadband. So the trigger fires on drift that the getter hides.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Raw Versus Deadbanded</h2><ul>
      <li><span class="num">1</span><span>Raw 0.07 (drift): getLeftY is 0.0, trigger above 0.05 is true</span></li>
      <li><span class="num">2</span><span>Raw 0.15: getLeftY about 0.056, trigger true</span></li>
      <li><span class="num">3</span><span>Raw -0.6: getLeftY about -0.556, trigger true</span></li>
      <li><span class="num">4</span><span>The same threshold is not the same stick position</span></li>
    </ul></div>''',
        "speak": "Here are the numbers. A raw drift of zero point oh seven: the getter says zero, but a trigger with a threshold of zero point oh five is true. A raw zero point one five reads about zero point oh five six. And a raw negative zero point six reads about negative zero point five five six, because the rescaling means a threshold on the getter and on the raw axis are not the same stick position.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Rules</h2><ul>
      <li><span class="num">1</span><span>Pick thresholds well above the noise</span></li>
      <li><span class="num">2</span><span>Below about 0.15 on a raw axis fires by accident</span></li>
      <li><span class="num">3</span><span>For was it pushed at all: 0.5 or more is safe</span></li>
      <li><span class="num">4</span><span>Be consistent: build the trigger from getLeftY to match the drive code</span></li>
    </ul></div>''',
        "speak": "Two rules keep this under control. Pick thresholds well above the noise: anything below about zero point one five on a raw axis will fire by accident on some stick, and for was the stick pushed at all, one half or more is safe. And be consistent: if you want the same behavior as the numbers the drive code sees, build the trigger from the getter, not the raw axis.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">D-pad, Flight Sticks, Disconnects</h2><ul>
      <li><span class="num">1</span><span>D-pad buttons are triggers like any other</span></li>
      <li><span class="num">2</span><span>CommandJoystick: trigger, top, getX, getY, getTwist, getThrottle</span></li>
      <li><span class="num">3</span><span>CommandGenericHID: button, eight pov directions, three axis triggers</span></li>
      <li><span class="num">4</span><span>isConnected tells you if the Driver Station has the device</span></li>
    </ul></div>''',
        "speak": "The d-pad buttons are triggers like any other. A flight stick has trigger and top for its two main buttons, and getters such as x, y, twist and throttle. A generic device offers numbered buttons, the eight point of view directions, and the three axis triggers. It can also tell you whether the Driver Station has the device at all.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Controller-Unplugged Warning</div>
    <pre class="code"><code><span class="k">new</span> <span class="t">Trigger</span>(() -&gt; !driver.<span class="me">getHID</span>().<span class="me">isConnected</span>()).<span class="me">whileTrue</span>(leds.<span class="me">controllerWarningCommand</span>());</code></pre>''',
        "speak": "That makes a handy trigger for a warning light, because a loose U S B cable at an event is a common problem. While the controller is not connected, the LEDs run the controller warning command.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Buttons While Disabled</h2><ul>
      <li><span class="num">1</span><span>Buttons can be pressed while the robot is disabled</span></li>
      <li><span class="num">2</span><span>The trigger fires, but mechanism commands cannot run</span></li>
      <li><span class="num">3</span><span>Lesson 37.4: what 2027 does when scheduled while disabled</span></li>
      <li><span class="num">4</span><span>A binding that does nothing in the pit: enable the robot</span></li>
    </ul></div>''',
        "speak": "Buttons can be pressed while the robot is disabled; the Driver Station keeps sending them. But commands on mechanisms still cannot run then. Lesson 37.4 explains what W P I lib 2027 does when a command is scheduled while disabled. So a binding that does nothing in the pit usually just needs the robot enabled.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Wrong direction on a Y axis</span></li>
      <li><span class="num">2</span><span>A tiny threshold on a raw axis</span></li>
      <li><span class="num">3</span><span>Comparing a raw-axis trigger with getLeftY</span></li>
      <li><span class="num">4</span><span>Using an axis trigger for driving</span></li>
      <li><span class="num">5</span><span>2026 names in 2027 code</span></li>
      <li><span class="num">6</span><span>The wrong controller class on a port</span></li>
      <li><span class="num">7</span><span>Expecting a mechanism command to run while disabled</span></li>
    </ul></div>''',
        "speak": "The pitfalls. Binding the wrong direction on a Y axis: forward is negative. A tiny threshold on a raw axis, which drift will fire. Comparing a raw axis trigger with the getter, which is rescaled. Using an axis trigger for driving, which needs the continuous value. Using 2026 names like back and start. The wrong controller class on a port. And expecting a mechanism command to run while disabled.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Buttons, d-pad, pulled triggers: Triggers. Sticks: DoubleSuppliers</span></li>
      <li><span class="num">2</span><span>CommandXboxController has the full helper set, trigger default 0.5</span></li>
      <li><span class="num">3</span><span>Axis triggers come from getHID(): forward on a Y axis is negative</span></li>
      <li><span class="num">4</span><span>Getters have a 0.1 deadband; axis triggers read raw</span></li>
      <li><span class="num">5</span><span>Other controllers have matching classes; CommandGamepad uses positions</span></li>
      <li><span class="num">6</span><span>isConnected makes a good warning trigger</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Buttons, d-pad directions and analog trigger pulls become triggers; stick positions go to a command as a double supplier. Command Xbox Controller has the full helper set. Axis triggers come from the generic H I D, and forward on a Y axis is negative. The getters apply a deadband but the axis triggers read raw, so keep thresholds above drift. And is connected makes a good warning trigger.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Three Bindings</div>
    <pre class="code"><code><span class="t">CommandXboxController</span> driver = <span class="k">new</span> <span class="t">CommandXboxController</span>(<span class="n">0</span>);
<span class="k">int</span> leftY = <span class="t">XboxController</span>.<span class="t">Axis</span>.LEFT_Y.value;
driver.<span class="me">getHID</span>().<span class="me">axisLessThan</span>(leftY, -<span class="n">0.5</span>).<span class="me">onTrue</span>(<span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"forward"</span>)).<span class="me">named</span>(<span class="s">"Forward"</span>));
driver.<span class="me">getHID</span>().<span class="me">axisGreaterThan</span>(leftY, <span class="n">0.5</span>).<span class="me">onTrue</span>(<span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"back"</span>)).<span class="me">named</span>(<span class="s">"Back"</span>));
driver.<span class="me">rightTrigger</span>(<span class="n">0.3</span>).<span class="me">onTrue</span>(<span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"trigger"</span>)).<span class="me">named</span>(<span class="s">"Trigger"</span>));</code></pre>''',
        "speak": "The lesson page has a checklist for simulation, with a gamepad or a keyboard from System Joysticks. Add the three imports, then put this at the end of the Robot constructor. It prints forward when the left stick passes negative one half, back when it passes positive one half, and trigger when the right trigger passes zero point three.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Drag a gamepad or Keyboard 0 into slot 0</span></li>
      <li><span class="num">2</span><span>Left stick forward past halfway: forward</span></li>
      <li><span class="num">3</span><span>Pulled all the way back: back. Right trigger past 30%: trigger</span></li>
      <li><span class="num">4</span><span>Slowly: forward prints as the number passes -0.5</span></li>
      <li><span class="num">5</span><span>Change axisLessThan to axisGreaterThan on -0.5: forward at rest</span></li>
      <li><span class="num">6</span><span>Undo; do not commit</span></li>
    </ul></div>''',
        "speak": "Run Simulate Robot Code and drag your gamepad into slot zero. Push the left stick forward past halfway: forward prints once. Pull it fully back: back. Pull the right trigger a little: trigger. Move the stick slowly and watch the Y number; forward prints as it passes negative one half. Then change axis less than to axis greater than: forward prints with the stick at rest, because zero is greater than negative one half. Undo your changes. That is lesson 39.2.",
    },
]
