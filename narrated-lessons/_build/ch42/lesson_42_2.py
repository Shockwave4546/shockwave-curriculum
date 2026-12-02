BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 42 &middot; Vendor Libraries: REV SPARK</div>
      <h1>Configuring a SPARK</h1>
      <p class="scr-sub">Describe the settings, send them at startup, and know what changed in 2027.</p>
    </div>''',
        "speak": "A spark max or spark flex stores its settings in the device: its idle mode, whether it is inverted, its current limits, even its control gains. Configuring a spark means sending those settings from your code every time the robot starts, so a replacement controller or a stray setting cannot surprise you. Lesson forty-two point two shows rev lib twenty twenty-seven's way of doing that, and where it differs from rev's own web pages.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>SparkMax and SparkFlex</span></li>
      <li><span class="num">2</span><span>A config object, then configure</span></li>
      <li><span class="num">3</span><span>ResetMode and PersistMode</span></li>
      <li><span class="num">4</span><span>Followers, and a whole mechanism</span></li>
      <li><span class="num">5</span><span>What changed in 2027</span></li>
    </ul></div>''',
        "speak": "Here is the plan. The two spark classes. Describing settings in a config object. Sending them with reset mode and persist mode. Followers, and a whole mechanism's motors in one class. And a list of what changed in twenty twenty-seven.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Classes: SparkMax and SparkFlex</h2><ul>
      <li><span class="num">1</span><span>SparkMax and SparkFlex, with SparkMaxConfig and SparkFlexConfig</span></li>
      <li><span class="num">2</span><span>They share a parent: SparkBase and SparkBaseConfig</span></li>
      <li><span class="num">3</span><span>Wrong class for the controller: a Driver Station warning</span></li>
      <li><span class="num">4</span><span>The 2027 constructor takes three arguments</span></li>
    </ul></div>''',
        "speak": "Rev lib has a separate class for each controller, spark max and spark flex, with matching config classes. They share most features through a common parent, spark base. The differences, such as the alternate encoder on the max and the external encoder on the flex, live in the child classes. Using the wrong class for the controller is a Driver Station warning, and some functions may not work.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Creating a SparkMax</div>
    <pre class="code"><code>import com.revrobotics.spark.SparkLowLevel.MotorType;
import com.revrobotics.spark.SparkMax;

SparkMax motor = new SparkMax(Constants.CAN_BUS, Constants.ELEVATOR_LEADER_ID, MotorType.kBrushless);</code></pre>''',
        "speak": "In rev lib twenty twenty-seven you create the object with three arguments. The first is new: it is the can port the device is wired to, because the Systemcore has several can buses. The I D is the one you set with the rev Hardware Client. The motor type is the only setting outside the config, on purpose. Driving a brushless motor in brushed mode can permanently damage it, so you choose it every time. A knee-oh or knee-oh Vortex is brushless.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Config Object, Not a Pile of Setters</h2><ul>
      <li><span class="num">1</span><span>Every parameter is optional: only what you set is sent</span></li>
      <li><span class="num">2</span><span>Setters return the config, so you can chain them</span></li>
      <li><span class="num">3</span><span>Related settings live in sub-configs: closedLoop, encoder, absoluteEncoder, softLimit, limitSwitch, signals</span></li>
      <li><span class="num">4</span><span>A sub-config returns the sub-config: start a new line to leave it</span></li>
    </ul></div>''',
        "speak": "Rev lib configures in two steps: describe what you want in a config object, then send it with configure. Three rules. Every parameter is optional, so a config contains only what you set, and everything else on the device is left alone. Setter methods return the config, so you can chain them. And related settings live in sub configs, such as closed loop, encoder, soft limit and signals. A sub config returns itself, so to change something outside it you start a new line.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Building a Config</div>
    <pre class="code"><code>SparkMaxConfig config = new SparkMaxConfig();
config
    .idleMode(IdleMode.kBrake)
    .inverted(false)
    .smartCurrentLimit(40)
    .secondaryCurrentLimit(60);
config.closedLoop
    .feedbackSensor(FeedbackSensor.kPrimaryEncoder)
    .outputRange(-1.0, 1.0);</code></pre>''',
        "speak": "Here is a config. Idle mode, inverted, a smart current limit of forty amps and a secondary limit of sixty. Then, on a new line, the closed loop sub config chooses the primary encoder as its feedback sensor and an output range. Idle mode is brake or coast when the output is zero. Brake shorts the motor wires and slows the motor quickly. Coast lets it spin down.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Config Choices</h2><ul>
      <li><span class="num">1</span><span>openLoopRampRate and closedLoopRampRate: seconds from 0 to full output</span></li>
      <li><span class="num">2</span><span>voltageCompensation(12.0)</span></li>
      <li><span class="num">3</span><span>Presets, such as SparkMaxConfig.Presets REV_NEO</span></li>
      <li><span class="num">4</span><span>Current limits: Lesson 41.5</span></li>
    </ul></div>''',
        "speak": "Rev lib also has open loop ramp rate and closed loop ramp rate, in seconds to go from zero to full output, a way to soften jerky starts. It has voltage compensation, and ready-made starting points in the presets, such as rev knee-oh. Current limits were covered in lesson forty-one point five.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Sending It: configure</div>
    <pre class="code"><code>REVLibError error = motor.configure(config, ResetMode.kResetSafeParameters, PersistMode.kPersistParameters);</code></pre>''',
        "speak": "Sending the config is one call. Configure takes the config and two required choices. Rev makes them required so you decide on purpose. The call returns an error value, which we will check in a moment.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">ResetMode and PersistMode</h2><ul>
      <li><span class="num">1</span><span>kResetSafeParameters: reset safe parameters first. CAN ID, motor type, idle mode, PWM deadband and absolute encoder offset are not reset</span></li>
      <li><span class="num">2</span><span>kNoResetSafeParameters: change only what is in the config</span></li>
      <li><span class="num">3</span><span>kPersistParameters: also save to the SPARK memory, surviving a power cycle</span></li>
      <li><span class="num">4</span><span>kNoPersistParameters: apply for now only</span></li>
    </ul></div>''',
        "speak": "Reset mode has two choices. Reset safe parameters first returns the safe parameters to their defaults, so the device starts from a known state. The can I D, motor type, idle mode, P W M input deadband and absolute encoder offset are not reset. No reset changes only what is in the config. Persist mode has two choices. Persist parameters also saves the settings to the spark's memory, so they survive a power cycle. No persist applies them for now only.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Usual Pattern</h2><ul>
      <li><span class="num">1</span><span>At startup: reset safe parameters and persist</span></li>
      <li><span class="num">2</span><span>A breaker trip or brownout then leaves the SPARK configured</span></li>
      <li><span class="num">3</span><span>Small change while running: no reset, no persist</span></li>
      <li><span class="num">4</span><span>Persisting is slow and blocks communication: never every loop</span></li>
      <li><span class="num">5</span><span>REVLib will not persist while the robot is enabled</span></li>
    </ul></div>''',
        "speak": "The usual pattern for startup is to reset the safe parameters and persist the result, so a breaker trip or a brownout in the middle of a match leaves the spark with its configuration. For a small change while the robot is running, such as switching to coast mode for a moment, use no reset and no persist. Persisting is slow and blocks communication with the device while it saves, so never do it every loop, and rev lib will not persist while the robot is enabled.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Checking the Result</div>
    <pre class="code"><code>if (error != REVLibError.kOk)
{
    // The SPARK did not take the configuration. Report it so the team sees it.
}</code></pre>''',
        "speak": "What configure does with a problem is new in twenty twenty-seven. For most errors, it throws an illegal state exception with a description. Two errors are returned instead: timeout, and cannot persist parameters while enabled. So keep the result and check it, as here. There is also configure async, which returns at once and reports any problem later to the Driver Station. Do your configuring in a constructor, while the robot is disabled, never in a periodic loop.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Follower</div>
    <pre class="code"><code>SparkMaxConfig followerConfig = new SparkMaxConfig();
followerConfig
    .idleMode(IdleMode.kBrake)
    .smartCurrentLimit(40)
    .follow(leader, true);</code></pre>''',
        "speak": "Two motors that drive one mechanism, such as the two sides of an elevator, are easiest as a leader and a follower. The follower is told to copy the leader's output. Follow, leader, true makes the follower mirror the leader, with the true meaning spin the opposite way, which two motors facing each other need. Without the flag the follower spins the same direction.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Follower Rules</h2><ul>
      <li><span class="num">1</span><span>Only voltage output is mirrored</span></li>
      <li><span class="num">2</span><span>Settings changed on the leader, such as the current limit, do not carry over: give the follower its own</span></li>
      <li><span class="num">3</span><span>Following anything other than a CAN SPARK is not officially supported</span></li>
      <li><span class="num">4</span><span>After configuring, command only the leader</span></li>
    </ul></div>''',
        "speak": "Only voltage output is mirrored. Settings changed on the leader, such as its current limit, do not carry over, so give the follower its own. Rev says following anything other than a can spark is not officially supported. After configuring, you command only the leader.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Whole Mechanism: Setup</div>
    <pre class="code"><code>import com.revrobotics.PersistMode;
import com.revrobotics.REVLibError;
import com.revrobotics.ResetMode;
import com.revrobotics.spark.SparkLowLevel.MotorType;
import com.revrobotics.spark.SparkMax;
import com.revrobotics.spark.config.SparkBaseConfig.IdleMode;
import com.revrobotics.spark.config.SparkMaxConfig;

public class ElevatorMotors
{
    private final SparkMax leader = new SparkMax(Constants.CAN_BUS, Constants.ELEVATOR_LEADER_ID, MotorType.kBrushless);
    private final SparkMax follower = new SparkMax(Constants.CAN_BUS, Constants.ELEVATOR_FOLLOWER_ID, MotorType.kBrushless);

    public ElevatorMotors()
    {
        SparkMaxConfig leaderConfig = new SparkMaxConfig();
        leaderConfig
            .idleMode(IdleMode.kBrake)
            .inverted(false)
            .smartCurrentLimit(40)
            .secondaryCurrentLimit(60);
        apply(leader, leaderConfig);</code></pre>''',
        "speak": "Putting it together, this class sets up an elevator's two motors once, at startup. First the imports, then the class with a leader and a follower spark max, each made with the can bus, an I D from Constants, and brushless motor type. The constructor starts with the leader's config: brake, not inverted, a forty amp smart limit and a sixty amp secondary limit.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Whole Mechanism: Follower and Apply</div>
    <pre class="code"><code>
        SparkMaxConfig followerConfig = new SparkMaxConfig();
        followerConfig
            .idleMode(IdleMode.kBrake)
            .smartCurrentLimit(40)
            .secondaryCurrentLimit(60)
            .follow(leader, true);
        apply(follower, followerConfig);
    }

    private static void apply(SparkMax spark, SparkMaxConfig config)
    {
        REVLibError error = spark.configure(config, ResetMode.kResetSafeParameters, PersistMode.kPersistParameters);
        if (error != REVLibError.kOk)
        {
            System.err.println("SPARK " + spark.getDeviceId() + " configure failed: " + error);
        }
    }
}</code></pre>''',
        "speak": "Next the follower's config: its own brake mode and current limits, plus follow leader, true. Both configs go through one private helper, apply. It configures with reset safe parameters and persist, checks the returned error, and prints a message with the device I D if the spark did not take the configuration.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading Settings Back</h2><ul>
      <li><span class="num">1</span><span>The current limits here are examples; real values are the team's decision (Lesson 41.5)</span></li>
      <li><span class="num">2</span><span>configAccessor reads a setting from the device</span></li>
      <li><span class="num">3</span><span>Example: leader.configAccessor.getSmartCurrentLimit()</span></li>
      <li><span class="num">4</span><span>Those calls wait for the device: use infrequently, as a bring-up tool</span></li>
    </ul></div>''',
        "speak": "The current limits here are examples. Shockwave's real values are the team's decision. To read a setting back from a device, use its config accessor, for example on the leader, get smart current limit. Those calls wait for the device, and rev says to use them infrequently, which makes them a bring-up tool and not something for a loop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Changed in 2027</h2><ul>
      <li><span class="num">1</span><span>new SparkMax(1, MotorType.kBrushless) becomes new SparkMax(CANPort.CAN_S0, 1, MotorType.kBrushless)</span></li>
      <li><span class="num">2</span><span>Conversion factors removed: rotations and RPM, convert in your own code</span></li>
      <li><span class="num">3</span><span>spark.set(0.5) and get() become setThrottle(0.5) and getThrottle()</span></li>
      <li><span class="num">4</span><span>encoder.getPosition() returns a Signal of Double: call .get()</span></li>
      <li><span class="num">5</span><span>setReference is gone: only setSetpoint exists</span></li>
      <li><span class="num">6</span><span>zeroCentered(true) is deprecated: use rangeOffset(0.0)</span></li>
      <li><span class="num">7</span><span>spark.setInverted(true) is deprecated: use inverted(true) in the config</span></li>
    </ul></div>''',
        "speak": "Rev's public pages describe rev lib twenty twenty-six, and many examples online do too. The differences that matter, all checked against the source. The constructor gains the can port as its first argument. Conversion factors are removed: positions are in motor rotations and velocities in R P M. Set and get become set throttle and get throttle. Encoder reads return a signal. Set reference is gone; only set setpoint exists. Zero centered is deprecated for range offset. And set inverted is deprecated for inverted in the config.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Copying the two-argument SparkMax constructor from REV web pages</li>
      <li><span class="check">!</span>Choosing the wrong motor type</li>
      <li><span class="check">!</span>Never persisting</li>
      <li><span class="check">!</span>Persisting or configuring in a loop</li>
      <li><span class="check">!</span>Ignoring the result of configure</li>
      <li><span class="check">!</span>Assuming a follower copies the leader settings</li>
      <li><span class="check">!</span>Using the wrong class for the controller</li>
    </ul></div>''',
        "speak": "Seven pitfalls. Copying the two argument constructor from rev's web pages, which will not compile without the can port. Choosing the wrong motor type, which can permanently damage a brushless motor. Never persisting, so a brownout resets your configuration. Persisting or configuring in a loop. Ignoring the result of configure, since timeout and cannot persist while enabled are returned, not thrown. Assuming a follower copies the leader's settings. And using the wrong class for the controller.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>SparkMax and SparkFlex have matching config classes; the 2027 constructor is new SparkMax(canPort, deviceId, motorType)</li>
      <li><span class="check">&#10003;</span>Describe settings in a chainable config; send with configure(config, resetMode, persistMode)</li>
      <li><span class="check">&#10003;</span>Reset and persist at startup; no reset and no persist for small changes; never configure in a loop</li>
      <li><span class="check">&#10003;</span>configure throws for most errors and returns kTimeout and kCannotPersistParametersWhileEnabled</li>
      <li><span class="check">&#10003;</span>A follower mirrors only voltage: give it its own limits; follow(leader, true) reverses it</li>
      <li><span class="check">&#10003;</span>2027 removed conversion factors and setReference; set and get became setThrottle and getThrottle</li>
    </ul></div>''',
        "speak": "To recap. Spark max and spark flex have matching config classes, and the constructor is can port, device I D, motor type. Describe settings in a chainable config and send them with configure. Reset and persist at startup, no reset and no persist for small changes, and never configure in a loop. Configure throws for most errors and returns two, so check the result. A follower mirrors only voltage, so give it its own limits. And twenty twenty-seven removed conversion factors and set reference, and renamed set and get.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Build the ElevatorMotors class in a scratch class, with your own CANPort, ID and numbers</span></li>
      <li><span class="num">2</span><span>Remove the CANPort argument; build; read the compiler message and notice the 2027 signature</span></li>
      <li><span class="num">3</span><span>Hover over ResetMode.kResetSafeParameters and PersistMode.kPersistParameters</span></li>
      <li><span class="num">4</span><span>Change follow(leader, true) to follow(leader): describe the difference in one sentence</span></li>
      <li><span class="num">5</span><span>Delete the scratch class. Do not commit or deploy</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Build the elevator motors class in a scratch class, with your own can port, I D and numbers. Then remove the can port argument as in rev's web pages and read the compiler's message. It shows the twenty twenty-seven signature. Hover over reset mode and persist mode to read their descriptions. Change follow leader true to follow leader, and describe what the follower does differently. Then delete the scratch class. Do not commit or deploy anything.",
    },
]
