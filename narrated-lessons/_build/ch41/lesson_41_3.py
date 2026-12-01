BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 41 &middot; Hardware Fundamentals</div>
      <h1>Encoders: Relative vs. Absolute</h1>
      <p class="scr-sub">How a robot measures rotation, and which kind of encoder to trust.</p>
    </div>''',
        "speak": "A robot cannot control what it cannot measure. An encoder turns the rotation of a shaft into numbers your code can read, and almost every closed loop mechanism depends on one. Lesson 41.3 covers the two kinds of encoder you will use, what each one tells you, and which to choose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Relative encoders count change</span></li>
      <li><span class="num">2</span><span>Absolute encoders know where they are</span></li>
      <li><span class="num">3</span><span>The REV Through Bore Encoder</span></li>
      <li><span class="num">4</span><span>Choosing between them</span></li>
    </ul></div>''',
        "speak": "The plan. Relative encoders, which count change. Absolute encoders, which know where they are. The rev Through Bore Encoder that Shockwave uses. And how to choose between them for a given mechanism.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Relative Encoders Count Change</h2><ul>
      <li><span class="num">1</span><span>Also called incremental</span></li>
      <li><span class="num">2</span><span>Reports how far the shaft turned since it was last reset</span></li>
      <li><span class="num">3</span><span>Starts from zero when the robot powers on</span></li>
      <li><span class="num">4</span><span>REV: like a stopwatch. It measures change, not the time of day</span></li>
    </ul></div>''',
        "speak": "A relative encoder, also called incremental, reports how far the shaft has turned since it was last reset, and it starts from zero when the robot is powered on. Rev compares it to a stopwatch. It measures change, not the time of day.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The NEO's Built-In Encoder</h2><ul>
      <li><span class="num">1</span><span>Every NEO has a relative encoder built in</span></li>
      <li><span class="num">2</span><span>It plugs into the SPARK's encoder port</span></li>
      <li><span class="num">3</span><span>It MUST be connected to the SPARK MAX's encoder port</span></li>
      <li><span class="num">4</span><span>Running a NEO without it plugged in can damage the motor</span></li>
    </ul></div>''',
        "speak": "Shockwave's motors are knee-ohs, and every knee-oh has a relative encoder built in. It plugs into the spark's encoder port, and the spark reads it automatically. Two rules from rev. The built in encoder must be connected to the spark max's encoder port. And running a brushless motor such as the knee-oh without its encoder plugged in can damage the motor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Units in REVLib 2027</h2><ul>
      <li><span class="num">1</span><span>Position: motor rotations</span></li>
      <li><span class="num">2</span><span>Velocity: motor RPM</span></li>
      <li><span class="num">3</span><span>No conversion factors any more</span></li>
      <li><span class="num">4</span><span>Convert to mechanism units in your own code (Lesson 42.4, Chapter 34)</span></li>
    </ul></div>''',
        "speak": "With rev lib twenty twenty seven, the built in encoder reports motor rotations for position, and the motor's R P M for velocity. There are no conversion factors any more. Lesson 42.4 shows how to convert to mechanism units in your own code, using what you learned in Chapter 34.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Strength and Weakness</h2><ul>
      <li><span class="num">1</span><span>Excellent for velocity: a flywheel's RPM</span></li>
      <li><span class="num">2</span><span>Excellent for: move 3 more rotations from here</span></li>
      <li><span class="num">3</span><span>Weakness: after a power cycle or a brownout reboot, it forgets</span></li>
      <li><span class="num">4</span><span>It reads zero wherever the motor happens to be</span></li>
    </ul></div>''',
        "speak": "A relative encoder is excellent for velocity, like a flywheel's R P M, and for moving three more rotations from here. Its weakness is that after a power cycle, or a brownout that reboots the spark, it forgets where the mechanism is. It reads zero wherever the motor happens to be.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Absolute Encoders Know Where They Are</h2><ul>
      <li><span class="num">1</span><span>Reports exact shaft position within one rotation</span></li>
      <li><span class="num">2</span><span>Valid at the moment of power-on</span></li>
      <li><span class="num">3</span><span>REV: like a clock. It tells the time without having watched</span></li>
      <li><span class="num">4</span><span>An arm knows its angle at boot, with no homing routine</span></li>
    </ul></div>''',
        "speak": "An absolute encoder reports the shaft's exact position within one rotation, including at the moment of power on. Rev compares it to a clock: it can tell you the time without having been watching. An arm with an absolute encoder knows its angle the instant the robot boots, with no homing routine.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The One-Turn Limit</h2><ul>
      <li><span class="num">1</span><span>Only knows position within ONE turn</span></li>
      <li><span class="num">2</span><span>If the mechanism turns more than once per encoder turn, the reading repeats</span></li>
      <li><span class="num">3</span><span>Fine for an arm that swings less than a turn</span></li>
      <li><span class="num">4</span><span>Not fine for an elevator pulley that turns many times, unless the encoder sits on a part that turns less than once</span></li>
    </ul></div>''',
        "speak": "There is a catch. An absolute encoder only knows its position within one turn. If the mechanism turns more than once per turn of the encoder shaft, the reading repeats, and the encoder cannot tell the turns apart. That is fine for an arm that swings through less than a turn. It is not fine for an elevator pulley that turns many times over the travel, unless the encoder sits on a part that turns less than once.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The REV Through Bore Encoder</h2><ul>
      <li><span class="num">1</span><span>Mounts around a shaft: hex or round, with inserts</span></li>
      <li><span class="num">2</span><span>Incremental output: quadrature, A, B and Index lines</span></li>
      <li><span class="num">3</span><span>Absolute output: pulse-width (duty cycle) signal</span></li>
      <li><span class="num">4</span><span>V2: magnetic sensor, factory-calibrated zero, marked by a notch</span></li>
      <li><span class="num">5</span><span>Disassembling it loses the zero, and it cannot be recalibrated</span></li>
      <li><span class="num">6</span><span>Two versions, two REVLib presets: check which one you have</span></li>
    </ul></div>''',
        "speak": "Shockwave's encoder is the rev Through Bore Encoder. It mounts around a shaft, and has two outputs: an incremental output, a quadrature signal with A, B and Index lines, and an absolute output, a pulse width signal.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The REV Through Bore Encoder</h2><ul>
      <li><span class="num">1</span><span>Mounts around a shaft: hex or round, with inserts</span></li>
      <li><span class="num">2</span><span>Incremental output: quadrature, A, B and Index lines</span></li>
      <li><span class="num">3</span><span>Absolute output: pulse-width (duty cycle) signal</span></li>
      <li><span class="num">4</span><span>V2: magnetic sensor, factory-calibrated zero, marked by a notch</span></li>
      <li><span class="num">5</span><span>Disassembling it loses the zero, and it cannot be recalibrated</span></li>
      <li><span class="num">6</span><span>Two versions, two REVLib presets: check which one you have</span></li>
    </ul></div>''',
        "speak": "Version two adds a magnetic sensor and a factory calibrated zero position, marked by a notch in the case. Rev warns that disassembling it loses that zero, and it cannot be recalibrated. Rev sells two versions, with a different rev lib preset for each, so check which one your robot has.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Wiring to a SPARK MAX</h2><ul>
      <li><span class="num">1</span><span>Connects through the data port on top, with an adapter and a 6-pin JST cable</span></li>
      <li><span class="num">2</span><span>Absolute position: Absolute Encoder Adapter (REV-11-3326), default data port settings on current firmware</span></li>
      <li><span class="num">3</span><span>Incremental position and velocity: Alternate Encoder Adapter (REV-11-1881)</span></li>
      <li><span class="num">4</span><span>Alternate mode needs the SPARK in Alternate Encoder Mode, adapter switch on index</span></li>
    </ul></div>''',
        "speak": "On a spark max, the encoder connects through the data port on top of the controller, with a small adapter and a six pin cable. For absolute position, use the Absolute Encoder Adapter, which works with the data port's default settings on current firmware. For incremental position and velocity from the extra encoder, use the Alternate Encoder Adapter. Then the spark max must be set to Alternate Encoder Mode, with the switch on the adapter set to index.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Limits From REV</h2><ul>
      <li><span class="num">1</span><span>A SPARK MAX cannot give both incremental and absolute from one Through Bore Encoder</span></li>
      <li><span class="num">2</span><span>Limit switches and absolute encoder share the data port</span></li>
      <li><span class="num">3</span><span>The alternate encoder cannot be used with limit switches or an absolute encoder: REVLib throws an error</span></li>
      <li><span class="num">4</span><span>The SPARK MAX alternate encoder cannot handle high RPM loads</span></li>
      <li><span class="num">5</span><span>The SPARK Flex has an external encoder path without these limits</span></li>
    </ul></div>''',
        "speak": "Three limits from rev's pages, all of which affect your design. A spark max cannot give you both the incremental and the absolute signal from one Through Bore Encoder. Limit switches and the absolute encoder share the data port, and the alternate encoder cannot be used with limit switches or an absolute encoder.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Limits From REV</h2><ul>
      <li><span class="num">1</span><span>A SPARK MAX cannot give both incremental and absolute from one Through Bore Encoder</span></li>
      <li><span class="num">2</span><span>Limit switches and absolute encoder share the data port</span></li>
      <li><span class="num">3</span><span>The alternate encoder cannot be used with limit switches or an absolute encoder: REVLib throws an error</span></li>
      <li><span class="num">4</span><span>The SPARK MAX alternate encoder cannot handle high RPM loads</span></li>
      <li><span class="num">5</span><span>The SPARK Flex has an external encoder path without these limits</span></li>
    </ul></div>''',
        "speak": "Rev lib throws an error if you try. And the spark max alternate encoder cannot handle high R P M loads. The spark flex has an external encoder path without these limits, which is one reason rev lib has separate Spark Max and Spark Flex classes.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Using the Absolute Encoder</div>
    <pre class="code"><code>import com.revrobotics.spark.FeedbackSensor;
import com.revrobotics.spark.config.AbsoluteEncoderConfig;
import com.revrobotics.spark.config.SparkMaxConfig;

SparkMaxConfig config = new SparkMaxConfig();
config.absoluteEncoder.apply(AbsoluteEncoderConfig.Presets.REV_ThroughBoreEncoderV2);
config.closedLoop.feedbackSensor(FeedbackSensor.kAbsoluteEncoder);</code></pre>''',
        "speak": "The code side is short. This asks the spark to read the Through Bore Encoder's absolute signal and use it for closed loop feedback. The absolute encoder config applies the version two preset, and the closed loop's feedback sensor is set to the absolute encoder. Using the wrong preset gives wrong positions, because the two versions use different pulse timings. Lesson 42.2 shows the whole configuration flow.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Choosing: By Mechanism</h2><ul>
      <li><span class="num">1</span><span>Shooter flywheel, intake roller: speed. The NEO's own relative encoder</span></li>
      <li><span class="num">2</span><span>Drive wheels: speed and distance from a known start. Relative, reset when needed</span></li>
      <li><span class="num">3</span><span>Arm or wrist that must know its angle at boot: absolute (Through Bore)</span></li>
      <li><span class="num">4</span><span>Elevator: relative encoder plus a limit switch or hard stop to zero it (Lesson 41.4)</span></li>
    </ul></div>''',
        "speak": "How to choose. A shooter flywheel or intake roller needs speed, not position, so the knee-oh's own relative encoder is right. Drive wheels need speed and distance from a known start: relative, reset when needed. An arm or wrist that must know its angle at boot needs absolute. An elevator uses a relative encoder plus a limit switch or hard stop to zero it, which Lesson 41.4 covers.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Use Both</h2><ul>
      <li><span class="num">1</span><span>Absolute: where the mechanism is at power-on</span></li>
      <li><span class="num">2</span><span>Relative: fine resolution, takes over for control</span></li>
      <li><span class="num">3</span><span>Lesson 41.4: lining them up</span></li>
    </ul></div>''',
        "speak": "A common design uses both. The absolute encoder tells the code where the mechanism is at power on, and the relative encoder, which has fine resolution, takes over for control. Lesson 41.4 covers how to line them up.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Unplugging the NEO's encoder cable</span></li>
      <li><span class="num">2</span><span>Trusting a relative encoder after a power cycle</span></li>
      <li><span class="num">3</span><span>Absolute encoder on something that turns many times</span></li>
      <li><span class="num">4</span><span>Wrong Through Bore preset</span></li>
      <li><span class="num">5</span><span>Expecting a SPARK MAX to read both signals</span></li>
      <li><span class="num">6</span><span>Alternate encoder with limit switches or an absolute encoder</span></li>
    </ul></div>''',
        "speak": "The pitfalls. Unplugging the knee-oh's encoder cable. Trusting a relative encoder after a power cycle. Using an absolute encoder on something that turns many times. Using the wrong Through Bore preset. Expecting a spark max to read both signals from one Through Bore Encoder. And combining the alternate encoder with limit switches or an absolute encoder on a spark max.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Relative: change since reset, zero at power-on. Absolute: position within one rotation, valid at power-on</span></li>
      <li><span class="num">2</span><span>NEO encoder: motor rotations and motor RPM in REVLib 2027</span></li>
      <li><span class="num">3</span><span>Through Bore: incremental and absolute outputs; a SPARK MAX takes only one</span></li>
      <li><span class="num">4</span><span>Absolute works only if the mechanism turns less than once per encoder turn</span></li>
      <li><span class="num">5</span><span>Relative for velocity and re-zeroable mechanisms; absolute for position at power-on</span></li>
      <li><span class="num">6</span><span>Check the Through Bore version: one preset each</span></li>
    </ul></div>''',
        "speak": "Key takeaways. A relative encoder counts change since reset, and an absolute encoder reports position within one rotation, including at power on. The knee-oh's encoder reports motor rotations and motor R P M. The Through Bore Encoder has both outputs, but a spark max takes only one. Use relative for velocity, absolute when the mechanism must know where it is at power on, and check which Through Bore version you have.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>With a mentor, on a bench mechanism or the robot</span></li>
      <li><span class="num">2</span><span>Find the NEO's encoder cable; confirm both ends</span></li>
      <li><span class="num">3</span><span>Find the Through Bore label and its version</span></li>
      <li><span class="num">4</span><span>Find the data port and the adapter</span></li>
      <li><span class="num">5</span><span>Type AbsoluteEncoderConfig.Presets. in a scratch file</span></li>
      <li><span class="num">6</span><span>Write what each mechanism needs: speed, position-since-boot, or position-at-power-on</span></li>
    </ul></div>''',
        "speak": "Your turn. The lesson page has a checklist to try with a mentor. Find the knee-oh's encoder cable and confirm it is plugged in at both ends. Find the Through Bore Encoder's label and write down its version. Find the data port and the adapter on a spark max. In a scratch file, type absolute encoder config, dot presets, dot, and read the suggestions. And for each mechanism on the robot, write whether it needs speed, position since boot, or position at power on.",
    },
]
