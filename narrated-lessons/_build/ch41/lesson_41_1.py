BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 41 &middot; Hardware Fundamentals</div>
      <h1>The CAN Bus</h1>
      <p class="scr-sub">The wire that every line of robot code ends up on.</p>
    </div>''',
        "speak": "Chapter 40 gave the robot a way to speak up about problems. This chapter is about the hardware those problems come from. Every line of code you write next ends up as messages on a wire. Lesson 41.1 is about that wire, the can bus: what it is, how it is wired, and what happens to the whole robot when it is wired badly.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>What CAN is</span></li>
      <li><span class="num">2</span><span>Wiring: colors, daisy chain and termination</span></li>
      <li><span class="num">3</span><span>What is on Shockwave's bus</span></li>
      <li><span class="num">4</span><span>More than one bus</span></li>
      <li><span class="num">5</span><span>When the bus breaks</span></li>
    </ul></div>''',
        "speak": "Here is the plan. What can is, and why robots use it. How to wire it: the colors, the daisy chain, and the terminators. What sits on Shockwave's bus. Why the system core has more than one bus. And what happens when the bus breaks.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What CAN Is</h2><ul>
      <li><span class="num">1</span><span>Controller Area Network: a two-wire network</span></li>
      <li><span class="num">2</span><span>Every device hears every message</span></li>
      <li><span class="num">3</span><span>Each message carries an address</span></li>
      <li><span class="num">4</span><span>The controller sends commands; devices send status back</span></li>
    </ul></div>''',
        "speak": "Can stands for Controller Area Network. It is a two wire network where every device on the wire hears every message. Each message carries an address, and a device acts only on messages addressed to it. The robot controller sends commands, like run this motor at thirty percent, and the devices send status back: position, current, temperature.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why CAN Instead of PWM</h2><ul>
      <li><span class="num">1</span><span>Devices are daisy-chained: much shorter wire runs</span></li>
      <li><span class="num">2</span><span>Much more data: a motor controller can report its current</span></li>
      <li><span class="num">3</span><span>Closed-loop control can run on the motor controller itself</span></li>
      <li><span class="num">4</span><span>Bidirectional: the devices talk back</span></li>
    </ul></div>''',
        "speak": "W P I lib's guide lists what can gives you compared with the older P W M signal wires. Devices are daisy chained from one to the next, so the wire runs are much shorter. A can connection carries much more data, so a motor controller can report its current, or run a closed loop on the motor itself. And can is bidirectional. The devices talk back.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Price of Sharing</h2><ul>
      <li><span class="num">1</span><span>Everything shares one pair of wires</span></li>
      <li><span class="num">2</span><span>Messages take turns on the same bus</span></li>
      <li><span class="num">3</span><span>A break affects every device past the break</span></li>
      <li><span class="num">4</span><span>Everything acting strange at once? Suspect the bus before your code</span></li>
    </ul></div>''',
        "speak": "The price is that everything shares one pair of wires. A message from the Pigeon two and a message to a spark take turns on the same bus. A break in the bus affects every device past the break. So when everything on the robot is acting strange at once, suspect the bus before you suspect your code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Wire Colors</h2><ul>
      <li><span class="num">1</span><span>Yellow is CAN High (CANH)</span></li>
      <li><span class="num">2</span><span>Green is CAN Low (CANL)</span></li>
      <li><span class="num">3</span><span>The pair stays twisted right up to the connector</span></li>
      <li><span class="num">4</span><span>Yellow to yellow, green to green at every connection</span></li>
      <li><span class="num">5</span><span>Mixing them up is a common bring-up failure</span></li>
    </ul></div>''',
        "speak": "Can is wired with a yellow wire and a green wire. Yellow is can high. Green is can low. The pair is twisted together in the cable, and you keep it twisted right up to the connector. At every connection, yellow goes to yellow and green goes to green. In the C T R E documentation's words, mixing them up is a common failure point during hardware bring-up.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Daisy Chain</h2><ul>
      <li><span class="num">1</span><span>The bus starts at the robot controller</span></li>
      <li><span class="num">2</span><span>It goes into and out of each device in turn</span></li>
      <li><span class="num">3</span><span>It ends at the power distribution device</span></li>
      <li><span class="num">4</span><span>No long side branches (stubs)</span></li>
    </ul></div>''',
        "speak": "W P I lib recommends a daisy chain. The bus starts at the robot controller, goes into and out of each device in turn, and ends at the power distribution device. A device on a long side branch, called a stub, is not part of that recommendation. Here is what one chain looks like.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">One Chain, Two Ends</div>
    <pre class="code"><code>Controller ---- SPARK ---- SPARK ---- Pigeon 2 ---- PDH
  (end 1)    yellow to yellow, green to green      (end 2, TERM switch ON)</code></pre>''',
        "speak": "Controller, then spark, spark, Pigeon two, and finally the P D H. Yellow to yellow, green to green, all the way along. Those are the two ends of the chain, and the end at the P D H has its term switch on. That switch matters, and the next beat explains why.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Termination</h2><ul>
      <li><span class="num">1</span><span>A 120 ohm resistor at each end of the bus</span></li>
      <li><span class="num">2</span><span>The REV PDH has a TERM switch next to its CAN terminals: set it ON</span></li>
      <li><span class="num">3</span><span>2027 pages do not say how the Systemcore terminates its end</span></li>
      <li><span class="num">4</span><span>Do not assume. Measure.</span></li>
    </ul></div>''',
        "speak": "The bus must be terminated with a one hundred twenty ohm resistor at each end. W P I lib's older guide says the roborio and the power distribution panel have these built in. The rev P D H has a switch labeled term, next to its can terminals, which the wiring guide says to set to on. The twenty twenty seven pages we captured do not say how the system core terminates its end, so do not assume. Measure.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Measuring the Bus</h2><ul>
      <li><span class="num">1</span><span>Robot powered OFF</span></li>
      <li><span class="num">2</span><span>Multimeter across the yellow and green wires</span></li>
      <li><span class="num">3</span><span>Two 120 ohm resistors in parallel: about 60 ohms</span></li>
      <li><span class="num">4</span><span>About 120 ohms: only one terminator is in the circuit</span></li>
      <li><span class="num">5</span><span>Check both ends are connected, and the PDH switch or jumper</span></li>
    </ul></div>''',
        "speak": "Here is the test. With the robot powered off, put a multimeter across the yellow and green wires. Two one hundred twenty ohm resistors in parallel read about sixty ohms. If you read about one hundred twenty, only one terminator is in the circuit. Check that both ends of the chain are really connected, and that the P D H switch or jumper is in the right position.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Connectors Cause Most Faults</h2><ul>
      <li><span class="num">1</span><span>Tug-test each crimped wire, one at a time</span></li>
      <li><span class="num">2</span><span>A bad crimp is the most common cause of an intermittent connection</span></li>
      <li><span class="num">3</span><span>Use the retaining clip on the connectors REV ships</span></li>
    </ul></div>''',
        "speak": "Connectors cause most real can faults. The C T R E troubleshooting guide says to tug test each crimped wire, one at a time, because a bad crimp is the most common cause of an intermittent connection. W P I lib adds: use the retaining clip on the connectors that rev ships with its controllers.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Is on Shockwave's Bus</h2><ul>
      <li><span class="num">1</span><span>SPARK MAX / SPARK Flex (REV): drives a NEO or NEO Vortex. Classes: SparkMax, SparkFlex</span></li>
      <li><span class="num">2</span><span>Power Distribution Hub, PDH (REV): battery power, current and voltage. Class: PowerDistribution</span></li>
      <li><span class="num">3</span><span>Pigeon 2 (CTRE): gyro, which way the robot faces. Class: Pigeon2</span></li>
    </ul></div>''',
        "speak": "Three kinds of device are on Shockwave's bus. The rev spark max and spark flex drive a knee-oh or knee-oh Vortex motor, and use the Spark Max and Spark Flex classes. The rev P D H distributes battery power and reports current and voltage, through the Power Distribution class. And the C T R E Pigeon two is the gyro that reports which way the robot faces.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Rest of the Chain</h2><ul>
      <li><span class="num">1</span><span>The controller is a Limelight Systemcore, at the other end</span></li>
      <li><span class="num">2</span><span>Other teams add TalonFX motors, CANcoders, a CANivore, the CTRE PDP</span></li>
      <li><span class="num">3</span><span>Shockwave does not use them, so this course does not teach them</span></li>
      <li><span class="num">4</span><span>Your mentor's wiring sheet lists the real devices and their order</span></li>
    </ul></div>''',
        "speak": "The controller itself, a Limelight system core, is on the other end of the chain. Other teams also put Talon F X motors, can coders, a can ivore or the C T R E P D P on their bus. Shockwave does not use them, so this course does not teach them. Your mentor's wiring sheet lists the actual devices and where each one sits in the chain.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Than One Bus</h2><ul>
      <li><span class="num">1</span><span>The roboRIO had one CAN bus; the Systemcore has several</span></li>
      <li><span class="num">2</span><span>WPILib 2027 names them with the CANPort enum</span></li>
      <li><span class="num">3</span><span>CAN_S0 through CAN_S4: the Systemcore's buses</span></li>
      <li><span class="num">4</span><span>CAN_D0 to CAN_D19 are for Motioncore: not covered here</span></li>
      <li><span class="num">5</span><span>Each bus: its own chain, two terminators, its own traffic</span></li>
    </ul></div>''',
        "speak": "The roborio had one can bus. The system core has several, and W P I lib twenty twenty seven names them with an enum called can port. Can S zero through can S four are the system core's buses. The D ports are for Motioncore, which this course does not cover.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Than One Bus</h2><ul>
      <li><span class="num">1</span><span>The roboRIO had one CAN bus; the Systemcore has several</span></li>
      <li><span class="num">2</span><span>WPILib 2027 names them with the CANPort enum</span></li>
      <li><span class="num">3</span><span>CAN_S0 through CAN_S4: the Systemcore's buses</span></li>
      <li><span class="num">4</span><span>CAN_D0 to CAN_D19 are for Motioncore: not covered here</span></li>
      <li><span class="num">5</span><span>Each bus: its own chain, two terminators, its own traffic</span></li>
    </ul></div>''',
        "speak": "Each bus is a separate wire with its own chain, its own two terminators, and its own traffic. In W P I lib twenty twenty-seven, the device classes take a can port, and you will pass the bus to the spark max constructor in Lesson 42.2.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Name the Bus Once</div>
    <pre class="code"><code>import org.wpilib.hardware.bus.CANPort;

public final class Constants
{
    // The Systemcore CAN bus the devices are wired to.
    // This value is an example; the robot's wiring decides which bus is real.
    public static final CANPort CAN_BUS = CANPort.CAN_S0;
}</code></pre>''',
        "speak": "Put the bus in your constants so it is written down once. A Constants class with one public static final can port, set to can S zero. The comment is honest: this value is an example, and the robot's wiring decides which bus is real.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When the Bus Breaks</h2><ul>
      <li><span class="num">1</span><span>The controller sends a heartbeat every 20 milliseconds, including enabled or not</span></li>
      <li><span class="num">2</span><span>No heartbeat for 100 milliseconds: devices act as if disabled</span></li>
      <li><span class="num">3</span><span>A CAN break is a safe failure: motors stop</span></li>
      <li><span class="num">4</span><span>A loose connector takes out everything past it</span></li>
      <li><span class="num">5</span><span>Three devices vanish together? Check the connector between them and the controller</span></li>
    </ul></div>''',
        "speak": "The controller sends a heartbeat on the can bus every twenty milliseconds, including whether the robot is enabled. If a hundred milliseconds pass without one, devices should act as if the robot is disabled. So a can break is a safe failure: motors stop rather than run away. It is still a failed match. And a loose connector takes out everything past it. If three devices vanish together, look for the connector between them and the controller.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Wiring a star, or long stubs</span></li>
      <li><span class="num">2</span><span>Mixing up yellow and green</span></li>
      <li><span class="num">3</span><span>Assuming the termination is fine</span></li>
      <li><span class="num">4</span><span>Skipping the tug test</span></li>
      <li><span class="num">5</span><span>Treating every glitch as a code bug</span></li>
      <li><span class="num">6</span><span>Forgetting there is more than one bus</span></li>
    </ul></div>''',
        "speak": "The pitfalls. Wiring the bus as a star, or with long stubs. Mixing up yellow and green. Assuming the termination is fine, when you could measure. Skipping the tug test. Treating every glitch as a code bug, when several devices misbehaving together points to wiring. And forgetting that there is more than one bus.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Yellow is CANH, green is CANL; every device hears every message</span></li>
      <li><span class="num">2</span><span>One daisy chain, controller to power distribution, 120 ohm terminator at each end</span></li>
      <li><span class="num">3</span><span>Robot off: about 60 ohms across CANH and CANL</span></li>
      <li><span class="num">4</span><span>Shockwave's bus: REV SPARKs, the REV PDH, the CTRE Pigeon 2</span></li>
      <li><span class="num">5</span><span>The Systemcore has several buses; the code names the bus with a CANPort</span></li>
      <li><span class="num">6</span><span>A broken bus stops the motors; a loose connector takes out everything past it</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Can is a shared two wire network, yellow can high, green can low. Wire one daisy chain with a terminator at each end, and measure about sixty ohms with the robot off. Shockwave's bus carries rev sparks, the rev P D H and the Pigeon two. The system core has several buses, and the code names the one it uses. A broken bus stops the motors, and a loose connector takes out everything past it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Power OFF, with a mentor</span></li>
      <li><span class="num">2</span><span>Follow the CAN cable device by device to the PDH</span></li>
      <li><span class="num">3</span><span>Check colors at two connectors</span></li>
      <li><span class="num">4</span><span>Find the TERM switch; measure about 60 ohms</span></li>
      <li><span class="num">5</span><span>Type CANPort. in a scratch file and look at the suggestions</span></li>
    </ul></div>''',
        "speak": "Time to try it on your own. The lesson page has a checklist, to do with a mentor, with the power off. Follow the can cable from the system core to the P D H, writing down each device. Check the wire colors at two connectors. Find the term switch, and measure the bus with a multimeter. And type can port, dot, in a scratch file to see the bus names.",
    },
]
