BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 31 &middot; Dev Environment &amp; Tooling</div>
      <h1>Desktop Simulation</h1>
      <p class="scr-sub">Run your robot program on your laptop, with no robot at all.</p>
    </div>''',
        "speak": "On a real team the robot is never free when you want it. The mechanical team is working on it, the battery is charging, or it's the night before an event. Simulation lets you run your robot program on your own laptop. You can switch modes, push a joystick, and watch what your code does.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Simulation Is For</h2><ul>
      <li><span class="num">1</span><span>Catches mistakes in your logic before code goes near a mechanism</span></li>
      <li><span class="num">2</span><span>It does not tell you how heavy the arm is or how much the wheels slip</span></li>
      <li><span class="num">3</span><span>Code that works in simulation still needs testing on the robot</span></li>
    </ul></div>''',
        "speak": "It's the fastest way to catch a mistake in your logic. But simulation tests your program's logic only. It doesn't tell you how heavy the arm is, or how much the wheels slip, so a program that behaves in simulation still needs testing on the robot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Turn On Desktop Support</h2><ul>
      <li><span class="num">1</span><span>Check Enable Desktop Support when you create the project (31.1)</span></li>
      <li><span class="num">2</span><span>Or run WPILib: Change Desktop Support Enabled Setting; run it again to turn it off</span></li>
      <li><span class="num">3</span><span>Or in build.gradle, change includeDesktopSupport = false to true</span></li>
      <li><span class="num">4</span><span>Not every vendor library supports it; some may crash the simulation</span></li>
    </ul></div>''',
        "speak": "Simulation needs desktop support switched on. You have three ways. Check Enable Desktop Support when you create the project. Or run Change Desktop Support Enabled Setting on an existing project, and run it again to turn it off. Or open build dot gradle and change include Desktop Support from false to true. One warning: not every vendor library supports it, and code using a library without simulation support may even crash.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Run the Simulation</h2><ul>
      <li><span class="num">1</span><span>Ctrl+Shift+P (Cmd+Shift+P on macOS), type WPILib</span></li>
      <li><span class="num">2</span><span>Choose WPILib: Simulate Robot Code</span></li>
      <li><span class="num">3</span><span>A dialog lists simulation extensions; Sim GUI is selected by default</span></li>
      <li><span class="num">4</span><span>Press Ok and the Simulation GUI opens</span></li>
    </ul></div>''',
        "speak": "To run it, open the Command Palette, type W P I lib, and choose Simulate Robot Code. V S Code builds the project on your laptop and shows a small dialog listing simulation extensions. Sim G U I is selected by default. Press Ok, and the Simulation G U I window opens.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Without the Sim GUI</div>
    <pre class="code"><code>********** Robot program starting **********
Default disabledInit() method... Override me!
Default disabledPeriodic() method... Override me!
Default robotPeriodic() method... Override me!</code></pre>''',
        "speak": "If you uncheck Sim G U I, the program still runs, but you get only console output in V S Code. It starts like this. A robot program starting banner, then messages saying the default disabled init, disabled periodic, and robot periodic methods are still there to be overridden.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Dialog, Run Button, and Terminal</h2><ul>
      <li><span class="num">1</span><span>Skip the dialog: add wpilib.skipSelectSimulateExtension: true to VS Code's settings.json</span></li>
      <li><span class="num">2</span><span>Do not use the plain run button for simulation: it does not set it up correctly</span></li>
      <li><span class="num">3</span><span>Terminal: ./gradlew run works in 2027; ./gradlew simulateJava no longer does</span></li>
      <li><span class="num">4</span><span>Use the Command Palette route</span></li>
    </ul></div>''',
        "speak": "If the dialog bothers you, there's a V S Code setting to skip it, and the project's build settings are used instead. You may see a plain run button next to the W P I lib logo. Don't use it for simulation. It doesn't set simulation up correctly. Simulation can also start from a terminal with Gradle W run, but older guides that say simulate Java are out of date. The Command Palette route is the one to use.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Tour of the Simulation GUI</h2><ul>
      <li><span class="num">1</span><span>Robot State: click the labels to change mode</span></li>
      <li><span class="num">2</span><span>Timing: robot timers</span></li>
      <li><span class="num">3</span><span>System Joysticks: joysticks and keyboards on your laptop</span></li>
      <li><span class="num">4</span><span>FMS: simulates field management behaviors</span></li>
    </ul></div>''',
        "speak": "The Simulation G U I looks a lot like the Glass tool. By default it shows these windows. Robot State is the current mode. Click the labels to change it, just as on the Driver Station. Timing shows the robot's timers. System Joysticks lists the joysticks and keyboards connected to your laptop. And F M S simulates many of the field management system's behaviors.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Windows</h2><ul>
      <li><span class="num">1</span><span>NetworkTables: data your program has published</span></li>
      <li><span class="num">2</span><span>Joysticks: the joysticks your robot code reads from</span></li>
      <li><span class="num">3</span><span>Other Devices: gyros and third-party simulated devices</span></li>
      <li><span class="num">4</span><span>Hardware menu: Addressable LEDs, Analog Inputs, DIO, Encoders, PDPs, PWM Outputs, Solenoids</span></li>
    </ul></div>''',
        "speak": "NetworkTables shows the data your program has published, the shared table of values that dashboards read. Joysticks lists the joysticks your robot code reads from. Other Devices holds anything else, like gyros. More windows, such as encoders, P W M outputs, and solenoids, are in the Hardware menu, but aren't shown until you add them.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Driving With a Joystick or Keyboard</div>
    <div class="scr-steps">
      <div class="step"><span class="n">1</span><span>Drag a real joystick or gamepad from System Joysticks to a slot under Joysticks.</span></div>
      <div class="step"><span class="n">2</span><span>Turn on the Map gamepad toggle under Joysticks, since the simulator does not apply the Driver Station's gamepad mapping by default.</span></div>
      <div class="step"><span class="n">3</span><span>No joystick? Drag a keyboard entry, such as Keyboard 0, into Joysticks. Choose keys in the DS menu, Keyboard 0 Settings.</span></div>
    </div>''',
        "speak": "Your code reads joysticks, so the simulation needs one. To use a real joystick or gamepad, drag it from System Joysticks to a slot under Joysticks. The Driver Station applies special mapping to gamepads and the simulator doesn't by default, so turn on the Map gamepad toggle. No joystick? Drag a keyboard entry, like Keyboard zero, in the same way, and choose its keys in the D S menu.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Keeping Vendor Code From Breaking Simulation</div>
    <pre class="code"><code>if (RobotBase.isReal()) {
    intakeMotor = new VendorMotor(0);
}</code></pre>''',
        "speak": "If a vendor's library doesn't work in simulation, wrap its setup in a check that's true only on a real robot. Robot Base dot is Real returns a boolean. On the robot, the motor is created. In simulation, it's skipped, so the library never runs. Anything skipped this way will be null in simulation, so code that uses it must be guarded too.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Dashboards in Simulation</h2><ul>
      <li><span class="num">1</span><span>Glass, Elastic, and AdvantageScope can show simulation data</span></li>
      <li><span class="num">2</span><span>AdvantageScope: File, then Connect to Simulator (Ctrl+Shift+K)</span></li>
      <li><span class="num">3</span><span>Glass: NetworkTables menu, NetworkTables Settings, enter localhost in Team/IP</span></li>
      <li><span class="num">4</span><span>31.4 explains what dashboards are for</span></li>
    </ul></div>''',
        "speak": "Glass, Elastic, and Advantage Scope can show simulation data when pointed at your own laptop. In Advantage Scope, choose File, then Connect to Simulator. No other setup is needed. In Glass, open NetworkTables Settings from the NetworkTables menu and enter local host in the Team slash I P field. Lesson 31.4 explains what dashboards are for.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Look and Feel, and Resetting</h2><ul>
      <li><span class="num">1</span><span>View menu: Zoom (text size) and Style (Classic, Light, or Dark)</span></li>
      <li><span class="num">2</span><span>Layout is saved in imgui.ini in the project folder you ran from</span></li>
      <li><span class="num">3</span><span>Delete imgui.ini for a clean slate</span></li>
      <li><span class="num">4</span><span>Run git status before git add . so you do not commit it</span></li>
    </ul></div>''',
        "speak": "The View menu has Zoom for text size, and Style, with Classic, Light, or Dark. The window layout is saved in a file named im gui dot ini in the project folder you ran the simulation from. Delete it to return to a clean slate. Because it lands in your project folder, run git status before git add dot, so you don't commit it by accident.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Clicking the plain run button: use WPILib: Simulate Robot Code.</li>
      <li><span class="check">!</span>Forgetting to enable Desktop Support.</li>
      <li><span class="check">!</span>Assuming every vendor library works in simulation: wrap setup in RobotBase.isReal().</li>
      <li><span class="check">!</span>Trusting simulation as a final test: it checks logic, not mass, friction, or wiring.</li>
      <li><span class="check">!</span>Committing imgui.ini: check git status before staging everything.</li>
    </ul></div>''',
        "speak": "Five pitfalls. Clicking the plain run button. Forgetting to enable desktop support. Assuming every vendor library works in simulation, when some can crash it. Trusting simulation as a final test, since it checks logic, not the real robot's mass, friction, or wiring. And committing im gui dot ini by accident.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Simulation runs your robot program on your laptop, so you can test logic without a robot.</li>
      <li><span class="check">&#10003;</span>Turn on Desktop Support, then run WPILib: Simulate Robot Code and keep Sim GUI selected.</li>
      <li><span class="check">&#10003;</span>In the Simulation GUI, click Robot State labels to change mode, and drag a joystick or keyboard to Joysticks.</li>
      <li><span class="check">&#10003;</span>RobotBase.isReal() lets you skip vendor code that does not support simulation.</li>
      <li><span class="check">&#10003;</span>AdvantageScope's Connect to Simulator and Glass's localhost setting show simulation data.</li>
    </ul></div>''',
        "speak": "To recap. Simulation runs your program on your laptop, so you can test logic without a robot. Turn on desktop support, then run Simulate Robot Code with Sim G U I selected. Click Robot State labels to change mode, and drag a joystick or keyboard into Joysticks to drive. Is Real lets you skip vendor code that doesn't support simulation. And Advantage Scope and Glass can show simulation data.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Check that includeDesktopSupport is true, then run Simulate Robot Code</span></li>
      <li><span class="num">2</span><span>Change modes in Robot State; drag Keyboard 0 into Joysticks</span></li>
      <li><span class="num">3</span><span>Try the View menu Style; connect AdvantageScope to the simulator</span></li>
      <li><span class="num">4</span><span>Run git status and look for imgui.ini</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Run your practice robot in simulation, change modes, drive with the keyboard, connect Advantage Scope, and check git status for that im gui file. Next up, lesson 31.4: the Driver Station, dashboards, and the robot network.",
    },
]
