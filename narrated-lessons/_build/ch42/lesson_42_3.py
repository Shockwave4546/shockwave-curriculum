BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 42 &middot; Vendor Libraries: REV SPARK</div>
      <h1>Open-Loop and Closed-Loop Control</h1>
      <p class="scr-sub">Say how hard to push, or say what result you want.</p>
    </div>''',
        "speak": "There are two ways to tell a motor what to do. Open loop says how hard to push, like holding a gas pedal at one angle. In closed loop you say what result you want, and a controller keeps adjusting the push until the sensor reports it, like cruise control holding a speed. A spark can do both, and its controller runs on the spark itself. Lesson forty-two point three is short on tuning, which chapters fifty-three and fifty-four cover.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Open loop: throttle and voltage</span></li>
      <li><span class="num">2</span><span>Closed loop: setpoint, gains, control types</span></li>
      <li><span class="num">3</span><span>Units, slots, feedforward</span></li>
      <li><span class="num">4</span><span>MAXMotion, and checking arrival</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Open loop with throttle and voltage. Closed loop with a setpoint, gains and control types. Units, and why you convert with the gear ratio. Slots and feedforward. Max motion. And how to check whether the mechanism got there.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Open Loop: Throttle or Voltage</div>
    <pre class="code"><code>spark.setThrottle(0.3);   // 30 percent of the available voltage
spark.setVoltage(6.0);    // 6 volts</code></pre>''',
        "speak": "Two calls command a spark without any sensor. Set throttle takes a duty cycle from minus one, full reverse, to one, full forward. The voltage the motor sees is that fraction of the battery voltage, so the same point five pushes harder on a fresh battery than on a sagging one. Set voltage takes volts, and rev's note says the spark holds the requested voltage itself, so it stays the same as the battery sags.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When Open Loop Is Right</h2><ul>
      <li><span class="num">1</span><span>The Mechanism pattern from Chapter 37 uses setThrottle or setVoltage for open-loop actions</span></li>
      <li><span class="num">2</span><span>Good for: an intake roller, a feeder, a drive motor under joystick control</span></li>
      <li><span class="num">3</span><span>Not for a precise speed or position</span></li>
    </ul></div>''',
        "speak": "The mechanism pattern from chapter thirty-seven uses set throttle or set voltage for open loop actions such as running a roller. Open loop is the right choice for things that do not need a precise speed or position: an intake roller, a feeder, a drive motor that a driver controls with a joystick.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Closed Loop: Three Parts</h2><ul>
      <li><span class="num">1</span><span>A feedback sensor: the primary encoder by default, or the absolute encoder</span></li>
      <li><span class="num">2</span><span>Gains: P, I and D react to the error, set with pid(p, i, d)</span></li>
      <li><span class="num">3</span><span>A setpoint, sent from your code with the closed-loop controller</span></li>
      <li><span class="num">4</span><span>Error: the setpoint minus the sensor reading</span></li>
    </ul></div>''',
        "speak": "For a mechanism that must reach a position or hold a speed, you give the spark a setpoint and a controller to chase it. Three parts. A feedback sensor, which tells the controller what is really happening: by default the built-in encoder, or the absolute encoder. Gains, which say how strongly to react to the error, the difference between the setpoint and the sensor. The standard set is P, I and D. And a setpoint, sent from your code.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Configuring and Commanding Closed Loop</div>
    <pre class="code"><code>SparkMaxConfig config = new SparkMaxConfig();
config.closedLoop
    .feedbackSensor(FeedbackSensor.kPrimaryEncoder)
    .pid(0.05, 0.0, 0.0)
    .outputRange(-0.5, 0.5);
spark.configure(config, ResetMode.kResetSafeParameters, PersistMode.kPersistParameters);

SparkClosedLoopController controller = spark.getClosedLoopController();
controller.setSetpoint(10.0, ControlType.kPosition);</code></pre>''',
        "speak": "Here is the whole thing. In the config, choose the feedback sensor, set the P I D gains, and cap the output range. Send the config. Then get the closed loop controller from the spark and call set setpoint, with a value and a control type. The output range caps the power the controller may use, which is a good safety limit for the first run. The numbers are examples, not tuned values.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Control Types and Units</h2><ul>
      <li><span class="num">1</span><span>kDutyCycle: -1 to 1</span></li>
      <li><span class="num">2</span><span>kVoltage: volts</span></li>
      <li><span class="num">3</span><span>kPosition: rotations of the feedback sensor</span></li>
      <li><span class="num">4</span><span>kVelocity: RPM of the feedback sensor</span></li>
      <li><span class="num">5</span><span>kCurrent: amps</span></li>
      <li><span class="num">6</span><span>kMAXMotionPositionControl: rotations, with a profile</span></li>
      <li><span class="num">7</span><span>kMAXMotionVelocityControl: RPM, with a profile</span></li>
    </ul></div>''',
        "speak": "What the setpoint means depends on the control type, and rev lib twenty twenty-seven uses fixed units. Duty cycle is minus one to one. Voltage is volts. Position is rotations of the feedback sensor. Velocity is R P M. Current is amps. And the two max motion types take rotations and R P M, with a motion profile.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Units: Motor Rotations, Not Mechanism Units</h2><ul>
      <li><span class="num">1</span><span>2027 removed conversion factors</span></li>
      <li><span class="num">2</span><span>A position setpoint is in rotations of the feedback sensor: motor rotations, for the built-in encoder</span></li>
      <li><span class="num">3</span><span>Convert with the gear ratio in your own code (Chapter 34)</span></li>
      <li><span class="num">4</span><span>Gains are tied to the gear ratio: change the gearbox, re-tune</span></li>
    </ul></div>''',
        "speak": "Rev lib twenty twenty-seven removed the conversion factors that earlier versions had. A position setpoint is in rotations of the feedback sensor, so for the built-in encoder, rotations of the motor. Your mechanism probably thinks in degrees, meters or wheel R P M, so you convert, with the gear ratio, in your own code. Chapter thirty-four gave you the tools.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Converting an Arm Angle</div>
    <pre class="code"><code>import static org.wpilib.units.Units.Rotations;
import org.wpilib.units.measure.Angle;

private static final double GEAR_RATIO = 25.0;   // motor turns per arm turn

public void setArmAngle(Angle angle)
{
    double motorRotations = angle.in(Rotations) * GEAR_RATIO;
    controller.setSetpoint(motorRotations, ControlType.kPosition);
}</code></pre>''',
        "speak": "For an arm with a twenty-five to one gearbox, the gear ratio is twenty-five motor turns per arm turn. The method takes an angle, converts it to rotations, multiplies by the gear ratio, and sends that as a position setpoint. An arm raised a quarter turn, ninety degrees, needs point two five times twenty-five, or six point two five rotations of the motor. The same idea works for speed, using angular velocity in R P M. Gains are in these units too, so change the gearbox and you re-tune.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">PID Slots</div>
    <pre class="code"><code>config.closedLoop.pid(0.05, 0.0, 0.0, ClosedLoopSlot.kSlot0);
config.closedLoop.pid(0.0002, 0.0, 0.0, ClosedLoopSlot.kSlot1);

controller.setSetpoint(3000.0, ControlType.kVelocity, ClosedLoopSlot.kSlot1);</code></pre>''',
        "speak": "A spark has four sets of gains, called slots, slot zero through slot three. A slot lets one motor behave differently for different jobs, such as one set of gains for position and another for velocity. Every gain method takes an optional slot, and so does set setpoint. Here, slot zero has position gains, slot one has velocity gains, and the velocity command asks for slot one. Without a slot argument, slot zero is used.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Feedforward</h2><ul>
      <li><span class="num">1</span><span>PID reacts to error; feedforward guesses the output needed before there is error</span></li>
      <li><span class="num">2</span><span>kS: volts to get moving (static friction)</span></li>
      <li><span class="num">3</span><span>kV: volts per RPM</span></li>
      <li><span class="num">4</span><span>kA: volts per unit of acceleration (MAXMotion)</span></li>
      <li><span class="num">5</span><span>kG: constant gravity term for an elevator</span></li>
      <li><span class="num">6</span><span>kCos and kCosRatio: gravity for an arm, scaled by the cosine of its angle (encoder reads 0 when horizontal)</span></li>
    </ul></div>''',
        "speak": "P I D reacts to error. Feedforward guesses the output needed before there is any error, which makes the controller's job smaller. Rev lib has a feed forward sub config with gains in volts. K S is the volts needed just to get moving. K V is volts per R P M. K A is volts per unit of acceleration, used by max motion. K G is a constant gravity term for an elevator. K cos is a gravity term for an arm, scaled by the cosine of its angle.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Setting Feedforward</div>
    <pre class="code"><code>config.closedLoop.feedForward
    .kS(0.1)
    .kV(0.002);</code></pre>''',
        "speak": "Setting feedforward is a short chain on the feed forward sub config. Here, k S point one and k V point zero zero two. You can also pass a one time feedforward in volts with the setpoint, from the four argument form of set setpoint. These are, again, example numbers. Tuning them is chapter fifty-four's job.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">MAXMotion</div>
    <pre class="code"><code>config.closedLoop.maxMotion
    .cruiseVelocity(4000.0)
    .maxAcceleration(8000.0)
    .allowedProfileError(0.05);

controller.setSetpoint(12.0, ControlType.kMAXMotionPositionControl);</code></pre>''',
        "speak": "A controller that jumps to a new position setpoint accelerates as hard as it can. Max motion is rev's motion profile: the spark itself plans a smooth path with a cruise speed and an acceleration limit, which spares the mechanism and the battery. You set the profile in the config, then ask for the max motion position control type. The cruise velocity is in R P M, the acceleration in R P M per second, and the allowed profile error in rotations.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">MAXMotion Notes</h2><ul>
      <li><span class="num">1</span><span>Position mode is trapezoidal only for now</span></li>
      <li><span class="num">2</span><span>REVLib 2026 removed the older SmartMotion in favor of MAXMotion</span></li>
    </ul></div>''',
        "speak": "Rev lib's position mode is trapezoidal only for now. Rev lib twenty twenty-six removed the older smart motion in favor of max motion.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Checking Whether It Got There</div>
    <pre class="code"><code>boolean arrived = controller.isAtSetpoint().get();
double target = controller.getSetpoint().get();</code></pre>''',
        "speak": "The controller can report its own state, using the signal type you will meet in lesson forty-two point four. Is at setpoint says whether it arrived, and get setpoint says the target. A mechanism whose encoder wraps, such as a turret on an absolute encoder, also needs position wrapping turned on in the closed loop config, with an input range, so the controller takes the short way around. Chapters fifty-three and fifty-four cover that and the rest of tuning.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>A position setpoint in mechanism units</li>
      <li><span class="check">!</span>Starting closed loop before checking encoder direction and zero</li>
      <li><span class="check">!</span>Running with no output limit</li>
      <li><span class="check">!</span>Re-using gains after the gearbox changes</li>
      <li><span class="check">!</span>Thinking setThrottle compensates for the battery</li>
      <li><span class="check">!</span>Copying setReference, conversion factors or SmartMotion</li>
    </ul></div>''',
        "speak": "Six pitfalls. Giving a position setpoint in mechanism units: it is in sensor rotations, so convert with the gear ratio. Starting closed loop before the encoder's direction and zero are checked, since a backwards encoder pushes away from the target. Running with no output limit. Re-using gains after the gearbox changes. Thinking set throttle compensates for the battery; it does not, so use set voltage for a consistent voltage. And copying set reference, conversion factors or smart motion from older examples.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Open loop sets how hard to push; closed loop chases a target using a sensor</li>
      <li><span class="check">&#10003;</span>The SPARK runs the controller: configure sensor, PID and output range, then setSetpoint(value, ControlType)</li>
      <li><span class="check">&#10003;</span>2027 units are fixed: rotations and RPM, so convert with the gear ratio</li>
      <li><span class="check">&#10003;</span>Four PID slots; gain methods and setSetpoint accept a ClosedLoopSlot</li>
      <li><span class="check">&#10003;</span>Feedforward gains are in volts; MAXMotion is a trapezoidal profile on the SPARK</li>
      <li><span class="check">&#10003;</span>Use outputRange for early runs; tuning is Chapters 53 and 54</li>
    </ul></div>''',
        "speak": "To recap. Open loop sets how hard to push, closed loop chases a target. The spark runs the controller: you configure the sensor, gains and an output range, then send a setpoint. Units are fixed, rotations and R P M, so you convert with the gear ratio. There are four P I D slots. Feedforward gains are in volts, and max motion is a trapezoidal profile on the spark. Keep early runs safe with output range, and leave real tuning to chapters fifty-three and fifty-four.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Write setArmAngle with GEAR_RATIO = 25.0 in a scratch class; build</span></li>
      <li><span class="num">2</span><span>On paper: 45, 90 and 180 degrees give 3.125, 6.25 and 12.5 rotations</span></li>
      <li><span class="num">3</span><span>Change the ratio to 10.0: 90 degrees gives 2.5. The same gains would now be wrong</span></li>
      <li><span class="num">4</span><span>Hover over ControlType: which two use MAXMotion?</span></li>
      <li><span class="num">5</span><span>Find how many ClosedLoopSlot slots exist (four); when would you want two sets of gains?</span></li>
      <li><span class="num">6</span><span>Ask a mentor which of your team's mechanisms use the SPARK controller</span></li>
      <li><span class="num">7</span><span>Do not commit or run on a robot</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Write the set arm angle method and build it. On paper, work out motor rotations for forty-five, ninety and one hundred eighty degrees at twenty-five to one: three point one two five, six point two five, and twelve point five. Change the ratio to ten and notice the same gains would now be wrong. Look up control type and slots, and ask a mentor which mechanisms use the spark's controller. Do not commit or run on a robot.",
    },
]
