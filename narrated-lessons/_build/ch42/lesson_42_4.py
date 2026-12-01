BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 42 &middot; Vendor Libraries: REV SPARK</div>
      <h1>Reading Sensor Data and the Pigeon 2</h1>
      <p class="scr-sub">Reading back what the devices know, and checking them without code.</p>
    </div>''',
        "speak": "Commanding a motor is half of a vendor library's job. The other half is reading back what the devices know: where the mechanism is, how fast it is going, how much current it is using, and which way the robot faces. Both vendor libraries wrap what they read in a type that carries more than a number. Lesson forty-two point four shows rev lib's signal and phoenix six's status signal, how to turn raw readings into the units from chapter thirty-four, and how to check devices with the vendors' tools.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>REVLib reads come back as Signals</span></li>
      <li><span class="num">2</span><span>What you can read from a SPARK</span></li>
      <li><span class="num">3</span><span>Raw readings to units</span></li>
      <li><span class="num">4</span><span>The Pigeon 2 and status signals</span></li>
      <li><span class="num">5</span><span>Checking devices without code</span></li>
    </ul></div>''',
        "speak": "Here is the plan. How rev lib reads come back as signals. What you can read from a spark. Turning raw readings into units. The pigeon two and phoenix six status signals. And checking devices without any robot code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">REVLib Reads Come Back as Signals</h2><ul>
      <li><span class="num">1</span><span>get(): the last known value, possibly old</span></li>
      <li><span class="num">2</span><span>get(defaultValue): the value if recent and error-free, otherwise your default</span></li>
      <li><span class="num">3</span><span>isValid(): true if recent and collected without an error</span></li>
      <li><span class="num">4</span><span>getError(): a REVLibError saying what went wrong</span></li>
      <li><span class="num">5</span><span>getTimestamp(): when the value was collected</span></li>
    </ul></div>''',
        "speak": "In rev lib twenty twenty-seven, almost every read returns a signal, not a plain number. A signal holds the last value the spark reported, and also whether that value is good. Get returns the last known value, which may be old. Get with a default returns the value if it is recent and error free, otherwise your default. Is valid says whether it is recent and error free. Get error says what went wrong. And get timestamp says when it was collected.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Signals?</h2><ul>
      <li><span class="num">1</span><span>In 2026, getPosition() returned a double</span></li>
      <li><span class="num">2</span><span>A read can fail: device unplugged, bus busy, status frame not arrived</span></li>
      <li><span class="num">3</span><span>A plain double cannot say so</span></li>
    </ul></div>''',
        "speak": "This is a change from twenty twenty-six, where get position returned a double. The reason it matters: a sensor read can fail, because the device is unplugged, the bus is busy or the status frame has not arrived yet, and a plain double has no way to say so.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading a Signal</div>
    <pre class="code"><code>RelativeEncoder encoder = spark.getEncoder();

Signal&lt;Double&gt; position = encoder.getPosition();
if (position.isValid())
{
    double motorRotations = position.get();
    // use it
}
else
{
    // The reading is not trustworthy. Report it, and do not command closed loop from it.
}

double motorRpm = encoder.getVelocity().get(0.0);   // 0.0 if the value is not valid</code></pre>''',
        "speak": "Here is a position read. Read the position as a signal and check is valid. If valid, use the motor rotations. If not, report it, and do not command closed loop from it. The last line reads velocity with a default of zero. Choose on purpose: a zero default is fine for a dashboard velocity, but dangerous for a position a controller uses, because zero looks real. For control decisions, check is valid.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Always-On Signals</div>
    <pre class="code"><code>config.signals
    .primaryEncoderPositionAlwaysOn(true)
    .primaryEncoderVelocityAlwaysOn(true);</code></pre>''',
        "speak": "There is one more twenty twenty-seven detail. A spark only sends a status frame when something asks for it, so the first read of a signal can come back invalid for a short time while the spark is told to start sending it. To have a signal always available, turn on its always on flag in the config, as here for the primary encoder's position and velocity.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What You Can Read From a SPARK</h2><ul>
      <li><span class="num">1</span><span>Built-in encoder: getEncoder().getPosition() in motor rotations, getVelocity() in motor RPM</span></li>
      <li><span class="num">2</span><span>Absolute encoder: getAbsoluteEncoder().getPosition(), 0 up to 1 or per offset and range</span></li>
      <li><span class="num">3</span><span>Output: getAppliedOutput(), -1 to 1</span></li>
      <li><span class="num">4</span><span>Current: getOutputCurrent(), amps</span></li>
      <li><span class="num">5</span><span>Bus voltage: getBusVoltage(); temperature: getMotorTemperature()</span></li>
      <li><span class="num">6</span><span>Faults: getFaults(), getStickyFaults(), hasActiveFault()</span></li>
    </ul></div>''',
        "speak": "What can you read from a spark? The built-in encoder's position in motor rotations and velocity in motor R P M. The absolute encoder's position, zero up to one, or as set by the offset and range. The applied output, minus one to one. The output current in amps. The bus voltage at the controller, and the motor temperature. And faults, sticky faults, and has active fault. All of these are signals.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where to Look First</h2><ul>
      <li><span class="num">1</span><span>getAppliedOutput() shows what the SPARK is really doing: helpful when a closed loop seems not to work</span></li>
      <li><span class="num">2</span><span>getOutputCurrent() and the faults are the first things to log when a motor misbehaves (Lesson 41.6)</span></li>
    </ul></div>''',
        "speak": "Applied output shows what the spark is really doing, which helps when a closed loop seems not to work. And output current and the faults are the first things to log when a motor misbehaves, as lesson forty-one point six described.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Raw Readings to Units</div>
    <pre class="code"><code>import static org.wpilib.units.Units.RPM;
import static org.wpilib.units.Units.Rotations;
import org.wpilib.units.measure.Angle;
import org.wpilib.units.measure.AngularVelocity;

Angle armAngle = Rotations.of(encoder.getPosition().get(0.0) / ARM_GEAR_RATIO);
AngularVelocity wheelSpeed = RPM.of(encoder.getVelocity().get(0.0) / WHEEL_GEAR_RATIO);</code></pre>''',
        "speak": "Rev lib twenty twenty-seven reports in motor rotations and motor R P M. The mechanism's units are your code's job, and that is where chapter thirty-four comes back. For an arm behind a twenty-five to one gearbox, and a wheel behind a ten to one gearbox, divide by the gear ratio and wrap the result in an angle or an angular velocity. The wrapper keeps the unit attached, so a later mix-up between degrees and rotations is a compile error.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Convert in One Place</h2><ul>
      <li><span class="num">1</span><span>Dividing by the gear ratio turns motor turns into output turns</span></li>
      <li><span class="num">2</span><span>Do the conversion once, at the edge of the code that talks to the vendor</span></li>
      <li><span class="num">3</span><span>Lesson 34.4 and Chapter 43 keep vendor calls in a small IO class</span></li>
      <li><span class="num">4</span><span>The rest of the robot sees Angle and AngularVelocity, never a SPARK</span></li>
    </ul></div>''',
        "speak": "Doing this conversion in one place, at the edge of the code that talks to the vendor, is the reason lesson thirty-four point four and chapter forty-three keep vendor calls inside a small I O class. The rest of the robot sees angle and angular velocity, and never a spark.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Constructing a Pigeon 2</div>
    <pre class="code"><code>import com.ctre.phoenix6.CANBus;
import com.ctre.phoenix6.hardware.Pigeon2;
import org.wpilib.hardware.bus.CANPort;

Pigeon2 pigeon = new Pigeon2(Constants.PIGEON_ID, new CANBus(CANPort.CAN_S0));</code></pre>''',
        "speak": "The pigeon two comes from C T R E, so its code is in phoenix six, and phoenix six reports data as a status signal. Constructing a pigeon two in the twenty twenty-seven alpha takes the device I D and the can bus. New can bus with a can port builds a bus object for one of the Systemcore's buses. New can bus with no argument picks a system default, can S two, so name the bus. The I D is the one you set in Phoenix Tuner X.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading the Heading</div>
    <pre class="code"><code>Rotation2d heading = pigeon.getRotation2d();                          // counter-clockwise positive, wraps for you
double yawDegrees = pigeon.getYaw().getValueAsDouble();               // continuous, in degrees
double spinRateDegreesPerSecond = pigeon.getAngularVelocityZWorld().getValueAsDouble();</code></pre>''',
        "speak": "Reading the heading. Get rotation two D gives a rotation, counter clockwise positive, that wraps for you. Get yaw, value as double, gives continuous yaw in degrees. And get angular velocity Z world gives the spin rate in degrees per second.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Four Things About StatusSignal</h2><ul>
      <li><span class="num">1</span><span>getYaw() returns a StatusSignal of Angle: getValueAsDouble() for the number, getValue() for a unit-carrying Angle</span></li>
      <li><span class="num">2</span><span>Calling the getter refreshes the signal; for a saved signal, call refresh() or waitForUpdate(timeoutSeconds)</span></li>
      <li><span class="num">3</span><span>Not thread-safe: read from the robot loop only</span></li>
      <li><span class="num">4</span><span>getStatus() says whether the read worked; pigeon.isConnected() whether the device was seen recently (default 0.5 s)</span></li>
    </ul></div>''',
        "speak": "Four things about the status signal. Get yaw returns a status signal of angle. Value as double gives the number, here degrees, and get value gives a unit carrying angle. Calling the getter refreshes the signal from the latest can data. If you keep a signal object, call refresh first, or wait for update. Status signals are not thread safe, so read them from the robot loop only. And get status says whether the read worked, while is connected says whether the device was seen recently.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Pigeon 2 Notes</h2><ul>
      <li><span class="num">1</span><span>Yaw defaults to 100 Hz</span></li>
      <li><span class="num">2</span><span>optimizeBusUtilization() slows signals you have not asked for, freeing bus time (Lesson 41.2)</span></li>
      <li><span class="num">3</span><span>Zeroing the heading: setYaw and reset(), and a software offset in a Rotation2d (Lesson 41.4)</span></li>
      <li><span class="num">4</span><span>The 2027 constructor differs from the single-argument form in older examples</span></li>
    </ul></div>''',
        "speak": "The pigeon two's yaw defaults to one hundred hertz. C T R E's optimize bus utilization turns off or slows every signal you have not asked for, which frees bus time. Zeroing the heading was covered in lesson forty-one point four. The pigeon two's twenty twenty-seven A P I is an alpha too, and C T R E's pages describe twenty twenty-six. The constructor above is the one in alpha two, and it differs from the single argument form you may see in older examples.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checking Devices Without Code</h2><ul>
      <li><span class="num">1</span><span>REV Hardware Client 2 (SPARK MAX, SPARK Flex, PDH): over USB-C, set ID, update firmware, view and clear sticky faults, run a motor</span></li>
      <li><span class="num">2</span><span>Phoenix Tuner X (Pigeon 2): Devices page, change ID, update firmware, self-test, mount calibration</span></li>
      <li><span class="num">3</span><span>They separate hardware problems from software problems</span></li>
      <li><span class="num">4</span><span>A SPARK Flex locks USB out once it has been on the CAN bus</span></li>
    </ul></div>''',
        "speak": "Two desktop tools talk to devices with no robot program. The rev Hardware Client two, for spark max, spark flex and the P D H: over U S B C, set the I D, update firmware, view and clear sticky faults, and run a motor. And Phoenix Tuner X for the pigeon two: the Devices page, I D, firmware, a self test and the mount calibration. They separate hardware from software problems. A spark flex locks U S B out once it has been on the can bus.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Clues</h2><ul>
      <li><span class="num">1</span><span>A SPARK runs from the Hardware Client but not from your code: look at the code and the control wiring</span></li>
      <li><span class="num">2</span><span>A Pigeon 2 is not on the Devices page: look at power and the CAN wiring (Lesson 41.1)</span></li>
    </ul></div>''',
        "speak": "If a spark runs from the Hardware Client but not from your code, look at the code and the control wiring. If a pigeon two is not on the Devices page, look at its power and the can wiring.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Calling .get() without ever checking isValid()</li>
      <li><span class="check">!</span>Using get(0.0) for a position a controller needs</li>
      <li><span class="check">!</span>Treating REVLib numbers as mechanism units</li>
      <li><span class="check">!</span>Reading a saved StatusSignal without refreshing it</li>
      <li><span class="check">!</span>Reading one StatusSignal from more than one thread</li>
      <li><span class="check">!</span>Relying on the default CAN bus for the Pigeon 2</li>
      <li><span class="check">!</span>Not asking for signals to be always on</li>
      <li><span class="check">!</span>Copying single-argument new Pigeon2(id) code</li>
    </ul></div>''',
        "speak": "Eight pitfalls. Calling get without ever checking is valid. Using get with a zero default for a position a controller needs. Treating rev lib's numbers as mechanism units, when they are motor rotations and R P M. Reading a saved status signal without refreshing it. Reading one status signal from more than one thread. Relying on the default can bus for the pigeon two. Reading values in a loop without always on, so a frame may be missing at first. And copying single argument pigeon code from older examples.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>REVLib 2027 reads return Signal of Double: get(), get(default), isValid(), getError()</li>
      <li><span class="check">&#10003;</span>A SPARK reports motor rotations and motor RPM; convert in one place with the gear ratio and Chapter 34 units</li>
      <li><span class="check">&#10003;</span>Use config.signals...AlwaysOn(true) for signals that closed-loop control needs</li>
      <li><span class="check">&#10003;</span>Pigeon 2: new Pigeon2(deviceId, new CANBus(canPort)); yaw is a StatusSignal of Angle</li>
      <li><span class="check">&#10003;</span>A StatusSignal getter refreshes; refresh(), waitForUpdate() and getStatus() control freshness and errors</li>
      <li><span class="check">&#10003;</span>REV Hardware Client and Phoenix Tuner X separate hardware faults from software ones</li>
    </ul></div>''',
        "speak": "To recap. Rev lib reads return a signal: get, get with a default, is valid and get error. A spark reports motor rotations and R P M, and you convert in one place. Use always on for signals that control needs. The pigeon two is built with an I D and a can bus, and its yaw is a status signal that refreshes on each get. And the vendor tools separate hardware faults from software ones.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Write the Signal example for a SparkMax field; build; hover over getPosition() to see it is in rotations</span></li>
      <li><span class="num">2</span><span>Write the armAngle line with ARM_GEAR_RATIO = 25.0: 6.25 rotations is 90 degrees</span></li>
      <li><span class="num">3</span><span>Write the Pigeon2 construction and getRotation2d lines; then try new Pigeon2(1) with no bus and read the error</span></li>
      <li><span class="num">4</span><span>With a mentor and a robot: Hardware Client 2 over USB-C; find a SPARK ID, firmware and sticky faults</span></li>
      <li><span class="num">5</span><span>With the Pigeon 2 connected: Phoenix Tuner X, Devices page, note ID and firmware</span></li>
      <li><span class="num">6</span><span>Do not commit any changes</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Write the signal example and build it, then hover over get position. Write the arm angle line, and work out that six point two five rotations is ninety degrees. Write the pigeon two construction, then try the single argument form and read the compiler's message. With a mentor and a robot, look at one spark in the rev Hardware Client two, and find the pigeon in Phoenix Tuner X. Do not commit any changes.",
    },
]
