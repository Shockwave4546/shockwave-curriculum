BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 41 &middot; Hardware Fundamentals</div>
      <h1>Device IDs and a Healthy Bus</h1>
      <p class="scr-sub">Every device needs a unique address, and the bus needs room to breathe.</p>
    </div>''',
        "speak": "A wire is only half of a can network. The other half is that every message has an address, and the address is made of the device I D you set on each device. Lesson 41.2 covers how addresses work, how to set them, and how to tell whether the bus is healthy or struggling.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>How a device is addressed</span></li>
      <li><span class="num">2</span><span>Setting IDs</span></li>
      <li><span class="num">3</span><span>Symptoms of a bad ID</span></li>
      <li><span class="num">4</span><span>Bus utilization</span></li>
      <li><span class="num">5</span><span>Status frames</span></li>
      <li><span class="num">6</span><span>What a sick bus looks like</span></li>
    </ul></div>''',
        "speak": "The plan. How a device is addressed. How to set I Ds. The symptoms of a bad I D. Bus utilization, which is how busy the wire is. Status frames, the messages devices send on a schedule. And what a sick bus looks like.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How a Device Is Addressed</h2><ul>
      <li><span class="num">1</span><span>Device type: motor controller, gyro, power distribution...</span></li>
      <li><span class="num">2</span><span>Manufacturer: REV and CTRE each have a number</span></li>
      <li><span class="num">3</span><span>Kind of message</span></li>
      <li><span class="num">4</span><span>Device number: 6 bits wide, 0 to 63</span></li>
    </ul></div>''',
        "speak": "First's can specification builds each message's address from several fields. A device type, such as motor controller, gyro, or power distribution module. A manufacturer, since rev and C T R E each have their own number. The kind of message. And a device number that is six bits wide, so it runs from zero to sixty three.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When Two Devices Conflict</h2><ul>
      <li><span class="num">1</span><span>Conflict only when everything matches</span></li>
      <li><span class="num">2</span><span>Same manufacturer, same device type, same number, same bus</span></li>
      <li><span class="num">3</span><span>SPARK ID 3 and Pigeon 2 ID 3: no collision</span></li>
      <li><span class="num">4</span><span>Two SPARKs with ID 3 on one bus: collision</span></li>
      <li><span class="num">5</span><span>Most teams give every device a different number: a good habit, not a requirement</span></li>
    </ul></div>''',
        "speak": "The practical rule. Two devices conflict only when everything matches: same manufacturer, same device type, same device number, on the same bus. A rev spark with I D three and a Pigeon two with I D three do not collide, because one is a motor controller and the other is a gyro. Two sparks with I D three on the same bus do collide. Most teams give every device a different number anyway. It is a good habit, not a requirement.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">New Devices Ship With ID 0</h2><ul>
      <li><span class="num">1</span><span>REV's table: SPARK default CAN ID is 0</span></li>
      <li><span class="num">2</span><span>CTRE devices default to 0 too</span></li>
      <li><span class="num">3</span><span>A box of new SPARKs all answer to the same name</span></li>
      <li><span class="num">4</span><span>The REV PDH defaults to ID 1</span></li>
      <li><span class="num">5</span><span>PowerDistribution assumes 1 when you give no number</span></li>
    </ul></div>''',
        "speak": "New devices ship with I D zero. Rev's parameter table lists the spark's default can I D as zero, and C T R E says its devices default to zero as well. So a box of new sparks all answer to the same name until you change them. The rev P D H has its own default, I D one, which the Power Distribution class assumes when you do not give a number.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Setting IDs: The Tools</h2><ul>
      <li><span class="num">1</span><span>SPARK MAX / SPARK Flex: REV Hardware Client 2, USB-C</span></li>
      <li><span class="num">2</span><span>REV PDH: REV Hardware Client 2, USB-C; it also shows sticky faults</span></li>
      <li><span class="num">3</span><span>Pigeon 2: Phoenix Tuner X, Devices page</span></li>
      <li><span class="num">4</span><span>One device at a time, then label it with its ID</span></li>
    </ul></div>''',
        "speak": "Set I Ds one device at a time, on the bench or with only that device connected, then label the device. For a spark max or spark flex, use the rev Hardware Client two, connected by U S B C, and change its can I D. The rev P D H uses the same tool, and it also shows sticky faults. For the Pigeon two, use Phoenix Tuner X, on the Devices page.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Details From the Vendors</h2><ul>
      <li><span class="num">1</span><span>REVLib 2026 or newer: use REV Hardware Client 2, not the first one</span></li>
      <li><span class="num">2</span><span>The first one is end-of-life; devices need firmware 26.x or newer for version 2</span></li>
      <li><span class="num">3</span><span>Neither tool runs on Linux: use a Windows or Mac laptop</span></li>
      <li><span class="num">4</span><span>SPARK Flex CAN lockout: once on the CAN bus, USB is locked out until you disconnect it and power-cycle it</span></li>
    </ul></div>''',
        "speak": "Three details. Rev says anyone using rev ION products with rev lib twenty twenty six or newer must use Hardware Client two, and calls the first one end of life. Devices need firmware twenty six or newer for version two, so use version two for the sparks too.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Details From the Vendors</h2><ul>
      <li><span class="num">1</span><span>REVLib 2026 or newer: use REV Hardware Client 2, not the first one</span></li>
      <li><span class="num">2</span><span>The first one is end-of-life; devices need firmware 26.x or newer for version 2</span></li>
      <li><span class="num">3</span><span>Neither tool runs on Linux: use a Windows or Mac laptop</span></li>
      <li><span class="num">4</span><span>SPARK Flex CAN lockout: once on the CAN bus, USB is locked out until you disconnect it and power-cycle it</span></li>
    </ul></div>''',
        "speak": "Neither tool runs on Linux, so if your laptop runs Linux, ask a mentor for a Windows or Mac laptop. And a spark flex has a can lockout: once it has been on the can bus, U S B is locked out until you disconnect it and power cycle it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Keep Every ID in One Place</div>
    <pre class="code"><code>import org.wpilib.hardware.bus.CANPort;

public final class Constants
{
    public static final CANPort CAN_BUS = CANPort.CAN_S0;

    // Example IDs. Your team's real list lives on the wiring sheet.
    public static final int ELEVATOR_LEADER_ID = 10;
    public static final int ELEVATOR_FOLLOWER_ID = 11;
    public static final int PIGEON_ID = 20;
}</code></pre>''',
        "speak": "Never type a bare number at a call site. Keep every I D in one place, so the wiring sheet and the code cannot disagree. Here the Constants class holds the can bus, then an elevator leader I D of ten, an elevator follower I D of eleven, and a Pigeon I D of twenty. The comment says these are examples. Your team's real list lives on the wiring sheet.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Symptoms of a Bad ID</h2><ul>
      <li><span class="num">1</span><span>Duplicate ID: a red card in Phoenix Tuner X; REVLibError.kDuplicateCANId</span></li>
      <li><span class="num">2</span><span>Two motors react to one command, or a device appears and disappears</span></li>
      <li><span class="num">3</span><span>Unset ID: several new devices at ID 0 fight over one name</span></li>
      <li><span class="num">4</span><span>Mismatch: code says ID 10, device is ID 12, and it never answers</span></li>
    </ul></div>''',
        "speak": "Symptoms of a bad I D. A duplicate: Phoenix Tuner X shows a red device card when two devices of the same model share an I D, and rev lib has an error code for it. In practice you see two motors reacting to one command, or a device that appears and disappears.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Symptoms of a Bad ID</h2><ul>
      <li><span class="num">1</span><span>Duplicate ID: a red card in Phoenix Tuner X; REVLibError.kDuplicateCANId</span></li>
      <li><span class="num">2</span><span>Two motors react to one command, or a device appears and disappears</span></li>
      <li><span class="num">3</span><span>Unset ID: several new devices at ID 0 fight over one name</span></li>
      <li><span class="num">4</span><span>Mismatch: code says ID 10, device is ID 12, and it never answers</span></li>
    </ul></div>''',
        "speak": "An unset I D: several new devices sit at zero and fight over one name. And a mismatch: the code says I D ten, the device is I D twelve, so it never answers, and nothing in the code looks wrong.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The One-Device Method</h2><ul>
      <li><span class="num">1</span><span>Connect the controller to ONE device only</span></li>
      <li><span class="num">2</span><span>Find it, change its ID, label it</span></li>
      <li><span class="num">3</span><span>Repeat for each device</span></li>
      <li><span class="num">4</span><span>Only then put the whole chain back together</span></li>
    </ul></div>''',
        "speak": "The C T R E troubleshooting guide has a method that works for rev devices too. Connect the computer to one device only. Find it, change its I D, label it, and repeat. Do the same for each device before you put the whole chain back together.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Bus Utilization</h2><ul>
      <li><span class="num">1</span><span>Every device sends status messages on a schedule</span></li>
      <li><span class="num">2</span><span>Each message takes a slice of the bus's time</span></li>
      <li><span class="num">3</span><span>Utilization: the percentage of time the bus is busy</span></li>
      <li><span class="num">4</span><span>Too busy: delayed or dropped messages, laggy control, stale sensors</span></li>
      <li><span class="num">5</span><span>Your code can read it (next screens)</span></li>
    </ul></div>''',
        "speak": "Every device on the bus sends status messages on a schedule, and every message takes a slice of the bus's time. Bus utilization is the percentage of that time the bus is busy. A bus that is too busy delays or drops messages, which shows up as laggy control and stale sensor readings. The Driver Station has no tab that shows it, but your code can read it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading Utilization in Code</div>
    <pre class="code"><code>import org.wpilib.hardware.hal.can.CANStatus;
import org.wpilib.system.RobotController;

CANStatus status = RobotController.getCANStatus(Constants.CAN_BUS);
System.out.println("CAN utilization: " + status.percentBusUtilization + " percent");
System.out.println("Bus-off count: " + status.busOffCount);</code></pre>''',
        "speak": "W P I lib twenty twenty seven lets your code read it too. Ask the Robot Controller for the can status of your bus. The status object has a percent bus utilization field, and a bus off count. Print them, and you have numbers to watch.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How High Is Too High?</h2><ul>
      <li><span class="num">1</span><span>CTRE: above about 90 percent, behavior becomes unpredictable</span></li>
      <li><span class="num">2</span><span>Team 6328's deck: start investigating at 80 percent</span></li>
      <li><span class="num">3</span><span>A sensible working rule</span></li>
      <li><span class="num">4</span><span>Ask your mentor for your team's own limit</span></li>
    </ul></div>''',
        "speak": "What number is too high? C T R E warns that above about ninety percent the behavior becomes unpredictable. Team sixty three twenty eight's deck treats eighty percent as the point to start investigating, and that is a sensible working rule. Ask your mentor for your team's own limit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Status Frames: Default Periods</h2><ul>
      <li><span class="num">1</span><span>Output, bus voltage, current, temperature, limit switches: 10 ms</span></li>
      <li><span class="num">2</span><span>Faults and warnings: 250 ms</span></li>
      <li><span class="num">3</span><span>Primary encoder position and velocity: 20 ms</span></li>
      <li><span class="num">4</span><span>Absolute encoder position and velocity: 20 ms</span></li>
      <li><span class="num">5</span><span>Closed-loop setpoint, at-setpoint, slot: 20 ms</span></li>
      <li><span class="num">6</span><span>MAXMotion setpoint position and velocity: 100 ms</span></li>
    </ul></div>''',
        "speak": "The messages a device sends are grouped into status frames, each with its own period. These are the spark defaults from the rev lib source. Applied output, bus voltage, output current, temperature and limit switches: ten milliseconds. Faults and warnings: two hundred fifty. Primary and absolute encoder data: twenty. Closed loop setpoint data: twenty. And max motion setpoint data: one hundred milliseconds.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Paying for Data You Use</h2><ul>
      <li><span class="num">1</span><span>Shorter period: fresher data, more traffic</span></li>
      <li><span class="num">2</span><span>Nothing reads encoder velocity? You do not need it every 20 ms</span></li>
      <li><span class="num">3</span><span>A closed loop on a position may want it faster</span></li>
      <li><span class="num">4</span><span>Config slows down data you do not need</span></li>
    </ul></div>''',
        "speak": "A shorter period means fresher data and more traffic. If nothing in your code reads the encoder velocity, you do not need it every twenty milliseconds. If a closed loop depends on a position, you may want it faster. Next is how a config sets these periods.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Setting Signal Periods</div>
    <pre class="code"><code>import com.revrobotics.spark.config.SparkMaxConfig;

SparkMaxConfig config = new SparkMaxConfig();
config.signals
    .primaryEncoderPositionPeriodMs(20)
    .primaryEncoderVelocityPeriodMs(20)
    .outputCurrentPeriodMs(20);</code></pre>''',
        "speak": "In a spark max config, the signals section sets the period of each signal, in milliseconds. This example sets the primary encoder position and velocity, and the output current, to twenty milliseconds each.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Cautions, and the Pigeon 2</h2><ul>
      <li><span class="num">1</span><span>Different periods in one frame: the smallest period is used</span></li>
      <li><span class="num">2</span><span>A leader SPARK: no very long period on applied output; the follower uses it</span></li>
      <li><span class="num">3</span><span>Pigeon 2: yaw defaults to 100 Hz</span></li>
      <li><span class="num">4</span><span>pigeon.optimizeBusUtilization() slows or stops signals you did not ask for</span></li>
      <li><span class="num">5</span><span>Lesson 42.4 shows the Pigeon 2</span></li>
    </ul></div>''',
        "speak": "Two cautions from rev lib's documentation. If several signals in the same status frame are given different periods in one config, the smallest period is used. And a spark that is a leader for a follower should not get a very long period on its applied output frame, because the follower uses it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Cautions, and the Pigeon 2</h2><ul>
      <li><span class="num">1</span><span>Different periods in one frame: the smallest period is used</span></li>
      <li><span class="num">2</span><span>A leader SPARK: no very long period on applied output; the follower uses it</span></li>
      <li><span class="num">3</span><span>Pigeon 2: yaw defaults to 100 Hz</span></li>
      <li><span class="num">4</span><span>pigeon.optimizeBusUtilization() slows or stops signals you did not ask for</span></li>
      <li><span class="num">5</span><span>Lesson 42.4 shows the Pigeon 2</span></li>
    </ul></div>''',
        "speak": "Phoenix six does the same for the Pigeon two: its yaw defaults to one hundred hertz, and optimize bus utilization slows every signal you have not asked for. Lesson 42.4 shows the Pigeon two.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Sick Bus Looks Like</h2><ul>
      <li><span class="num">1</span><span>Devices blink or vanish in the Hardware Client or Tuner X, then return</span></li>
      <li><span class="num">2</span><span>SPARK MAX CAN fault blink; Pigeon 2 blinking alternating red</span></li>
      <li><span class="num">3</span><span>Laggy joystick response, late sensor values</span></li>
      <li><span class="num">4</span><span>Devices that disappear together: a connection between them and the controller</span></li>
      <li><span class="num">5</span><span>Go back to Lesson 41.1: tug, colors, termination</span></li>
    </ul></div>''',
        "speak": "What a sick bus looks like. Devices that blink or vanish in the Hardware Client or Tuner X, then come back. A spark max showing its can fault blink, or a Pigeon two blinking alternating red because it has no valid can. Laggy joystick response. And devices that disappear together. Go back to Lesson 41.1: tug test the connectors, check the colors, measure the termination. Most software problems during bring up turn out to be wiring.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Leaving a new device at ID 0</span></li>
      <li><span class="num">2</span><span>Duplicating an ID within one device type on one bus</span></li>
      <li><span class="num">3</span><span>Typing a bare number at a call site</span></li>
      <li><span class="num">4</span><span>Setting IDs with the whole chain connected</span></li>
      <li><span class="num">5</span><span>Using the first REV Hardware Client with REVLib 2026 or newer</span></li>
      <li><span class="num">6</span><span>Cranking every status period to the minimum</span></li>
    </ul></div>''',
        "speak": "The pitfalls. Leaving a new device at I D zero. Duplicating an I D within the same device type on one bus. Typing a bare number at a call site, so one wrong digit means a device that never responds. Setting I Ds with the whole chain connected. Using the first rev Hardware Client with rev lib twenty twenty six or newer. And cranking every status period to the minimum, since faster data costs bus time.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Address = manufacturer + device type + number 0 to 63 (and the bus)</span></li>
      <li><span class="num">2</span><span>New devices default to ID 0; the PDH defaults to ID 1</span></li>
      <li><span class="num">3</span><span>Set IDs with Hardware Client 2 and Tuner X, one device at a time; keep them in Constants</span></li>
      <li><span class="num">4</span><span>RobotController.getCANStatus(bus).percentBusUtilization reads utilization</span></li>
      <li><span class="num">5</span><span>Status frames have per-signal periods in config.signals</span></li>
      <li><span class="num">6</span><span>A sick bus: vanishing devices, laggy control, fault lights. Usually wiring</span></li>
    </ul></div>''',
        "speak": "Key takeaways. An address combines manufacturer, device type and a number from zero to sixty three, and two devices conflict only when all of those and the bus match.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Address = manufacturer + device type + number 0 to 63 (and the bus)</span></li>
      <li><span class="num">2</span><span>New devices default to ID 0; the PDH defaults to ID 1</span></li>
      <li><span class="num">3</span><span>Set IDs with Hardware Client 2 and Tuner X, one device at a time; keep them in Constants</span></li>
      <li><span class="num">4</span><span>RobotController.getCANStatus(bus).percentBusUtilization reads utilization</span></li>
      <li><span class="num">5</span><span>Status frames have per-signal periods in config.signals</span></li>
      <li><span class="num">6</span><span>A sick bus: vanishing devices, laggy control, fault lights. Usually wiring</span></li>
    </ul></div>''',
        "speak": "New devices default to I D zero, the P D H to one, so set every I D before the bus is assembled, one at a time, and keep them in Constants. Utilization is readable in code. Status frames have per signal periods, and faster data costs bus time. And a sick bus is usually a wiring problem.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Match one SPARK's wiring-sheet ID, its label, and Hardware Client 2</span></li>
      <li><span class="num">2</span><span>Add an ID constant to Constants.java; do not commit it</span></li>
      <li><span class="num">3</span><span>Find the Pigeon 2 in Tuner X, with a mentor</span></li>
      <li><span class="num">4</span><span>Put the CANStatus lines in the simulation constructor</span></li>
      <li><span class="num">5</span><span>Ask how many devices share each bus</span></li>
    </ul></div>''',
        "speak": "Your turn. The lesson page has a checklist to do on the practice robot or a bench, with a mentor. Check that one spark's wiring sheet I D, its label, and what the Hardware Client shows all match. Add an I D constant to Constants dot java without committing it. Find the Pigeon two in Tuner X. And ask a mentor how many devices share each can bus on Shockwave's robot.",
    },
]
