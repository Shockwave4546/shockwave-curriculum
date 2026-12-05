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


FLYWHEEL = """class Flywheel
{
    private static final double DT = 0.02;
    private static final double RPM_PER_VOLT = 480.0;
    private static final double TIME_CONSTANT_SECONDS = 0.4;

    private final double loadRpm;
    private double rpm = 0.0;

    Flywheel(double loadRpm) { this.loadRpm = loadRpm; }

    double rpm() { return rpm; }

    void step(double volts)   // once per 20 ms loop
    {
        double limited = Math.max(-12.0, Math.min(12.0, volts));
        double steadyRpm = Math.max(0.0, limited * RPM_PER_VOLT - loadRpm);
        rpm += (steadyRpm - rpm) * (DT / TIME_CONSTANT_SECONDS);
    }
}"""

LOOP = """setpoint --> (+) --> error --> controller --> output --> plant --> measurement
              ^ (-)                                                   |
              +-------------------------------------------------------+"""

BANG = """BangBangController controller = new BangBangController();

Flywheel flywheel = new Flywheel(0.0);
for (int step = 0; step < 150; step++)
{
    double output = controller.calculate(flywheel.rpm(), 3000.0);  // 1.0 or 0.0
    flywheel.step(output * 12.0);                                  // 1.0 means 12 V
}"""

PROP = """private static final double KP_VOLTS_PER_RPM = 0.05;

double error = 3000.0 - flywheel.rpm();
flywheel.step(KP_VOLTS_PER_RPM * error);"""

BEATS = [
    {"screen": _title("Why Feedback?", "Open loop, closed loop, bang-bang and proportional control"),
     "speak": "You want a shooter wheel to spin at three thousand R P M. The simplest plan is to give the motor six volts and hope. That works on the day you test it, with a fresh battery and nothing touching the wheel. Then a game piece enters the wheel, the battery sags, the gearbox warms up, and the wheel is no longer at three thousand. This chapter is the fix: a program that looks at what the mechanism is really doing, and keeps correcting."},
    {"screen": _bul("The Road Ahead", ["Open loop: command and hope", "Closed loop: measure, compare, correct", "The words: plant, setpoint, error, output", "Bang-bang control", "Proportional control", "Where the chapter goes next"]),
     "speak": "Here is the plan for this first lesson. Open loop, where you command and hope. Closed loop, where you measure, compare and correct. The words every control guide uses. Then the two simplest controllers: bang-bang, and proportional. We finish with a map of where the rest of the chapter goes, which is the P I D controller, tuning, feedforward, and the same idea running inside the spark."},
    {"screen": _bul("Assumed From Earlier", ["Lessons 44.1 and 45: a PIDController and a feedforward in a subsystem", "Lesson 42.3: sending a setpoint to a SPARK", "The flywheel here is made up, and runs in plain Java", "All numbers are examples"]),
     "speak": "Chapters forty-four and forty-five already used a P I D controller and a feedforward as parts of a subsystem, and lesson forty-two point three sent a setpoint to a spark. Here you find out why those pieces exist, using a made-up flywheel you can run in plain Java. Every number in this lesson is an example, not a value from a real robot."},
    {"screen": _bul("Open Loop: Command and Hope", ["Open loop: the controller picks an output and never checks the result", "setThrottle and setVoltage say how hard to push, not how fast to go", "Fine for an intake roller", "Poor for a shooter, an arm that must stop at an angle, or an elevator that must reach a height"]),
     "speak": "Open loop means the controller decides an output and never checks the result. Lesson forty-two point three used open loop whenever it called set throttle or set voltage. Those calls say how hard to push, not how fast the mechanism should go. That is fine where precision does not matter, such as an intake roller. It is a poor choice for a shooter, an arm that must stop at an angle, or an elevator that must reach a height."},
    {"screen": _code("The Practice Flywheel", FLYWHEEL),
     "speak": "Here is the practice flywheel that this chapter's exercises use. Its numbers are made up. More volts make it spin faster, up to four hundred eighty R P M for each volt. A load, such as a game piece rubbing, takes some speed away. The step method is called once per twenty millisecond loop, clamps the volts to plus or minus twelve, and moves the speed a little toward where that voltage would settle."},
    {"screen": _bul("Same Push, Different Speeds", ["Run 6.0 V for 150 loops, which is 3 seconds", "No load: 2879 RPM", "300 RPM load: 2579 RPM", "Neither is the 3000 RPM we wanted"]),
     "speak": "Run it open loop for one hundred fifty loops, which is three seconds, at six volts. With no load it reaches two thousand eight hundred seventy-nine R P M. With a load that takes three hundred R P M away, it reaches two thousand five hundred seventy-nine. The same six volts gave two different speeds, and neither is the three thousand we wanted. Open loop cannot tell the difference, because nothing in it ever looks at the speed."},
    {"screen": _bul("Closed Loop: Measure, Compare, Correct", ["Measure what the mechanism is doing, with an encoder (Lesson 41.3)", "Compare it with what you want", "Correct: choose an output that should shrink the difference", "Every pass of the robot loop, 20 ms"]),
     "speak": "Closed loop, also called feedback control, adds a sensor. Every pass of the robot loop the controller does three things. One: measure what the mechanism is doing, with an encoder. Two: compare that with what you want. Three: correct, by choosing an output that should shrink the difference."},
    {"screen": _bul("The Words", ["Plant: the thing being controlled, such as the flywheel", "Setpoint: what you want, 3000 RPM (also reference or goal)", "Measurement: what the sensor says, 2879 RPM", "Error: setpoint minus measurement, 3000 - 2879 = 121 RPM", "Output: what the controller tells the plant, in volts"]),
     "speak": "Five words, worth learning once. The plant is the thing being controlled: the mechanism and its motor. The setpoint is what you want, also called the reference or the goal. The measurement is what the sensor says you have. The error is the setpoint minus the measurement: three thousand minus two thousand eight hundred seventy-nine is one hundred twenty-one R P M. And the output is what the controller tells the plant to do, which in this course is volts."},
    {"screen": _code("The Loop", LOOP),
     "speak": "Here is the picture. The measurement comes back around and is subtracted from the setpoint. That gives the error, which goes to the controller, then the plant, and out comes a new measurement. Feedback that subtracts like this is called negative feedback, and it is what pushes the error toward zero."},
    {"screen": _bul("Two Details That Matter", ["Error = setpoint minus measurement: too slow means a positive error and more output", "calculate(measurement, setpoint): measurement FIRST", "Swapped, the sign flips and the controller pushes the wrong way", "Error is in setpoint units; output is in volts; a gain converts between them"]),
     "speak": "Two details matter more than they look. First, the sign. When the wheel is too slow, the error is positive and the output should increase. Wpilib's controllers take the measurement first, then the setpoint. Swapping them flips the sign, and the controller pushes the wrong way. Second, units. The error is in the units of the setpoint, like R P M. The output is in volts. The number that turns one into the other is called a gain."},
    {"screen": _bul("Bang-Bang Control", ["Too slow: push as hard as you can; fast enough: stop pushing", "BangBangController in org.wpilib.math.controller", "No gains, nothing to tune", "calculate returns 0 or 1, not volts: multiply by 12"]),
     "speak": "The simplest controller is bang-bang. If the wheel is too slow, push as hard as you can. If it is fast enough, stop pushing. The output is only ever fully on or fully off. Wpilib has a class for it called bang bang controller. It has no gains, so nothing to tune. Notice that calculate returns zero or one, not volts, so the code multiplies by twelve to make volts."},
    {"screen": _code("Bang-Bang on the Flywheel", BANG),
     "speak": "Here it is on the practice flywheel. Each loop, calculate gets the measurement first and the setpoint second. The result is one point zero below the setpoint, otherwise zero. Multiplying by twelve turns that into volts for the step method. The controller is asymmetric: it never pushes in reverse, so it does not try to slow down an over-speeding wheel. It just stops pushing and lets friction do the work."},
    {"screen": _bul("Bang-Bang: Where It Works", ["Very good for the speed of heavy, high-inertia flywheels; poor on almost anything else", "A bang-bang arm would slam back and forth", "Set the motor controller to coast mode first; brake mode causes violent oscillation", "Chatter can loosen bolts and stress gearboxes"]),
     "speak": "Wpilib's documentation gives two warnings. Bang-bang works very well for the velocity of heavy, high-inertia mechanisms such as a shooter flywheel, and poorly on almost anything else. A bang-bang arm would slam back and forth. And set the motor controller to coast mode first, because brake mode would fight the controller and cause violent oscillation. The constant on and off cycling can also loosen bolts and stress gearboxes, which is why it is used on flywheels and almost nowhere else."},
    {"screen": _bul("Bang-Bang: What It Does", ["Reaches the target and holds it with or without the load", "Last second, no load: between about 2852 and 3135 RPM", "Last second, with load: between about 2854 and 3108 RPM", "It never sits exactly on the setpoint"]),
     "speak": "On the practice flywheel, bang-bang gets the wheel to its target and keeps it there with and without the load, because it keeps asking for more whenever the wheel is slow. It does not hover exactly on the setpoint, though. In the last second, the wheel swung between about two thousand eight hundred fifty-two and three thousand one hundred thirty-five R P M with no load, and between two thousand eight hundred fifty-four and three thousand one hundred eight with the load. The loop looks only once every twenty milliseconds, so each pass overshoots a little."},
    {"screen": _bul("Proportional Control", ["The output grows with the error: small error, gentle push; large error, strong push", "output = kP times error", "kP is the proportional gain, in volts per RPM here", "Like a spring: pulls harder the farther you stretch it"]),
     "speak": "The next idea. Instead of full on or full off, let the output grow with the error. A small error gets a gentle push, and a large error gets a strong one. This is proportional control, and the constant is the proportional gain, written k P. Its units make the output come out in volts: here, volts for each R P M of error. A good picture is a spring. A spring pulls harder the farther you stretch it."},
    {"screen": _code("Proportional in Code", PROP),
     "speak": "In code it is two lines. The error is the setpoint minus the measured speed, and the output is k P times the error. Wpilib's P I D controller does exactly this when its other two gains are zero, and lesson fifty-three point two uses it."},
    {"screen": _bul("Three Gains, Three Seconds", ["kP 0.01: 2483 RPM (no load), 2431 RPM (300 RPM load)", "kP 0.02: 2717 RPM, 2689 RPM", "kP 0.05: 2880 RPM, 2868 RPM", "A bigger gain gets closer, and the load matters less", "None reach 3000: steady-state error"]),
     "speak": "Try three gains for three seconds, with and without the load. A k P of point zero one reaches two thousand four hundred eighty-three, and with load, two thousand four hundred thirty-one. Point zero two reaches two thousand seven hundred seventeen, and two thousand six hundred eighty-nine. Point zero five reaches two thousand eight hundred eighty, and two thousand eight hundred sixty-eight. A bigger gain gets closer, and the load matters less. But none reach three thousand."},
    {"screen": _bul("Steady-State Error", ["A proportional controller only makes output when there is an error", "Holding 3000 RPM against friction takes about 6 V", "At kP 0.05 that needs 120 RPM or more of error at all times", "The leftover gap is the steady-state error"]),
     "speak": "Why not three thousand? A proportional controller only makes output when there is an error. To hold the wheel at three thousand against friction it must keep producing about six volts, and that means it needs an error of one hundred twenty R P M or more at all times. The leftover gap is called steady-state error."},
    {"screen": _bul("Too Much Gain Oscillates", ["Try kP = 0.1", "Last second: swings between about 2850 and 3002 RPM, and never settles", "With load: about 2844 to 3001", "Each pass corrects by more than the error", "A real mechanism has its own limit, so gains are found by testing (Lesson 53.3)"]),
     "speak": "So why not use a huge gain? Try a k P of point one. In the last second the wheel swings between about two thousand eight hundred fifty and three thousand two R P M and never settles. Each twenty millisecond pass corrects by more than the error, so the controller overshoots, then overcorrects the other way. Too much gain makes a loop oscillate. These numbers belong to this made-up wheel. A real mechanism has its own limit, which is why gains are found by testing, in lesson fifty-three point three."},
    {"screen": _bul("Where This Is Going (1)", ["Open loop cannot react: add a sensor", "Bang-bang chatters and suits only flywheel speed: smooth the output with proportional", "Proportional has steady-state error and oscillates with high gain: add I and D, and tune (Lessons 53.2 and 53.3)"]),
     "speak": "Each idea has a weakness, and each later lesson fixes one. Open loop cannot react to anything, so we add a sensor. Bang-bang has constant chatter and suits only flywheel speed, so we smooth the output with proportional. Proportional has steady-state error, and oscillates if the gain is too high, so we add the I and D terms and tune them, in lessons fifty-three point two and fifty-three point three."},
    {"screen": _bul("Where This Is Going (2)", ["Any feedback waits for an error: add a guess of the needed voltage first (Lesson 53.4)", "Running on the robot's processor means CAN trips and a 20 ms loop: run it inside the SPARK (Lesson 53.5)"]),
     "speak": "Any feedback alone waits for an error before it reacts, so lesson fifty-three point four adds a guess of the voltage the mechanism needs, before any error. And running everything on the robot's processor means sensor data crosses the can bus, and code runs every twenty milliseconds. Lesson fifty-three point five runs the loop inside the spark instead."},
    {"screen": _bul("Common Pitfalls (1)", ["Treating open-loop numbers as speeds", "Swapping the measurement and the setpoint", "Forgetting that BangBangController returns 0 or 1, not volts", "Using bang-bang on anything but the speed of a heavy flywheel"]),
     "speak": "Pitfalls. Treating open-loop numbers as speeds: a throttle or voltage is a push, not a speed. Swapping the measurement and the setpoint, which gives the error the wrong sign. Forgetting that bang bang controller returns zero or one, so scale it before sending it to a motor. And using bang-bang on anything but the speed of a heavy flywheel."},
    {"screen": _bul("Common Pitfalls (2)", ["Leaving the motor in brake mode with bang-bang: use coast", "Expecting proportional control alone to reach the setpoint", "Cranking the gain to remove the error"]),
     "speak": "More pitfalls. Leaving the motor in brake mode with bang-bang; the braking fights the controller, so use coast. Expecting proportional control alone to reach the setpoint; it stops a little short whenever the mechanism needs a constant push. And cranking the gain to remove the error. Past some value, each pass overcorrects and the loop oscillates."},
    {"screen": _bul("Key Takeaways", ["Open loop never checks the result; closed loop measures, compares and corrects", "Error is setpoint minus measurement; calculate takes the measurement first; output is volts", "BangBangController: 0 or 1, never reverse, flywheel speed only, coast mode", "Proportional: kP times error, like a spring; bigger gets closer but never arrives", "The leftover gap is steady-state error; next come I, D, tuning, feedforward and the SPARK"]),
     "speak": "Takeaways. Open loop commands an output and never checks the result, so load, battery and friction change what you get. Closed loop measures, compares and corrects every loop. The error is the setpoint minus the measurement, calculate takes the measurement first, and the output is in volts. Bang-bang returns zero or one, never pushes in reverse, suits heavy flywheels, and needs coast mode. A proportional controller is k P times the error, like a spring. A larger k P gets closer, but never reaches a setpoint that needs a constant push, and too large oscillates."},
    {"screen": _bul("Try It Yourself", ["Elevator project from Chapters 43 and 44, in simulation, scratch changes only", "Set KG_VOLTS to 0.0 and watch the position settle just short", "Try KP_VOLTS_PER_METER at 6.0, then 60.0", "Write down how far from the goal it stops each time", "Restore with git restore (Lesson 30.4)"]),
     "speak": "The lesson page has steps to try. Use the elevator project from chapters forty-three and forty-four in simulation. They were not run when the lesson was written, so tell a mentor if a name differs. In run control, set the gravity voltage to zero and watch the position settle just short of the goal. Then try a k P of six, and sixty, and write down how far from the goal the elevator stops each time. Finish by discarding your changes with git restore."},
]
