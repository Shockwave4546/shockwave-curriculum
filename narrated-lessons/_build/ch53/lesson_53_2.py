import html as _h

EYEBROW = "Ch. 53 &middot; Control Fundamentals"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


FORMULA = """output = kP * error
       + kI * (sum of error * time)
       + kD * (change in error / time)"""

CREATE = """import org.wpilib.math.controller.PIDController;

PIDController controller = new PIDController(24.0, 0.0, 0.0);   // kP, kI, kD

double volts = controller.calculate(positionMeters, goalMeters);   // measurement, then setpoint"""

TOL = """controller.setTolerance(0.02);         // within 0.02 counts as at the setpoint
controller.setTolerance(0.02, 0.05);   // ...and slower than 0.05 per second

if (controller.atSetpoint())
{
    // arrived
}"""

WRAP = """PIDController turret = new PIDController(1.0, 0.0, 0.0);
turret.enableContinuousInput(-180.0, 180.0);

double volts = turret.calculate(170.0, -170.0);   // 20.0, not -340.0"""

SAFE = """controller.setIntegratorRange(-1.0, 1.0);   // I term adds at most 1.0 (the default)
controller.setIZone(0.05);                  // I works only when error is within 0.05
controller.reset();                         // forget the sum and previous error"""

SUB = """private final PIDController feedback = new PIDController(24.0, 0.0, 0.0);

// in the constructor
feedback.setTolerance(0.02);

// when a command that uses the controller starts
feedback.reset();

// every loop, inside runControl()
double volts = Math.clamp(feedback.calculate(inputs.positionMeters, goalMeters), -12.0, 12.0);"""

BEATS = [
    {"screen": _title("PID", "P for the present, I for the past, D for the rate of change"),
     "speak": "Lesson fifty-three point one ended with a proportional controller that comes close but stops short, and that oscillates if its gain is too high. P I D adds two more terms to fix those problems. This lesson explains what each term does in plain words, then teaches the Wpilib class that does the arithmetic for you, including tolerances, wrap-around angles and the integral safeguards. Finding good gain values is the next lesson."},
    {"screen": _bul("The Road Ahead", ["Three terms, added together", "The PIDController class and its units", "Knowing when you are there", "Angles that wrap around", "The I term and windup", "The D term and its kick"]),
     "speak": "Here is the plan. Three terms, added together. The P I D controller class and the units of its gains. How to know when the mechanism has arrived. Angles that wrap around. The I term and windup. And the D term and its kick. At the end, we put the pieces together the way the lesson forty-four point one subsystem does."},
    {"screen": _bul("Assumed From Earlier", ["Lesson 53.1: error, setpoint, proportional control", "Lesson 44.1: the elevator subsystem with a PIDController", "Lessons 35.1 and 33.1: the 20 ms loop, Rotation2d", "All gains here are made-up examples"]),
     "speak": "This lesson assumes lesson fifty-three point one on error and proportional control, lesson forty-four point one, the elevator subsystem that already uses a P I D controller, and lessons thirty-five point one and thirty-three point one, on the robot loop and rotation two d. All the gains are made-up examples."},
    {"screen": _bul("Three Terms, Added Together", ["P, proportional: the error right now. A spring", "I, integral: the error added up over time. A memory", "D, derivative: how fast the error is changing. A damper, like a door closer", "All three are built from the error: setpoint minus measurement"]),
     "speak": "A P I D controller computes its output as the sum of three terms, each built from the error. P, proportional, uses the error right now: the farther away, the harder I push. It is like a spring. I, integral, uses the error added up over time: I have been short for a while, so push harder. It is a memory that grows while a gap stays open. D, derivative, uses how fast the error is changing: I am approaching fast, so ease off. It is a damper, like a door closer."},
    {"screen": _code("The Formula", FORMULA),
     "speak": "Written as a formula, with the three gains k P, k I and k D: the output is k P times the error, plus k I times the sum of the error over time, plus k D times the change in error over time. Wpilib's guide describes the same thing this way: the P term drives the position error to zero, the D term drives the velocity error to zero, and the I term drives the total accumulated error to zero."},
    {"screen": _bul("Integral Gain: Reach for It Last", ["WPILib's guide: integral gain is generally not recommended for FRC", "Most mechanisms need no I term", "One that seems to need it usually has an inaccurate feedforward (Lesson 53.4)", "Learn what I does, and use it last"]),
     "speak": "The same guide gives advice that surprises many teams: integral gain is generally not recommended for F R C use. Most mechanisms need no I term at all, and a mechanism that seems to need one usually has a feedforward that is not accurate enough, which lesson fifty-three point four covers. Learn what I does, and reach for it last."},
    {"screen": _code("The PIDController Class", CREATE),
     "speak": "Wpilib's P I D controller lives in org dot wpilib dot math dot controller, next to the bang bang controller. You create one with the three gains, here twenty-four, zero and zero, and call calculate every loop. The measurement comes first, then the setpoint. This is the same call lesson forty-four point one used inside run control."},
    {"screen": _bul("Four Facts About PIDController", ["It does not clamp: calculate returns the raw sum; you clamp to 12 V", "It expects one call per period, 0.02 s by default", "Gains must not be negative: the constructor throws IllegalArgumentException", "Gains can change while it runs: setP, setI, setD, setPID"]),
     "speak": "Four facts. One, it does not clamp. Calculate returns the raw sum of the three terms, so if the output must stay inside what the plant accepts, twelve volts here, you clamp it yourself. Two, it expects regular calls, once per period, which defaults to point zero two seconds. Three, gains must not be negative. The constructor throws an illegal argument exception. If a mechanism pushes the wrong way, fix its direction or invert the output, not the gain. Four, gains can change while it runs, for tuning."},
    {"screen": _bul("Units of a Gain", ["A gain is a unit converter: output units per error unit", "kP: volts per meter. Example 24.0", "kI: volts per (meter times second). Example 20.0", "kD: volts per (meter per second). Example 0.5", "Time is in seconds; if the units change, the gains change"]),
     "speak": "A gain is a unit converter. Its units are output units per error unit. For an elevator controlled in volts, with the position in meters: k P is volts per meter, for example twenty-four. k I is volts per meter times second, for example twenty. k D is volts per meter per second, for example point five. The time in the I and D terms is in seconds. A gain tuned for meters is wrong if you later give the controller centimeters, or if the volts become a duty cycle between minus one and one."},
    {"screen": _code("Knowing When You Are There", TOL),
     "speak": "You often need to know whether the mechanism has arrived, to end a command or to allow a shot. Tell the controller what counts as close enough with set tolerance. One argument sets a position tolerance. A second argument also requires moving slower than a speed. Then at setpoint answers true or false."},
    {"screen": _bul("Tolerance Details", ["Default tolerance is 0.05 in YOUR units: 5 cm for meters, almost nothing for RPM", "The check is strictly less than the tolerance", "atSetpoint() is false until calculate has run at least once", "getError() and getErrorDerivative() report the loop's state", "Position tolerance only: speed tolerance is infinite"]),
     "speak": "Some details. The default tolerance is point zero five in your measurement units, which is five centimeters for an elevator in meters and almost nothing for a flywheel in R P M, so always set it. The check is strictly less than the tolerance. At setpoint is false until calculate has been called at least once. Get error and get error derivative report what the controller sees. If you give only a position tolerance, the speed tolerance is infinite, so a mechanism flying past the goal counts as there. Give both when that matters."},
    {"screen": _bul("Angles That Wrap Around", ["A turret at 170 degrees, goal -170 degrees", "Ordinary error: -170 - 170 = -340, nearly a full turn the long way", "Real gap: 20 degrees the short way", "enableContinuousInput tells the controller the two ends are the same point"]),
     "speak": "A turret, or a swerve module's steering angle, is measured on a circle, where one hundred eighty degrees and minus one hundred eighty are the same place. Suppose a turret sits at one hundred seventy degrees and the goal is minus one hundred seventy. The ordinary error is minus three hundred forty, which tells the turret to spin almost a full turn the long way round, when the real gap is twenty degrees the short way. Enable continuous input tells the controller the two ends of the range are the same point."},
    {"screen": _code("Continuous Input", WRAP),
     "speak": "In code, create the controller, then call enable continuous input with minus one eighty and one eighty. Now calculating from one seventy to minus one seventy gives twenty, not minus three hundred forty. The controller always chooses the shorter way. Lesson thirty-three point one's rotation two d does the same wrapping for angles you hold as objects."},
    {"screen": _bul("Continuous Input: A Warning", ["Only on a mechanism that can really turn without limit", "A turret whose wires would twist, or an arm with a hard stop: do NOT enable it", "It would take the short way straight through the stop", "Use it for a wheel angle or a gyro heading"]),
     "speak": "Wpilib's guide adds a warning: only enable it on a mechanism that really can turn without limit. A turret whose wires would twist, or an arm with a hard stop, must not be told to go the short way through a stop. Use it for a wheel angle or a gyro heading, and leave it off for anything with a travel limit."},
    {"screen": _bul("The I Term and Windup", ["I keeps adding the error while a gap stays open", "If the mechanism cannot move, the sum grows and grows", "When it is free, it shoots far past the setpoint while the sum unwinds", "This is integral windup"]),
     "speak": "The I term keeps adding up the error while a gap stays open, so it can push a mechanism the last bit the P term cannot. That is also its danger. If the mechanism cannot move, because a hand holds it, it is jammed, or it has hit a stop, the error does not shrink, and the sum grows and grows. The moment the mechanism is free it shoots far past the setpoint while the sum slowly unwinds. This is integral windup."},
    {"screen": _bul("Practice Elevator Numbers", ["Goal 0.5 m; about 0.5 V needed just to hold against gravity", "kP 24, no I: settles at 0.478 m, about 2 cm short", "Add kI 20: 0.499 m after 6 s, a small overshoot to 0.516 m", "Hold the carriage for 1.5 s, then release, with kP 24 and kI 20"]),
     "speak": "To see it, use a practice elevator with example constants. Its goal is half a meter, and it needs about half a volt just to hold itself up against gravity. With k P of twenty-four and no I term, it settles at point four seven eight meters, about two centimeters short. That is the steady-state error from lesson fifty-three point one. Adding k I of twenty removes the gap, slowly: point four nine nine meters after six seconds, with a small overshoot to point five one six on the way. Now hold the carriage at the bottom for the first one and a half seconds, then let it go."},
    {"screen": _bul("Highest Position After Release", ["Default (I adds at most 1.0, here 1.0 V): 0.516 m", "Integrator range widened to plus or minus 6 V: 0.688 m", "setIZone(0.05): 0.500 m"]),
     "speak": "These are the highest positions reached afterward, with the same gains and different safeguards. With wpilib's default, where the I term may contribute at most one volt, the peak is point five one six meters. With the integrator range widened to plus or minus six volts, windup sends it to point six eight eight. With an I zone of point zero five, the peak is exactly point five hundred."},
    {"screen": _code("Three Safeguards", SAFE),
     "speak": "The P I D controller has three safeguards. Set integrator range limits how much the I term can contribute, in the controller's output units. The default is plus or minus one point zero, which is one volt here, but the entire output range for a controller that works in duty cycle. Set I zone disables the I term, and clears the sum, whenever the error is bigger than the zone, so I only works in the final approach. It is off by default. And reset forgets the sum and the previous error."},
    {"screen": _bul("When to Call reset()", ["For a controller that was switched off and is switched on again", "So old memory does not leak into the new move", "Call it when a command that uses the controller starts"]),
     "speak": "Reset is for a controller that was switched off and is switched on again, so old memory does not leak into the new move. Call it when a command that uses the controller starts."},
    {"screen": _bul("The D Term and Its Kick", ["The very first calculate has no previous error: it uses zero", "PIDController(2.0, 0.0, 0.1): calculate(0.0, 1.0) returns 7.0", "P is 2.0; D is 0.1 * 1.0 / 0.02 = 5.0", "Second call, measurement 0.5: returns -1.5", "A setpoint jump kicks the same way"]),
     "speak": "The D term reacts to the change in error, which makes it sensitive in two ways. First, the controller's very first calculate has no previous error, so it uses zero, and the D term sees the whole error arrive in one twenty millisecond pass. With gains two, zero and point one, a first call with measurement zero and setpoint one returns seven. The P term is two, and the D term is point one times one, divided by point zero two, which is five. A second call with the measurement at point five returns minus one point five, because D pushes backward. A setpoint jump kicks the same way."},
    {"screen": _bul("D Amplifies Noise", ["Motion profiles smooth the setpoint (next chapter, Beyond Raw PID)", "Noise looks like fast change", "An encoder jump of 0.2 degrees in one pass: 10 degrees per second", "With kD 0.1, that is a full volt from noise alone", "Keep kD as small as works"]),
     "speak": "This kick is one reason motion profiles, which smooth the setpoint, exist. They are the first lesson of the next chapter. Second, noise looks like fast change. An encoder that jumps by point two degrees for one pass makes the error derivative point two divided by point zero two, which is ten degrees per second, and with k D of point one that is a full volt of output from noise alone. Keep k D as small as works."},
    {"screen": _code("A PIDController in Its Subsystem", SUB),
     "speak": "Put the pieces together as the lesson forty-four point one subsystem does. One controller held in a field. A tolerance set once in the constructor. A reset when a command starts. And every loop, the output is clamped between minus twelve and twelve before it reaches the motor. Math dot clamp needs Java twenty-one or newer, and this course targets Java twenty-five."},
    {"screen": _bul("Common Pitfalls (1)", ["Forgetting that PIDController does not clamp", "Leaving the default tolerance of 0.05", "Calling atSetpoint() before calculate", "Calling calculate irregularly", "Using a negative gain to fix a backward mechanism"]),
     "speak": "Pitfalls. Forgetting that the P I D controller does not clamp. The output can be hundreds of volts for a large error. Leaving the default tolerance, which is in your own units. Calling at setpoint before calculate. Calling calculate irregularly, since the I and D terms assume one call per period. And using a negative gain to fix a backward mechanism. Correct the direction, or invert the output, instead."},
    {"screen": _bul("Common Pitfalls (2)", ["Enabling continuous input on a mechanism with a hard limit", "Adding I to fix a missing feedforward", "Forgetting that the integrator range is in output units", "Not resetting a controller that was switched off"]),
     "speak": "More pitfalls. Enabling continuous input on a mechanism with a hard limit. Adding I to fix a missing feedforward; fix the feedforward first. Forgetting that the integrator range is in output units, so plus or minus one means one volt for a volts controller and the whole range for a duty-cycle one. And not resetting a controller that was switched off, so old memory leaks into the new move."},
    {"screen": _bul("Key Takeaways", ["Output = kP times error + kI times accumulated error + kD times its rate: spring, memory, damper", "new PIDController(kP, kI, kD); calculate(measurement, setpoint); no clamp; negative gain throws", "Gain units are output per error unit, with seconds in I and D", "setTolerance and atSetpoint; enableContinuousInput only without a travel limit", "Windup: integrator range, setIZone, reset(); most mechanisms need no I", "D kicks on the first call and amplifies noise: keep it small"]),
     "speak": "Takeaways. P I D output is k P times the error, plus k I times the accumulated error, plus k D times the error's rate: a spring, a memory and a damper. Call calculate with the measurement first, once per loop. It does not clamp, and a negative gain throws. Gain units are output per error unit. Set the tolerance, and use continuous input only on a mechanism with no travel limit. Defend against windup with the integrator range, I zone and reset, and remember most F R C mechanisms need no I term. The D term kicks on the first call and amplifies noise, so keep it small."},
    {"screen": _bul("Try It Yourself", ["Elevator project in simulation, scratch changes only", "Add feedback.setTolerance(0.02) in the constructor", "Print feedback.getError() rarely while the move runs", "Try kD 0.5: sooner or later? jumpy error?", "Try a negative gain and read the IllegalArgumentException", "Restore with git restore"]),
     "speak": "The lesson page has steps, in the elevator project in simulation. They were not run when the lesson was written, so tell a mentor if a name differs. Add a tolerance in the constructor. Print the error rarely while the move command runs, and watch it shrink. Try a k D of point five and see whether the elevator arrives sooner and whether the error looks jumpy. Try a negative gain and read the illegal argument exception. Then discard your changes with git restore."},
]
