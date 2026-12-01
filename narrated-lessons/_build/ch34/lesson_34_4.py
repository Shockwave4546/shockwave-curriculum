BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 34 &middot; Vendor Units &amp; Conversions</div>
      <h1>RPM to Linear Velocity, and Units in Vendor Code</h1>
      <p class="scr-sub">Convert once, at the hardware boundary.</p>
    </div>''',
        "speak": "Lesson 34.3 converted a distance. This lesson converts a speed, and then deals with the reason the chapter exists: motor controller vendors do not agree with each other, or with WPILib, about which unit a number is in. The answer is the same idea as in the architecture lessons. Convert once, at the hardware boundary, so the rest of the robot code only ever sees clean units.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">From Motor RPM to Wheel Speed</h2><ul>
      <li><span class="num">1</span><span>Divide the motor speed by the gear ratio: wheel speed</span></li>
      <li><span class="num">2</span><span>Turn it into rotations per second</span></li>
      <li><span class="num">3</span><span>Multiply by the circumference</span></li>
    </ul></div>''',
        "speak": "A Spark Max reports how fast its motor shaft turns in rotations per minute. The robot's drive code wants meters per second. There are three steps, matching lesson 34.3. One, undo the gearbox, by dividing the motor's speed by the gear ratio. Two, turn it into rotations per second. Three, multiply by the circumference. With measures, steps one and two are one div and one in.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Motor Speed to Top Speed</div>
    <pre class="code"><code><span class="t">double</span> gearRatio = <span class="n">10.48</span>;
<span class="t">Distance</span> wheelDiameter = <span class="t">Inches</span>.<span class="me">of</span>(<span class="n">6.0</span>);

<span class="t">AngularVelocity</span> motorSpeed = <span class="t">RPM</span>.<span class="me">of</span>(<span class="n">5676.0</span>);
<span class="t">AngularVelocity</span> wheelSpeed = motorSpeed.<span class="me">div</span>(gearRatio);

<span class="t">Distance</span> circumference = wheelDiameter.<span class="me">times</span>(<span class="t">Math</span>.<span class="t">PI</span>);
<span class="t">LinearVelocity</span> topSpeed = <span class="t">MetersPerSecond</span>.<span class="me">of</span>(circumference.<span class="me">in</span>(<span class="t">Meters</span>) * wheelSpeed.<span class="me">in</span>(<span class="t">RotationsPerSecond</span>));

<span class="t">System</span>.out.<span class="me">println</span>(topSpeed.<span class="me">toLongString</span>());
<span class="t">System</span>.out.<span class="me">println</span>(topSpeed.<span class="me">in</span>(<span class="t">FeetPerSecond</span>));</code></pre>
    <pre class="code"><code>4.321800281537231 Meter per Second
14.1791347819463</code></pre>''',
        "speak": "Fifty-six seventy-six R P M is the free speed, with no load, of a NEO motor. Through a ten point four eight to one gearbox on six inch wheels, that is about four point three two meters per second, or fourteen point two feet per second. That is the robot's theoretical top speed. The real one is lower, because a motor under load spins slower than its free speed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where the Minutes Go</h2><ul>
      <li><span class="num">1</span><span>wheelSpeed.in(RotationsPerSecond) is 9.0267...</span></li>
      <li><span class="num">2</span><span>That in(...) turns minutes into seconds</span></li>
      <li><span class="num">3</span><span>By hand it is: divide by 60</span></li>
    </ul></div>''',
        "speak": "Wheel speed in Rotations Per Second is about nine point zero two six seven. That in call is where the minutes become seconds, and the library does it for you. By hand it is divide by sixty, and the next section is about what happens when you forget it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The 60 That Everybody Forgets</div>
    <pre class="code"><code><span class="t">double</span> wrong = circumference.<span class="me">in</span>(<span class="t">Meters</span>) * <span class="n">5676.0</span> / gearRatio;</code></pre>''',
        "speak": "If you do the same arithmetic with plain doubles, the word minute disappears. This is two hundred fifty-nine point three, labeled meters per second, but nothing in it ever divided by sixty. It is a robot that would go sixty times as fast as its motors can. R P M times meters is meters per minute, not meters per second. Let R P M dot of and in Rotations Per Second do the sixty for you.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Vendors Disagree</h2><ul>
      <li><span class="num">1</span><span>CTRE Phoenix 6: rotations, and rotations per second</span></li>
      <li><span class="num">2</span><span>REVLib: rotations, and RPM</span></li>
      <li><span class="num">3</span><span>WPILib math: meters, radians, meters per second, radians per second</span></li>
      <li><span class="num">4</span><span>Numbers are as of the 2026 season: check the 2027 docs</span></li>
    </ul></div>''',
        "speak": "Every motor controller vendor picked its own units. These describe the libraries as of the twenty twenty-six season, so check each vendor's documentation for the release you install. C T R E Phoenix six, used with Talon F X, Kraken and CANcoder, reports rotations and rotations per second. Rev lib, for Spark Max and Spark Flex, reports rotations and R P M. WPILib math wants meters, radians, and per second versions of both.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading a Motor: CTRE</div>
    <pre class="code"><code><span class="c">// CTRE Phoenix 6</span>
<span class="t">TalonFX</span> motor = <span class="k">new</span> <span class="t">TalonFX</span>(<span class="n">1</span>);
<span class="t">double</span> motorRotations = motor.<span class="me">getPosition</span>().<span class="me">getValueAsDouble</span>();
<span class="t">double</span> motorRps = motor.<span class="me">getVelocity</span>().<span class="me">getValueAsDouble</span>();</code></pre>''',
        "speak": "One robot can have three families of units meeting in a single method, exactly the mix-up the units library was made to stop. Here is reading a motor with Phoenix six. This code is shown as text only, since the vendor libraries are not part of our code checker. Get position gives rotations, and get velocity gives rotations per second.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading a Motor: REVLib</div>
    <pre class="code"><code><span class="c">// REVLib</span>
<span class="t">SparkMax</span> motor = <span class="k">new</span> <span class="t">SparkMax</span>(<span class="n">2</span>, <span class="t">MotorType</span>.kBrushless);
<span class="t">RelativeEncoder</span> encoder = motor.<span class="me">getEncoder</span>();
<span class="t">double</span> motorRotations = encoder.<span class="me">getPosition</span>();
<span class="t">double</span> motorRpm = encoder.<span class="me">getVelocity</span>();</code></pre>''',
        "speak": "And the same with Rev lib. Get position is rotations, but get velocity is R P M.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Conversion Inside the Controller</h2><ul>
      <li><span class="num">1</span><span>Phoenix 6: SensorToMechanismRatio</span></li>
      <li><span class="num">2</span><span>REVLib: positionConversionFactor and velocityConversionFactor</span></li>
      <li><span class="num">3</span><span>Convenient, but easy to lose track of</span></li>
      <li><span class="num">4</span><span>Convert in one place only, never twice</span></li>
    </ul></div>''',
        "speak": "Both vendors can also apply the gear ratio inside the motor controller, through a setting in the configuration. Phoenix six calls it sensor to mechanism ratio. Rev lib has position conversion factor and velocity conversion factor. It is convenient, but it moves part of the conversion into a configuration that is easy to lose track of. Write down where the conversion happens, and do it in one place only. Converting twice is a classic way to be off by exactly the gear ratio.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Subsystem IO Boundary</h2><ul>
      <li><span class="num">1</span><span>Chapter 20: a subsystem talks to an IO interface, never to hardware</span></li>
      <li><span class="num">2</span><span>The vendor library lives only inside the real IO class</span></li>
      <li><span class="num">3</span><span>That class converts to SI units before filling the inputs</span></li>
      <li><span class="num">4</span><span>Subsystems and commands never see a vendor unit</span></li>
    </ul></div>''',
        "speak": "Chapter twenty taught the I O layer. A subsystem talks to an interface and never to hardware directly, and an Inputs object carries the numbers. That layer is also the right home for unit conversion. The vendor library, with its rotations and R P M, lives only inside the real I O class. That class converts what it reads into S I units before putting it into the inputs. The subsystem and its commands never see a vendor unit.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Inputs Object</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">FlywheelInputs</span>
{
    <span class="k">public</span> <span class="t">double</span> velocityRadPerSec;
}</code></pre>''',
        "speak": "The inputs hold a plain double with the unit in the field name. Velocity radians per second. As public fields, the way chapter twenty does.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The IO Interface</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">interface</span> <span class="t">FlywheelIO</span>
{
    <span class="t">void</span> <span class="me">updateInputs</span>(<span class="t">FlywheelInputs</span> inputs);
    <span class="t">void</span> <span class="me">setVoltage</span>(<span class="t">double</span> volts);
}</code></pre>''',
        "speak": "The interface has two methods. Update inputs fills in the inputs object, and set voltage drives the motor.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Real Implementation</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">FlywheelIOSparkMax</span> <span class="k">implements</span> <span class="t">FlywheelIO</span>
{
    <span class="k">private</span> <span class="k">static</span> <span class="k">final</span> <span class="t">double</span> GEAR_RATIO = <span class="n">1.5</span>;

    <span class="k">private</span> <span class="k">final</span> <span class="t">SparkMax</span> motor = <span class="k">new</span> <span class="t">SparkMax</span>(<span class="n">2</span>, <span class="t">MotorType</span>.kBrushless);
    <span class="k">private</span> <span class="k">final</span> <span class="t">RelativeEncoder</span> encoder = motor.<span class="me">getEncoder</span>();

    @<span class="t">Override</span>
    <span class="k">public</span> <span class="t">void</span> <span class="me">updateInputs</span>(<span class="t">FlywheelInputs</span> inputs)
    {
        <span class="t">double</span> motorRpm = encoder.<span class="me">getVelocity</span>();
        inputs.velocityRadPerSec = <span class="t">RPM</span>.<span class="me">of</span>(motorRpm).<span class="me">div</span>(GEAR_RATIO).<span class="me">in</span>(<span class="t">RadiansPerSecond</span>);
    }

    @<span class="t">Override</span>
    <span class="k">public</span> <span class="t">void</span> <span class="me">setVoltage</span>(<span class="t">double</span> volts)
    {
        motor.<span class="me">setVoltage</span>(volts);
    }
}</code></pre>''',
        "speak": "The real implementation converts once, as it fills in the inputs. Gear ratio is a constant in this class. The motor turns one point five times for each turn of the flywheel. Update inputs reads the motor's R P M, wraps it in an R P M measure, divides by the gear ratio, and asks for radians per second. That is the only place the conversion happens.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The TalonFX Version</div>
    <pre class="code"><code>inputs.velocityRadPerSec = <span class="t">RotationsPerSecond</span>.<span class="me">of</span>(motor.<span class="me">getVelocity</span>().<span class="me">getValueAsDouble</span>()).<span class="me">div</span>(GEAR_RATIO).<span class="me">in</span>(<span class="t">RadiansPerSecond</span>);</code></pre>''',
        "speak": "A Talon F X version of the same class would differ in one line, because its velocity comes in rotations per second. So it wraps the reading in Rotations Per Second instead.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Everything Above Sees Clean Units</h2><ul>
      <li><span class="num">1</span><span>Above the IO class: only velocityRadPerSec</span></li>
      <li><span class="num">2</span><span>Switch motor brands: only the IO class changes</span></li>
      <li><span class="num">3</span><span>Simulation IO fills the same field from a physics model</span></li>
      <li><span class="num">4</span><span>A unit test fills it with a made-up number</span></li>
    </ul></div>''',
        "speak": "Everything above this class sees velocity radians per second and nothing else. If the team switches motor brands, only the I O class changes. A simulation I O class fills the same field from a physics model, and a unit test from lesson 32.4 fills it with a made-up number and never touches a motor. The conversion is plain arithmetic, so it is easy to test on its own. The unit in the field name keeps the plain number honest.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Forgetting the 60.</li>
      <li><span class="check">!</span>Assuming all vendors use the same units.</li>
      <li><span class="check">!</span>Converting the gear ratio twice.</li>
      <li><span class="check">!</span>Forgetting that the number is a motor value.</li>
      <li><span class="check">!</span>Letting vendor units leak.</li>
      <li><span class="check">!</span>Treating theoretical top speed as real.</li>
    </ul></div>''',
        "speak": "Six pitfalls. Forgetting the sixty. Assuming all vendors use the same units. Phoenix six reports rotations per second and Rev lib reports R P M. Converting the gear ratio twice. Forgetting that a raw reading is the motor shaft, not the wheel. Letting vendor units leak, by passing the raw velocity to a command or controller. And treating the theoretical top speed as real, when a loaded motor is slower.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Motor RPM to wheel speed: divide by ratio, minutes to seconds, times circumference.</li>
      <li><span class="check">&#10003;</span>RPM.of and in(RotationsPerSecond) handle the 60.</li>
      <li><span class="check">&#10003;</span>Phoenix 6 reports rotations per second; REVLib reports RPM; WPILib wants SI.</li>
      <li><span class="check">&#10003;</span>Convert at the hardware boundary: the real IO class writes SI units.</li>
      <li><span class="check">&#10003;</span>Subsystems and commands see only clean units.</li>
    </ul></div>''',
        "speak": "To recap. Motor R P M to wheel speed: divide by the gear ratio, turn minutes into seconds, then multiply by the circumference. R P M dot of and in Rotations Per Second handle the sixty. Phoenix six reports rotations per second, Rev lib reports R P M, and WPILib math wants meters and radians. Convert at the hardware boundary, where the real I O class writes S I units into the inputs. Then subsystems and commands stay vendor-agnostic, simulation-ready and easy to test.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Divide RPM.of(5676.0) by 10.48, print in(RPM)</span></li>
      <li><span class="num">2</span><span>Print the same speed in RotationsPerSecond</span></li>
      <li><span class="num">3</span><span>Compute top speed in meters per second and feet per second</span></li>
      <li><span class="num">4</span><span>Make the missing-60 mistake: about 259.3</span></li>
      <li><span class="num">5</span><span>Convert 94.6 rotations per second like a TalonFX IO class</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. In the same scratch file, you convert a motor's R P M to wheel speed, see the same speed per second, compute the top speed in two units, write the missing sixty mistake on purpose, and convert a Talon F X style reading the way an I O class would. That completes chapter thirty-four. Next up, chapter thirty-five: Timers.",
    },
]
