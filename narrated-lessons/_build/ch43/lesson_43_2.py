BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 43 &middot; Subsystems I</div>
      <h1>Defining the IO Interface and the Real Implementation</h1>
      <p class="scr-sub">The inputs class, the IO interface and a REV SPARK MAX implementation.</p>
    </div>''',
        "speak": "This lesson writes the three files that sit between the elevator's logic and its hardware: the inputs class, the I O interface, and the real implementation that uses a rev spark max. The first two are plain Java. The third needs rev's library, so it is text only here. You can read it and check it against the library's source, but your laptop cannot run it without the robot's native files.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The inputs class</span></li>
      <li><span class="num">2</span><span>The IO interface</span></li>
      <li><span class="num">3</span><span>The real implementation, in four parts</span></li>
      <li><span class="num">4</span><span>Why logic stays out of the IO</span></li>
    </ul></div>''',
        "speak": "Here is the plan. The inputs class. The I O interface. The real implementation, which we read in four parts. And why logic stays out of the I O.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Inputs Class</div>
    <pre class="code"><code>public class ElevatorInputs
{
    public boolean connected = false;
    public double positionMeters = 0.0;
    public double velocityMetersPerSecond = 0.0;
    public double appliedVolts = 0.0;
    public double currentAmps = 0.0;
}</code></pre>''',
        "speak": "Everything the subsystem needs to know about the hardware goes into one plain holder. Chapter twenty explained why its fields are public: it has no logic of its own, so it is the deliberate exception to the private field rule. Five fields: connected, position in meters, velocity in meters per second, applied volts and current in amps.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Habits in the Inputs Class</h2><ul>
      <li><span class="num">1</span><span>Standard units in the names: positionMeters can only mean meters</span></li>
      <li><span class="num">2</span><span>Report what really happened, not what you asked for: appliedVolts is the actual voltage</span></li>
      <li><span class="num">3</span><span>A connected flag, default false, so stale numbers are noticed</span></li>
    </ul></div>''',
        "speak": "Three habits are packed into this short class. Standard units in the names, so the subsystem never sees rotations or ticks. Report what really happened: applied volts is the voltage the controller is actually putting on the motor, and when it differs from the request, that is information: a current limit, a brownout or a fault. And a connected flag. A silent sensor still has a last known value, and the default is false, so nothing counts as connected until an implementation says so.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Which Values Belong in the Inputs?</h2><ul>
      <li><span class="num">1</span><span>Anything the subsystem logic, a test, a log or a dashboard might want</span></li>
      <li><span class="num">2</span><span>Positions, velocities, voltages, currents, switch states</span></li>
      <li><span class="num">3</span><span>A value only the vendor code needs, such as a temperature check inside the IO, stays inside the IO</span></li>
    </ul></div>''',
        "speak": "Which values belong here? Anything the subsystem's logic, or a later test, log or dashboard, might want from the hardware: positions, velocities, voltages, currents and switch states. A value that only the vendor code needs, such as a temperature check used inside the I O, stays inside the I O.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The IO Interface</div>
    <pre class="code"><code>public interface ElevatorIO
{
    void updateInputs(ElevatorInputs inputs);

    void setVoltage(double volts);

    void zeroPosition();
}</code></pre>''',
        "speak": "The interface has one method that reads and two that write. Update inputs fills in the shared holder. It does not return a new object: the same inputs object is reused every loop. Set voltage is the elevator's output. Zero position says the elevator is at its bottom right now, call this position zero.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Voltage? And Abstract Methods</h2><ul>
      <li><span class="num">1</span><span>Voltage is in standard units and means the same on every motor controller</span></li>
      <li><span class="num">2</span><span>The controller can compensate for battery sag</span></li>
      <li><span class="num">3</span><span>zeroPosition(): a relative encoder needs this (Lesson 41.4)</span></li>
      <li><span class="num">4</span><span>All three methods are abstract, no default bodies: each implementation needs its own</span></li>
    </ul></div>''',
        "speak": "Voltage is a good output for the I O boundary: it is in standard units, it means the same thing on every motor controller, and the controller can compensate for battery sag. How a voltage becomes motion is the implementation's business. Zero position is there because a relative encoder needs it, as lesson forty-one point four covered. All three methods are abstract, with no default bodies, because each implementation genuinely needs its own version.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Real Implementation: Part 1 and 2</div>
    <pre class="code"><code>import com.revrobotics.PersistMode;
import com.revrobotics.RelativeEncoder;
import com.revrobotics.ResetMode;
import com.revrobotics.spark.SparkLowLevel.MotorType;
import com.revrobotics.spark.SparkMax;
import com.revrobotics.spark.config.SparkBaseConfig.IdleMode;
import com.revrobotics.spark.config.SparkMaxConfig;
import com.revrobotics.util.Signal;
import org.wpilib.hardware.bus.CANPort;

public class ElevatorIOSparkMax implements ElevatorIO
{
    // Example values for this lesson's elevator, not your team's real ones
    private static final CANPort CAN_PORT = CANPort.CAN_S0;
    private static final int CAN_ID = 10;
    private static final double GEAR_RATIO = 10.0;
    private static final double DRUM_RADIUS_METERS = 0.02;
    private static final double METERS_PER_MOTOR_ROTATION =
        2.0 * Math.PI * DRUM_RADIUS_METERS / GEAR_RATIO;

    private final SparkMax motor = new SparkMax(CAN_PORT, CAN_ID, MotorType.kBrushless);
    private final RelativeEncoder encoder = motor.getEncoder();

    public ElevatorIOSparkMax()
    {
        SparkMaxConfig config = new SparkMaxConfig();
        config.idleMode(IdleMode.kBrake).smartCurrentLimit(40);
        motor.configure(config, ResetMode.kResetSafeParameters, PersistMode.kPersistParameters);
    }
</code></pre>''',
        "speak": "Here is the real implementation for a knee-oh on a spark max, using rev lib twenty twenty-seven. Part one is the device. A spark max is made from the can port, the can I D and the motor type, brushless for a knee-oh. The encoder object comes from the motor. Part two is the configuration. The constructor builds a config, sets brake mode and a forty amp smart current limit, and sends it with configure, resetting safe parameters and persisting.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Real Implementation: Part 3 and 4</div>
    <pre class="code"><code>    @Override
    public void updateInputs(ElevatorInputs inputs)
    {
        Signal&lt;Double&gt; position = encoder.getPosition();
        Signal&lt;Double&gt; velocity = encoder.getVelocity();

        inputs.connected = position.isValid() &amp;&amp; velocity.isValid();
        inputs.positionMeters = position.get() * METERS_PER_MOTOR_ROTATION;
        inputs.velocityMetersPerSecond = velocity.get() * METERS_PER_MOTOR_ROTATION / 60.0;
        inputs.appliedVolts = motor.getAppliedOutput().get() * motor.getBusVoltage().get();
        inputs.currentAmps = motor.getOutputCurrent().get();
    }

    @Override
    public void setVoltage(double volts)
    {
        motor.setVoltage(volts);
    }

    @Override
    public void zeroPosition()
    {
        encoder.setPosition(0.0);
    }
}</code></pre>''',
        "speak": "Part three is reading. Each sensor reading is a signal of double. Update inputs converts the position and velocity to meters, sets connected only when both signals are valid, and works out applied volts as the applied output times the bus voltage. Part four is writing. Set voltage hands the voltage straight to the motor controller, and zero position tells the encoder its present position is zero. Neither has any decisions in it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Parts 1 and 2: Device and Configuration</h2><ul>
      <li><span class="num">1</span><span>A SparkMax needs the CAN port, the CAN ID and the motor type (kBrushless for a NEO)</span></li>
      <li><span class="num">2</span><span>CANPort.CAN_S0 is the first of the Systemcore buses (Lesson 41.1)</span></li>
      <li><span class="num">3</span><span>The constructor builds a SparkMaxConfig: brake mode, 40 A smart current limit</span></li>
      <li><span class="num">4</span><span>kResetSafeParameters returns settings to a known baseline; kPersistParameters saves them</span></li>
    </ul></div>''',
        "speak": "A closer look at parts one and two. The spark max is made from the can port, can S zero being the first of the Systemcore's buses, the can I D, and the motor type. The config sets brake mode, so the motor resists being turned when stopped, and a forty amp current limit, which depends on the mechanism. Reset safe parameters returns settings to a known baseline, and persist saves them across a power cycle.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Part 3: The Three Jobs of an Implementation</h2><ul>
      <li><span class="num">1</span><span>Converts units: rotations and RPM become meters; velocity also divides by 60</span></li>
      <li><span class="num">2</span><span>METERS_PER_MOTOR_ROTATION = drum circumference divided by the gear ratio (10 motor turns per drum turn)</span></li>
      <li><span class="num">3</span><span>Reports health: connected is true only when both signals are valid</span></li>
      <li><span class="num">4</span><span>Works out what the subsystem wants: appliedVolts = applied output times bus voltage</span></li>
    </ul></div>''',
        "speak": "Part three does the three jobs an implementation exists for. It converts units. Rev lib's encoder reports motor rotations and motor R P M, so meters per motor rotation is the drum's circumference divided by the gear ratio, ten motor turns per drum turn, and velocity also divides by sixty to turn minutes into seconds. It reports health: connected is true only when both signals are valid. And it works out what the subsystem wants, applied volts being the applied output fraction times the voltage it is fed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Version Note</h2><ul>
      <li><span class="num">1</span><span>REV changed its Java library for WPILib 2027, and it may change again before the season</span></li>
      <li><span class="num">2</span><span>In REVLib 2027: a SPARK takes a CANPort, reads return a Signal, no conversion factors</span></li>
      <li><span class="num">3</span><span>REV documentation pages still describe the 2026 library</span></li>
      <li><span class="num">4</span><span>If REV changes a signature, only this one class changes</span></li>
    </ul></div>''',
        "speak": "A version note. Rev changed its Java library for W P I lib twenty twenty-seven, and it may change again. In twenty twenty-seven, a spark takes a can port in its constructor, sensor reads return a signal, and the encoder configuration has no conversion factors: you get rotations and R P M and convert them yourself, as above. Rev's own documentation still describes the twenty twenty-six library. If rev changes a signature before the season, only this one class changes. That is the point of the I O layer.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Putting decisions in the IO</li>
      <li><span class="check">!</span>Passing vendor units up to the subsystem</li>
      <li><span class="check">!</span>Reporting the commanded voltage as appliedVolts</li>
      <li><span class="check">!</span>Trusting get() without isValid()</li>
      <li><span class="check">!</span>Forgetting to configure the controller</li>
      <li><span class="check">!</span>Copying REV 2026 examples</li>
    </ul></div>''',
        "speak": "Six pitfalls. Putting decisions in the I O: a line like if the position is above one point two meters, send zero volts, belongs in the subsystem. Passing vendor units up to the subsystem. Reporting the commanded voltage as applied volts. Trusting get without is valid, since get returns the last known value even when the sensor has stopped answering. Forgetting to configure the controller. And copying rev's twenty twenty-six examples, which use calls that do not exist in rev lib twenty twenty-seven.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>The inputs class is one snapshot: public fields, units in names, a connected flag, and what the hardware actually did</li>
      <li><span class="check">&#10003;</span>The IO interface has one reading method, updateInputs, and writing methods such as setVoltage and zeroPosition</li>
      <li><span class="check">&#10003;</span>The real implementation configures the device, converts units and reports validity</li>
      <li><span class="check">&#10003;</span>Voltage is a good output at the IO boundary</li>
      <li><span class="check">&#10003;</span>Logic stays out of the IO: it converts and reports; the subsystem decides</li>
      <li><span class="check">&#10003;</span>REVLib 2027's API differs; the IO layer keeps its changes inside one class</li>
    </ul></div>''',
        "speak": "To recap. The inputs class holds one snapshot: public fields with units in their names, a connected flag, and what the hardware actually did. The I O interface has one reading method and writing methods, all abstract. The real implementation creates and configures the vendor device, converts units, and reports whether its signals are valid. Voltage is a good output at the boundary. Logic stays out of the I O. And rev lib twenty twenty-seven's A P I differs, so the I O layer keeps its changes inside one class.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>In ElevatorInputs.java, add connected, velocityMetersPerSecond, appliedVolts, currentAmps</span></li>
      <li><span class="num">2</span><span>In ElevatorIO.java, add setVoltage(double volts) and zeroPosition(): the stub stops compiling. Read the error</span></li>
      <li><span class="num">3</span><span>In ElevatorIOStub, implement both: setVoltage prints stub got 6.0 V, zeroPosition sets calls = 0; set inputs.connected = true</span></li>
      <li><span class="num">4</span><span>Run again: the position lines still appear</span></li>
      <li><span class="num">5</span><span>Undo with git restore. Do not commit</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist, using the project from lesson forty-three point one. The real rev class cannot run on a laptop, so this stays on plain Java. Add the other four fields to the inputs class. Add set voltage and zero position to the interface, and the project stops compiling, because the stub does not implement them. Read the error. Fix the stub, and set connected to true. Run again: the position lines should still appear. Then undo your changes. Do not commit.",
    },
]
