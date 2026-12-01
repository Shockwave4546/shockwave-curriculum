BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 41 &middot; Hardware Fundamentals</div>
      <h1>The Bring-Up Checklist and Respecting the Physics</h1>
      <p class="scr-sub">Getting a mechanism moving safely, one check at a time.</p>
    </div>''',
        "speak": "Software on a laptop fails politely: it prints an error, and you fix it. Hardware fails by bending a shaft, burning a motor or hitting a student. Bring up is the process of taking a mechanism that has never moved and getting it moving safely, one check at a time. Lesson 41.6 puts Lessons 41.1 to 41.5 into an order you can follow every time.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The rule behind the order</span></li>
      <li><span class="num">2</span><span>The checklist</span></li>
      <li><span class="num">3</span><span>Configure before you enable</span></li>
      <li><span class="num">4</span><span>The first movement</span></li>
      <li><span class="num">5</span><span>Check the sensor against the motor</span></li>
      <li><span class="num">6</span><span>Respecting the physics</span></li>
    </ul></div>''',
        "speak": "The plan. The rule behind the order. The eight step checklist. Configuring before you enable. The first movement. Checking the sensor against the motor. And respecting the physics.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Rule Behind the Order</h2><ul>
      <li><span class="num">1</span><span>Each step checks the thing the NEXT step depends on</span></li>
      <li><span class="num">2</span><span>Closed loop trusts its encoder</span></li>
      <li><span class="num">3</span><span>The encoder is useful only if the motor moves as expected</span></li>
      <li><span class="num">4</span><span>The motor moves only if the device is on the bus with the right ID</span></li>
      <li><span class="num">5</span><span>None of it is safe until wiring and power are right</span></li>
      <li><span class="num">6</span><span>Skip ahead, and an early mistake looks like a tuning problem</span></li>
    </ul></div>''',
        "speak": "Each step checks the thing the next step depends on. A closed loop controller trusts its encoder. The encoder is only useful if the motor moves the way it expects. The motor only moves if the device is on the bus with the right I D. And none of that is safe until the wiring and power are right. If you skip ahead, a mistake in an early step shows up late, as something that looks like a tuning problem, and may break a mechanism.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checklist, Steps 1 to 4</h2><ul>
      <li><span class="num">1</span><span>1. Inspect: mechanism free, robot on blocks, battery good, polarity right, breakers seated, connectors tugged (41.1, 41.5)</span></li>
      <li><span class="num">2</span><span>2. Power up electronics: controller boots, PDH shows the right voltage, no warning lights (41.5)</span></li>
      <li><span class="num">3</span><span>3. Bus and IDs: about 60 ohms with power off, every device appears, unique labeled IDs, current firmware (41.1, 41.2)</span></li>
      <li><span class="num">4</span><span>4. Configure: motor type, idle mode, inversion, current limits BEFORE first enable; soft limits (41.5, 42.2)</span></li>
    </ul></div>''',
        "speak": "The checklist, steps one to four. One, inspect: the mechanism is free to move, the robot is on blocks, the battery is good, polarity is right, every breaker is seated, every can and power connector is tugged. Two, power up the electronics: the controller boots, the P D H shows the right voltage, no unexpected warning lights.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checklist, Steps 1 to 4</h2><ul>
      <li><span class="num">1</span><span>1. Inspect: mechanism free, robot on blocks, battery good, polarity right, breakers seated, connectors tugged (41.1, 41.5)</span></li>
      <li><span class="num">2</span><span>2. Power up electronics: controller boots, PDH shows the right voltage, no warning lights (41.5)</span></li>
      <li><span class="num">3</span><span>3. Bus and IDs: about 60 ohms with power off, every device appears, unique labeled IDs, current firmware (41.1, 41.2)</span></li>
      <li><span class="num">4</span><span>4. Configure: motor type, idle mode, inversion, current limits BEFORE first enable; soft limits (41.5, 42.2)</span></li>
    </ul></div>''',
        "speak": "Three, bus and I Ds: about sixty ohms with power off, every device appears, each I D unique and labeled, firmware current. Four, configure: motor type, idle mode, inversion, current limits before the first enable, and soft limits.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checklist, Steps 5 to 8</h2><ul>
      <li><span class="num">1</span><span>5. First movement: one mechanism, open loop, low output, someone ready to stop it, direction checked</span></li>
      <li><span class="num">2</span><span>6. Sensors: move by hand; check the encoder's direction, units and zero (41.3, 41.4)</span></li>
      <li><span class="num">3</span><span>7. Closed loop: small gains, an output range limit, small steps, a hand on the stop (42.3)</span></li>
      <li><span class="num">4</span><span>8. Write it down: constants, offsets, limits and the date, reviewed by a mentor in a pull request (29.4)</span></li>
    </ul></div>''',
        "speak": "Steps five to eight. Five, first movement: one mechanism at a time, open loop, a low output, someone ready to stop it, direction checked against the convention. Six, sensors: move the mechanism by hand and check the encoder's direction, units and zero. Seven, closed loop: small gains, an output range limit, small steps, and a hand on the stop. Eight, write it down: constants, offsets, limits and the date, reviewed by a mentor in a pull request.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Configure Before You Enable</h2><ul>
      <li><span class="num">1</span><span>The first time the code touches the hardware</span></li>
      <li><span class="num">2</span><span>Motor type is a safety setting</span></li>
      <li><span class="num">3</span><span>Brushed mode with a brushless motor: permanent damage</span></li>
      <li><span class="num">4</span><span>In REVLib the motor type is a constructor argument, so you choose it on purpose</span></li>
      <li><span class="num">5</span><span>Wrong class for the controller (SparkMax for a SPARK Flex): a Driver Station warning, some functions may not work</span></li>
    </ul></div>''',
        "speak": "The configuration step is where the code first touches the hardware. Two warnings from rev. Motor type is a safety setting: operating in brushed mode with a brushless motor connected will permanently damage the motor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Configure Before You Enable</h2><ul>
      <li><span class="num">1</span><span>The first time the code touches the hardware</span></li>
      <li><span class="num">2</span><span>Motor type is a safety setting</span></li>
      <li><span class="num">3</span><span>Brushed mode with a brushless motor: permanent damage</span></li>
      <li><span class="num">4</span><span>In REVLib the motor type is a constructor argument, so you choose it on purpose</span></li>
      <li><span class="num">5</span><span>Wrong class for the controller (SparkMax for a SPARK Flex): a Driver Station warning, some functions may not work</span></li>
    </ul></div>''',
        "speak": "In rev lib the motor type is a constructor argument, so that you choose it on purpose. And rev lib warns in the Driver Station if you use the wrong class for the controller, a spark max object for a spark flex, or the reverse, and some functions may not work.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Conservative First Configuration</div>
    <pre class="code"><code>SparkMaxConfig config = new SparkMaxConfig();
config.idleMode(IdleMode.kBrake);
config.inverted(false);
config.smartCurrentLimit(20);
config.secondaryCurrentLimit(40);
config.closedLoop.outputRange(-0.2, 0.2);
config.softLimit
    .forwardSoftLimit(Constants.ARM_MAX_ROTATIONS)
    .forwardSoftLimitEnabled(true)
    .reverseSoftLimit(Constants.ARM_MIN_ROTATIONS)
    .reverseSoftLimitEnabled(true);</code></pre>''',
        "speak": "A conservative first configuration. Brake idle mode. Not inverted. Smart current limit twenty, secondary limit forty. A closed loop output range of minus point two to plus point two. And soft limits on both ends, set from your arm's minimum and maximum rotations, each enabled.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Soft Limits, and Running Without Your Code</h2><ul>
      <li><span class="num">1</span><span>A soft limit stops the motor past a position you choose</span></li>
      <li><span class="num">2</span><span>Measured by the selected feedback sensor</span></li>
      <li><span class="num">3</span><span>Only as good as the encoder: check the zero first (Lesson 41.4)</span></li>
      <li><span class="num">4</span><span>Raise limits and output range once the mechanism has proven itself</span></li>
      <li><span class="num">5</span><span>Hardware Client and Tuner X can run a device without your code</span></li>
      <li><span class="num">6</span><span>A SPARK that runs from the Hardware Client over USB: motor, controller and wiring are fine</span></li>
      <li><span class="num">7</span><span>SPARK Flex CAN lockout (Lesson 41.2)</span></li>
    </ul></div>''',
        "speak": "A soft limit stops the motor from driving past a position that you choose, measured by the selected feedback sensor. It is only as good as the encoder behind it, so check the zero first. Raise the limits and the output range once the mechanism has proven itself.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Soft Limits, and Running Without Your Code</h2><ul>
      <li><span class="num">1</span><span>A soft limit stops the motor past a position you choose</span></li>
      <li><span class="num">2</span><span>Measured by the selected feedback sensor</span></li>
      <li><span class="num">3</span><span>Only as good as the encoder: check the zero first (Lesson 41.4)</span></li>
      <li><span class="num">4</span><span>Raise limits and output range once the mechanism has proven itself</span></li>
      <li><span class="num">5</span><span>Hardware Client and Tuner X can run a device without your code</span></li>
      <li><span class="num">6</span><span>A SPARK that runs from the Hardware Client over USB: motor, controller and wiring are fine</span></li>
      <li><span class="num">7</span><span>SPARK Flex CAN lockout (Lesson 41.2)</span></li>
    </ul></div>''',
        "speak": "The rev Hardware Client and Phoenix Tuner X can run a device without your code, which separates a code problem from a wiring or mechanical problem. If a spark runs from the Hardware Client over U S B, the motor, controller and wiring work, and the problem is in the code or the control wiring. Remember the spark flex's can lockout from Lesson 41.2.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The First Movement</h2><ul>
      <li><span class="num">1</span><span>An experiment with a stop button</span></li>
      <li><span class="num">2</span><span>1. Robot on blocks, or the mechanism free so it cannot hit anything</span></li>
      <li><span class="num">3</span><span>2. Announce you are enabling; keep clear; know where the emergency stop is (Lesson 31.4): Spacebar on the Driver Station, the team station button on the field</span></li>
      <li><span class="num">4</span><span>3. Enable in Utility mode (2027's name for Test); command a small output, like 5 percent</span></li>
    </ul></div>''',
        "speak": "Treat the first movement as an experiment with a stop button. One: put the robot on blocks, so the wheels are off the ground, or free the mechanism so it cannot hit anything. Two: announce that you are enabling, and keep everyone clear.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The First Movement</h2><ul>
      <li><span class="num">1</span><span>An experiment with a stop button</span></li>
      <li><span class="num">2</span><span>1. Robot on blocks, or the mechanism free so it cannot hit anything</span></li>
      <li><span class="num">3</span><span>2. Announce you are enabling; keep clear; know where the emergency stop is (Lesson 31.4): Spacebar on the Driver Station, the team station button on the field</span></li>
      <li><span class="num">4</span><span>3. Enable in Utility mode (2027's name for Test); command a small output, like 5 percent</span></li>
    </ul></div>''',
        "speak": "Know where the emergency stop is, from Lesson 31.4: on the Driver Station it is the Spacebar, and on the field it is the team station's button. Three: enable in a mode meant for testing, such as the Driver Station's Utility mode, the twenty twenty seven name for what was Test, and command a small output such as five percent.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Watch the Mechanism, Not the Screen</h2><ul>
      <li><span class="num">1</span><span>4. It should move in the positive direction your code expects</span></li>
      <li><span class="num">2</span><span>WPILib convention (Lesson 33.1): forward is +X, counter-clockwise is positive</span></li>
      <li><span class="num">3</span><span>Define positive for each mechanism once: arm up, elevator up, intake in</span></li>
      <li><span class="num">4</span><span>5. Anything unexpected: emergency stop, not a polite disable</span></li>
    </ul></div>''',
        "speak": "Four: watch the mechanism, not the screen. It should move in the positive direction your code expects. Use W P I lib's convention from Lesson 33.1, forward is positive X, counter clockwise is positive, and define positive for each mechanism once: arm up, elevator up, intake in. Five: if anything moves unexpectedly, hit the emergency stop, not a polite disable.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Check the Sensor Against the Motor</h2><ul>
      <li><span class="num">1</span><span>Positive output should make the encoder's position INCREASE</span></li>
      <li><span class="num">2</span><span>Counting the other way: closed loop becomes positive feedback</span></li>
      <li><span class="num">3</span><span>The controller pushes, sees the wrong direction, pushes harder</span></li>
      <li><span class="num">4</span><span>Fix: the encoder's inversion or the motor's inversion, chosen once and written down</span></li>
    </ul></div>''',
        "speak": "With the mechanism moving, check that the encoder agrees with it. A positive output should make the encoder's position increase. If it counts the other way, closed loop control becomes positive feedback: the controller pushes the mechanism, sees the position go the wrong way, and pushes harder. The fix is the encoder's inversion or the motor's inversion, chosen once and written down.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Check the Units</h2><ul>
      <li><span class="num">1</span><span>Turn the mechanism by hand through one full output rotation</span></li>
      <li><span class="num">2</span><span>Does the reading change by about what you expect?</span></li>
      <li><span class="num">3</span><span>REVLib 2027 reports motor rotations: a 25:1 gearbox gives 25 motor rotations per output turn</span></li>
      <li><span class="num">4</span><span>Pigeon 2: turn counter-clockwise and see yaw increase</span></li>
    </ul></div>''',
        "speak": "Also check the units. Turn the mechanism by hand through one full output rotation and see whether the reading changes by about the number you expect. With rev lib twenty twenty seven the spark reports motor rotations, so a twenty five to one gearbox gives twenty five motor rotations per output turn. The same applies to the Pigeon two: turn the robot counter clockwise and see yaw increase.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading a SPARK's Faults</div>
    <pre class="code"><code>SparkBase.Faults faults = spark.getFaults().get();
boolean canFault = faults.can;
boolean sensorFault = faults.sensor;
boolean anyActiveFault = spark.hasActiveFault().get();</code></pre>''',
        "speak": "A spark also tells you when it is unhappy. These calls read its fault state: the faults object, with its can and sensor flags, and any active fault. Get faults returns a signal, from Lesson 42.4, and get takes its latest value. A sensor fault on a brushless knee-oh can mean the encoder cable is unplugged or damaged.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Respecting the Physics</h2><ul>
      <li><span class="num">1</span><span>A robot is heavy; mechanisms store energy. An arm can fall when power is lost; a spring-loaded mechanism can fire</span></li>
      <li><span class="num">2</span><span>Never put a hand or object in a mechanism's path while the robot has power</span></li>
      <li><span class="num">3</span><span>Do not trust a brake: it slows a motor, it does not hold a heavy load forever</span></li>
      <li><span class="num">4</span><span>Software bugs reboot. Hardware bugs smoke</span></li>
      <li><span class="num">5</span><span>Write down what you changed: what, when, why</span></li>
    </ul></div>''',
        "speak": "Respecting the physics. A robot is heavy and its mechanisms store energy. An arm can fall when it loses power, and a spring loaded mechanism can fire. Never put a hand or an object in a mechanism's path while the robot has power. Do not trust a brake: brake mode slows a motor down but does not hold a heavy load forever, so secure a mechanism mechanically before you work on it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Isolate, and Write It Down</h2><ul>
      <li><span class="num">1</span><span>Software bugs reboot. Hardware bugs smoke</span></li>
      <li><span class="num">2</span><span>Isolate: run the device from its vendor tool, or with the mechanism unloaded</span></li>
      <li><span class="num">3</span><span>The next student inherits your wiring and configuration</span></li>
      <li><span class="num">4</span><span>A note on the constants (what, when, why) saves hours</span></li>
    </ul></div>''',
        "speak": "Software bugs reboot. Hardware bugs smoke. The only way to be sure which one you have is to isolate: run the device from its vendor tool, or with the mechanism unloaded. And write down what you changed. The next student to touch the mechanism will inherit your wiring and your configuration, and a note on the constants, saying what, when and why, saves hours.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Enabling with default limits</span></li>
      <li><span class="num">2</span><span>Testing on a robot that can drive off the table</span></li>
      <li><span class="num">3</span><span>Starting closed loop with the encoder pointing the wrong way</span></li>
      <li><span class="num">4</span><span>Wrong motor type, or wrong class for the controller</span></li>
      <li><span class="num">5</span><span>Calling a runaway mechanism a tuning problem</span></li>
      <li><span class="num">6</span><span>Skipping the written record</span></li>
    </ul></div>''',
        "speak": "The pitfalls. Enabling with default limits. Testing on a robot that can drive off the table. Starting closed loop with the encoder pointing the wrong way, so the controller pushes away from its target. Using the wrong motor type or the wrong class for the controller. Calling a runaway mechanism a tuning problem, when you should go back to direction, units and zero before touching gains. And skipping the written record.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Fixed order: inspect, power, bus and IDs, configure, first movement, sensors, closed loop, record</span></li>
      <li><span class="num">2</span><span>Set motor type, limits, idle mode, inversion and soft limits before the first enable</span></li>
      <li><span class="num">3</span><span>First movement: open loop, small output, robot on blocks, a person at the emergency stop</span></li>
      <li><span class="num">4</span><span>Check encoder direction and units before closed loop</span></li>
      <li><span class="num">5</span><span>Isolate with the Hardware Client or Tuner X</span></li>
      <li><span class="num">6</span><span>Write down offsets, limits and dates; a mentor reviews the pull request</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Bring up goes in a fixed order, because each step checks what the next depends on. Set the motor type, current limits, idle mode, inversion and soft limits before the first enable. The first movement is open loop at a small output, with the robot on blocks and a person at the emergency stop. Check encoder direction and units before any closed loop. Isolate problems with the vendor tools. And write down offsets, limits and dates, with a mentor reviewing the pull request.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>With a mentor, on a bench or on blocks. Do not enable anything without a mentor present</span></li>
      <li><span class="num">2</span><span>Audit a brought-up mechanism: one line per step</span></li>
      <li><span class="num">3</span><span>Find its current limits; compare with the PDH channel's breaker</span></li>
      <li><span class="num">4</span><span>Find where the positive direction is written down; if not, add a comment in a pull request</span></li>
      <li><span class="num">5</span><span>Mark both travel ends with tape; ask about soft limits</span></li>
      <li><span class="num">6</span><span>Find the emergency stop on the laptop and the field</span></li>
    </ul></div>''',
        "speak": "Your turn. The lesson page has a checklist, to do with a mentor, on a bench or on blocks. Do not enable anything yourself without a mentor present. Walk through the eight steps as an audit of a mechanism the team has already brought up, writing one line per step. Compare its current limit with the breaker rating. Find where its positive direction is written down. Mark the travel ends with tape. And find the emergency stop on the driver laptop and on the field.",
    },
]
