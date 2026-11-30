BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 32 &middot; Unit Testing</div>
      <h1>Testing Subsystems</h1>
      <p class="scr-sub">Two ways to test code that owns hardware.</p>
    </div>''',
        "speak": "Pure logic is easy to test because nothing else is involved. A subsystem, like an intake, is harder. It normally owns real hardware, a motor controller and a sensor, and a laptop has neither. This lesson shows two ways to test a subsystem anyway. The first uses the I O layer from Chapter 20 and plain Java. The second is the approach W P I lib's own documentation shows, which uses simulated hardware.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Approach 1: Give the Subsystem a Fake IO</h2><ul>
      <li><span class="num">1</span><span>Chapter 20 split every subsystem into logic and an IO interface</span></li>
      <li><span class="num">2</span><span>On the robot: the real implementation, IntakeIOReal</span></li>
      <li><span class="num">3</span><span>In a test: a fake you write that stands in for the hardware</span></li>
      <li><span class="num">4</span><span>The fake remembers what it was told and hands back values the test chose</span></li>
      <li><span class="num">5</span><span>The subsystem cannot tell the difference</span></li>
    </ul></div>''',
        "speak": "Chapter 20 split every subsystem into its logic and an I O interface that touches the hardware. On the robot, the subsystem gets the real implementation, IntakeIOReal. In a test, it gets a fake: a small class you write that stands in for the hardware. It does nothing except remember what it was told, and hand back values the test chose. The subsystem can't tell the difference, which is the point of an interface.",
    },
    {
        "screen": '''<h2 class="scr-h2">The Contract from Chapter 20</h2>
<pre class="code"><code><span class="k">public</span> <span class="k">interface</span> <span class="t">IntakeIO</span>
{
    <span class="k">void</span> <span class="me">updateInputs</span>(<span class="t">IntakeInputs</span> inputs);

    <span class="k">void</span> <span class="me">setVoltage</span>(<span class="t">double</span> volts);
}</code></pre>''',
        "speak": "Here is the contract from Chapter 20. The interface has two methods: updateInputs, which fills in an inputs object, and setVoltage.",
    },
    {
        "screen": '''<h2 class="scr-h2">The Inputs Class</h2>
<pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">IntakeInputs</span>
{
    <span class="k">public</span> <span class="t">boolean</span> hasPiece = <span class="k">false</span>;
}</code></pre>''',
        "speak": "And the inputs class that goes with it. It has one field, hasPiece, which says whether a game piece is inside.",
    },
    {
        "screen": '''<h2 class="scr-h2">A Subsystem with Real Logic</h2>
<pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Intake</span>
{
    <span class="k">private</span> <span class="k">static</span> <span class="k">final</span> <span class="t">double</span> RUN_VOLTS = <span class="n">8.0</span>;

    <span class="k">private</span> <span class="k">final</span> <span class="t">IntakeIO</span> io;
    <span class="k">private</span> <span class="k">final</span> <span class="t">IntakeInputs</span> inputs = <span class="k">new</span> <span class="t">IntakeInputs</span>();
    <span class="k">private</span> <span class="t">boolean</span> wantsToRun = <span class="k">false</span>;

    <span class="k">public</span> <span class="t">Intake</span>(<span class="t">IntakeIO</span> io)
    {
        <span class="k">this</span>.io = io;
    }

    <span class="k">public</span> <span class="k">void</span> <span class="me">start</span>()
    {
        wantsToRun = <span class="k">true</span>;
    }

    <span class="k">public</span> <span class="k">void</span> <span class="me">stop</span>()
    {
        wantsToRun = <span class="k">false</span>;
    }

    <span class="k">public</span> <span class="k">void</span> <span class="me">periodic</span>()
    {
        io.<span class="me">updateInputs</span>(inputs);
        <span class="k">if</span> (wantsToRun &amp;&amp; !inputs.hasPiece)
        {
            io.<span class="me">setVoltage</span>(RUN_VOLTS);
        }
        <span class="k">else</span>
        {
            io.<span class="me">setVoltage</span>(<span class="n">0.0</span>);
        }
    }
}</code></pre>''',
        "speak": "Now a subsystem with real logic in it. The intake rolls while it has been asked to, and isn't holding a piece. Start and stop set a flag. Each loop, periodic reads the inputs, then sets eight volts if the intake wants to run and has no piece, and zero volts otherwise. Something has to call periodic every loop on the robot. In a test, the test calls it.",
    },
    {
        "screen": '''<h2 class="scr-h2">The Fake</h2>
<pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">IntakeIOFake</span> <span class="k">implements</span> <span class="t">IntakeIO</span>
{
    <span class="k">public</span> <span class="t">boolean</span> pieceInside = <span class="k">false</span>; <span class="c">// the test sets this</span>
    <span class="k">public</span> <span class="t">double</span> lastVolts = <span class="n">0.0</span>; <span class="c">// the test reads this</span>

    <span class="k">@Override</span>
    <span class="k">public</span> <span class="k">void</span> <span class="me">updateInputs</span>(<span class="t">IntakeInputs</span> inputs)
    {
        inputs.hasPiece = pieceInside;
    }

    <span class="k">@Override</span>
    <span class="k">public</span> <span class="k">void</span> <span class="me">setVoltage</span>(<span class="t">double</span> volts)
    {
        lastVolts = volts;
    }
}</code></pre>''',
        "speak": "The fake lives in the test folder, because only tests use it. It has two public fields: one the test sets, is a piece inside, and one the test reads, what voltage the subsystem asked for. Its updateInputs copies the first field in. Its setVoltage records the voltage.",
    },
    {
        "screen": '''<h2 class="scr-h2">The Tests</h2>
<pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertEquals;

<span class="k">import</span> org.junit.jupiter.api.<span class="t">BeforeEach</span>;
<span class="k">import</span> org.junit.jupiter.api.<span class="t">Test</span>;

<span class="k">class</span> <span class="t">IntakeTest</span>
{
    <span class="k">private</span> <span class="k">static</span> <span class="k">final</span> <span class="t">double</span> DELTA = <span class="n">1e-9</span>;

    <span class="k">private</span> <span class="t">IntakeIOFake</span> io;
    <span class="k">private</span> <span class="t">Intake</span> intake;

    <span class="k">@BeforeEach</span>
    <span class="k">void</span> <span class="me">setUp</span>()
    {
        io = <span class="k">new</span> <span class="t">IntakeIOFake</span>();
        intake = <span class="k">new</span> <span class="t">Intake</span>(io);
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">staysOffUntilStarted</span>()
    {
        intake.<span class="me">periodic</span>();
        <span class="me">assertEquals</span>(<span class="n">0.0</span>, io.lastVolts, DELTA);
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">runsWhenStartedAndEmpty</span>()
    {
        intake.<span class="me">start</span>();
        intake.<span class="me">periodic</span>();
        <span class="me">assertEquals</span>(<span class="n">8.0</span>, io.lastVolts, DELTA);
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">stopsWhenPieceDetected</span>()
    {
        intake.<span class="me">start</span>();
        intake.<span class="me">periodic</span>();
        io.pieceInside = <span class="k">true</span>;
        intake.<span class="me">periodic</span>();
        <span class="me">assertEquals</span>(<span class="n">0.0</span>, io.lastVolts, DELTA);
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">stopsWhenAskedToStop</span>()
    {
        intake.<span class="me">start</span>();
        intake.<span class="me">periodic</span>();
        intake.<span class="me">stop</span>();
        intake.<span class="me">periodic</span>();
        <span class="me">assertEquals</span>(<span class="n">0.0</span>, io.lastVolts, DELTA);
    }
}</code></pre>''',
        "speak": "Now the tests. Each one builds a fresh fake and a fresh intake in BeforeEach, plays the part of the robot, and checks what the intake asked the hardware to do. It stays off until started. It runs when started and empty. It stops when a piece is detected. And it stops when asked to stop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading stopsWhenPieceDetected</h2><ul>
      <li><span class="num">1</span><span>The driver starts the intake</span></li>
      <li><span class="num">2</span><span>One loop passes: the rollers run</span></li>
      <li><span class="num">3</span><span>A game piece arrives: io.pieceInside = true</span></li>
      <li><span class="num">4</span><span>The next loop passes: the rollers must be off</span></li>
      <li><span class="num">5</span><span>No robot, no sensor, no WPILib classes, and it runs in milliseconds</span></li>
    </ul></div>''',
        "speak": "Read stops When Piece Detected as a story. The driver starts the intake. One loop passes, and the rollers run. A game piece arrives. The next loop passes, and the rollers must be off. A real robot would need a game piece and a working sensor to check this. The test needs neither, and runs in milliseconds. It's plain Java, with no W P I lib classes involved at all.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Approach 2: WPILib's Simulation</h2><ul>
      <li><span class="num">1</span><span>Some subsystems create WPILib hardware objects directly, with no IO layer</span></li>
      <li><span class="num">2</span><span>Simulation objects attach to the same simulated port as the real object</span></li>
      <li><span class="num">3</span><span>The test can read or set what the hardware would see</span></li>
      <li><span class="num">4</span><span>WPILib's example: an intake with a piston and a motor</span></li>
      <li><span class="num">5</span><span>Rule to test: the motor must not run if the intake is not deployed</span></li>
    </ul></div>''',
        "speak": "Sometimes a subsystem creates W P I lib hardware objects directly, with no I O layer. W P I lib's documentation tests such a subsystem with simulation objects. These are stand-ins that attach to the same simulated port as the real object, and let the test read or set what the hardware would see. Its example is an intake with a piston and a motor. The rule worth testing is that the motor must not run if the intake isn't deployed.",
    },
    {
        "screen": '''<h2 class="scr-h2">WPILib's Intake Test</h2>
<pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertEquals;

<span class="k">import</span> org.junit.jupiter.api.<span class="t">AfterEach</span>;
<span class="k">import</span> org.junit.jupiter.api.<span class="t">BeforeEach</span>;
<span class="k">import</span> org.junit.jupiter.api.<span class="t">Test</span>;
<span class="k">import</span> org.wpilib.hardware.hal.HAL;
<span class="k">import</span> org.wpilib.simulation.<span class="t">PWMMotorControllerSim</span>;

<span class="k">class</span> <span class="t">IntakeTest</span>
{
    <span class="k">static</span> <span class="k">final</span> <span class="t">double</span> DELTA = <span class="n">1e-2</span>; <span class="c">// acceptable deviation range</span>
    <span class="t">Intake</span> intake;
    <span class="t">PWMMotorControllerSim</span> simMotor;

    <span class="k">@BeforeEach</span> <span class="c">// this method will run before each test</span>
    <span class="k">void</span> <span class="me">setup</span>()
    {
        <span class="k">assert</span> HAL.<span class="me">initialize</span>(); <span class="c">// initialize the HAL, crash if failed</span>
        intake = <span class="k">new</span> <span class="t">Intake</span>(); <span class="c">// create our intake</span>
        simMotor = <span class="k">new</span> <span class="t">PWMMotorControllerSim</span>(<span class="t">IntakeConstants</span>.MOTOR_PORT); <span class="c">// create our simulation PWM motor controller</span>
    }

    <span class="k">@AfterEach</span> <span class="c">// this method will run after each test</span>
    <span class="k">void</span> <span class="me">shutdown</span>() <span class="k">throws</span> <span class="t">Exception</span>
    {
        intake.<span class="me">close</span>(); <span class="c">// destroy our intake object</span>
    }

    <span class="k">@Test</span> <span class="c">// marks this method as a test</span>
    <span class="k">void</span> <span class="me">worksWhenOpen</span>()
    {
        intake.<span class="me">deploy</span>();
        intake.<span class="me">activate</span>(<span class="n">0.5</span>);
        <span class="me">assertEquals</span>(<span class="n">0.5</span>, simMotor.<span class="me">getThrottle</span>(), DELTA);
    }
}</code></pre>''',
        "speak": "Here's the heart of its test, trimmed to one test. Before each test, it initializes the hardware layer, creates the intake, and creates a simulated motor controller on the same port. After each test, it closes the intake. The test deploys the intake, activates the motor at half power, and checks that the simulated motor reports about the same.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Is New in Approach 2</h2><ul>
      <li><span class="num">1</span><span>HAL.initialize() starts WPILib's hardware layer in simulation</span></li>
      <li><span class="num">2</span><span>Sim objects, like PWMMotorControllerSim, watch the port the subsystem uses</span></li>
      <li><span class="num">3</span><span>simMotor.getThrottle() reads what the subsystem told the motor controller</span></li>
      <li><span class="num">4</span><span>Hardware holds its port: close() in @AfterEach gives each test a clean slate</span></li>
      <li><span class="num">5</span><span>Vendor libraries may not support closing: check the vendor's documentation</span></li>
    </ul></div>''',
        "speak": "What's new compared with Approach 1? HAL initialize starts W P I lib's hardware layer in simulation, so hardware objects can be created on a laptop. Sim objects watch the same port the subsystem uses, so get Throttle reads what the subsystem told the motor to do. And hardware objects hold on to their port, so the subsystem closes each one, and AfterEach calls close. Without it, the second test fails, because the port is still taken.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Choosing an Approach</h2><ul>
      <li><span class="num">1</span><span>Approach 2 is slower to write and needs simulation working on your laptop</span></li>
      <li><span class="num">2</span><span>It also exercises the real hardware-facing code</span></li>
      <li><span class="num">3</span><span>Use Approach 1 for the subsystem's decisions</span></li>
      <li><span class="num">4</span><span>Keep Approach 2 for the few places that need it</span></li>
    </ul></div>''',
        "speak": "Tests like this also run in simulation on your desktop. They're slower to write than Approach 1, and they need W P I lib's simulation to work on your laptop. In return, they exercise the real hardware-facing code too. A good team uses Approach 1 for the subsystem's decisions, and keeps Approach 2 for the few places that need it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What to Test and What to Skip</h2><ul>
      <li><span class="num">1</span><span>Test the code you wrote that can be wrong</span></li>
      <li><span class="num">2</span><span>Do test: math and conversions, state machines, guard conditions, the order of a sequence</span></li>
      <li><span class="num">3</span><span>Do not test: WPILib or vendor code, plain getters and setters, physics</span></li>
      <li><span class="num">4</span><span>Aim for confidence, not a coverage number</span></li>
    </ul></div>''',
        "speak": "You can't test everything, so test the code that you wrote and that can be wrong. Do test your math and unit conversions, your state machines, your guard conditions, and the order of a sequence of steps. Don't test W P I lib's or a vendor's own code, getters and setters that do nothing else, or physics, because a test can't tell you whether the arm is strong enough. Aim for confidence, not a coverage number.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Tests on Every Pull Request</h2><ul>
      <li><span class="num">1</span><span>GitHub can run your tests automatically on every pull request</span></li>
      <li><span class="num">2</span><span>Green check when they pass, red X when they fail</span></li>
      <li><span class="num">3</span><span>A protected branch can require the check before a merge</span></li>
      <li><span class="num">4</span><span>Setting it up is a job for the team's mentors</span></li>
      <li><span class="num">5</span><span>Until then: run Test Robot Code before you push</span></li>
    </ul></div>''',
        "speak": "Tests are most useful when they run without anyone remembering. GitHub can run a project's tests every time someone opens or updates a pull request, and show a green check or a red X. A protected branch can require that check before a merge, so a change that breaks a test can't be merged. Setting that up is a job for the team's mentors. Until it exists, run Test Robot Code before you push, and don't open a pull request while a test is failing.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Nobody calls periodic() in a test: call it yourself</span></li>
      <li><span class="num">2</span><span>Putting logic in the fake</span></li>
      <li><span class="num">3</span><span>Testing the fake instead of the subsystem</span></li>
      <li><span class="num">4</span><span>Not closing simulated hardware between tests</span></li>
      <li><span class="num">5</span><span>Chasing coverage on getters</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Outside a running robot nobody calls periodic, so your test must. Keep the fake simple: it only remembers and returns, because logic in a fake can have its own bugs. Never assert on a value you just assigned to the fake. Go through the subsystem's own method. Close simulated hardware in AfterEach. Pass the I O in through the constructor, so you can avoid the simulation approach. And don't chase coverage on getters.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A subsystem with an IO layer can be tested in plain Java with a fake IO</span></li>
      <li><span class="num">2</span><span>Call periodic() yourself in a test</span></li>
      <li><span class="num">3</span><span>WPILib's approach: HAL.initialize(), sim objects, close() in @AfterEach</span></li>
      <li><span class="num">4</span><span>Test your logic, guards, and sequences; skip library code, getters, physics</span></li>
      <li><span class="num">5</span><span>Tests can run automatically on every pull request</span></li>
    </ul></div>''',
        "speak": "Key takeaways. A subsystem with an I O layer can be tested in plain Java, with a fake I O. Call periodic yourself, since no robot loop is running. W P I lib's own approach uses simulation: initialize the hardware layer, use sim objects on the same ports, and close in AfterEach. Test your own logic, guards, and sequences, and skip library code, getters, and physics. And a team can run tests automatically on every pull request.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add the intake classes and IntakeTest; all four pass</span></li>
      <li><span class="num">2</span><span>Break the code: remove the ! from !inputs.hasPiece</span></li>
      <li><span class="num">3</span><span>Add doesNotRunWhenPieceAlreadyInside</span></li>
      <li><span class="num">4</span><span>Change RUN_VOLTS to 6.0 and make the code and test agree</span></li>
      <li><span class="num">5</span><span>Compare with WPILib's UnitTesting example project</span></li>
    </ul></div>''',
        "speak": "The lesson page has steps to try on your own laptop. Add the intake classes, the fake, and the tests, and run all four. Break the code on purpose and read the failures. Add a test for a piece already inside. Change the run voltage, and decide whether the new number or the test is right. Then create WPILib's Unit Testing example project in a throwaway folder and compare its intake test with the excerpt.",
    },
]
