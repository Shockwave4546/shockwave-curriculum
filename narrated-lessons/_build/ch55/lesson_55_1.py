import html as _h

EYEBROW = "Ch. 55 &middot; Flywheel and State Coordination"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


UNITS = """SimpleMotorFeedforward perRpm = new SimpleMotorFeedforward(0.2, 0.002);
SimpleMotorFeedforward perRadian = new SimpleMotorFeedforward(0.2, 0.002 * 60.0 / (2.0 * Math.PI));

System.out.println(perRpm.calculate(3000.0));
System.out.println(perRadian.calculate(3000.0 * 2.0 * Math.PI / 60.0));"""

FF = """private static final double KS_VOLTS = 0.2;
private static final double KV_VOLTS_PER_RPM = 0.002;

private final SimpleMotorFeedforward feedforward = new SimpleMotorFeedforward(KS_VOLTS, KV_VOLTS_PER_RPM);

// feedforward.calculate(3000.0) is 6.2 volts
// feedforward.maxAchievableVelocity(12.0, 0.0) is 5900 RPM"""

CTRL = """double feedforwardVolts = feedforward.calculate(setpointRpm);
double feedbackVolts = feedback.calculate(velocityRpm, setpointRpm);
double volts = Math.max(0.0, Math.min(12.0, feedforwardVolts + feedbackVolts));"""

MODEL = """public class FlywheelModel
{
    private double rpm = 0.0;

    public double rpm()
    {
        return rpm;
    }

    public void step(double volts)
    {
        double applied = Math.max(0.0, Math.min(12.0, volts));
        if (rpm == 0.0 && applied <= 0.2)
        {
            return;
        }
        rpm = Math.max(0.0, rpm + (applied - 0.2 - 0.002 * rpm) / 0.004 * 0.02);
    }
}"""

LOOP = """FlywheelModel model = new FlywheelModel();
SimpleMotorFeedforward feedforward = new SimpleMotorFeedforward(0.2, 0.002);
PIDController feedback = new PIDController(0.01, 0.0, 0.0);
for (int i = 0; i < 100; i++)
{
    double volts = feedforward.calculate(3000.0) + feedback.calculate(model.rpm(), 3000.0);
    model.step(volts);
}
System.out.println(Math.round(model.rpm()));"""

BEATS = [
    {"screen": _title("Controlling Flywheel Speed", "Feedforward does the cruising, a little feedback does the rest"),
     "speak": "Chapter fifty-three taught feedback and feedforward, and chapter fifty-four used them to move a mechanism to a position. A flywheel is a different job. Nobody asks a flywheel to arrive somewhere and stop. Its goal is a speed, it must keep spinning to hold that speed, and a shot only works while the speed is right. This lesson applies P I D and feedforward to that job."},
    {"screen": _bul("The Road Ahead", ["A velocity mechanism is different", "Which unit: R P M", "Feedforward does the cruising", "A little feedback for the spin-up and the leftover", "The control code and the zero to twelve volt limit", "Where the gains come from"]),
     "speak": "Here is the plan. Why a velocity mechanism is different. Which unit to use. How feedforward does the cruising. Why a little feedback is still needed, for the spin-up and for what is left over. The control code, with its voltage limit. And where the gains come from. Every number is from a made-up practice flywheel. The real mechanism's numbers are a team decision."},
    {"screen": _bul("Position Versus Velocity", ["Setpoint: where to be, versus how fast to spin, in R P M", "At the goal: the motor can nearly stop, versus it must keep working", "Voltage at the goal: kG, versus kS plus kV times speed", "Feedback alone: settles short by kG over kP, versus (kS + kV x speed) over kP"]),
     "speak": "Compare the two kinds of mechanism. An elevator's setpoint is where to be. A flywheel's setpoint is how fast to spin, in R P M. At the goal, an elevator can nearly stop, holding against gravity. A flywheel must keep working, because friction and back E M F grow with speed. The voltage needed at the goal is k G for the elevator, but k S plus k V times speed for the flywheel, which is most of the battery at high speed. So feedback alone settles short by a large amount."},
    {"screen": _bul("Why Feedback Alone Falls Short", ["To hold 3000 R P M the example needs about 6.2 volts, all the time", "Proportional feedback makes volts only from an error", "With kP of 0.01 volts per R P M: 620 R P M of error", "So feedforward matters more here than anywhere else in the course"]),
     "speak": "To hold three thousand R P M, the example flywheel needs about six point two volts, all the time. A proportional controller creates volts only from an error. With a k P of point zero one volts per R P M, it would need six hundred twenty R P M of error to make those volts. That is why feedforward, which supplies the cruise voltage without any error, matters more here than for any other mechanism in this course."},
    {"screen": _bul("Which Unit?", ["Lesson 34.4: S I units through the I O layer", "The team talks R P M; the SPARK reports R P M; shot charts are R P M", "This chapter: inputs, setpoints, tolerances and gains in R P M", "Put the unit in every name: velocityRpm, setpointRpm"]),
     "speak": "Which unit? Lesson thirty-four point four sent S I units, radians per second, through the I O layer. A flywheel is where that rule meets habit. The team talks about its shooter in R P M, Rev's spark reports velocity in R P M, and a shot chart is a table of R P M. So this chapter keeps the flywheel's inputs, setpoints, tolerances and gains in R P M, and puts the unit in every name. The cost is that every gain is per R P M."},
    {"screen": _code("Same Flywheel, Two Units", UNITS),
     "speak": "The same flywheel in radians per second gives the same voltage, as long as every number changes together. The first feedforward uses a k V of point zero zero two volts per R P M. The second uses that number times sixty over two pi. Both lines print six point two. A k V of point zero zero two per R P M is point zero one nine one per radian per second, because one radian per second is about nine point five four nine R P M."},
    {"screen": _bul("Classes Never Check Units", ["Lesson 34.1: a wrong unit still compiles and runs", "Wrong by a factor of 9.549", "Or by 60, if rotations per second get mixed in", "One unit per mechanism, used everywhere for it"]),
     "speak": "The classes never check units, as lesson thirty-four point one said. Hand the wrong kind of number to a gain, and you get a voltage that is wrong by a factor of nine point five four nine, or by sixty if rotations per second get mixed in. Pick one unit per mechanism, and use it everywhere for that mechanism."},
    {"screen": _code("Feedforward Does the Cruising", FF),
     "speak": "For a flywheel held at a steady speed there is no acceleration, so the voltage balance from lesson fifty-three point four reduces to k S plus k V times speed. Simple motor feedforward is the class for it. Its constructor takes k S and k V, with k A optional. Calculate of three thousand is point two plus point zero zero two times three thousand, which is six point two volts. The setpoint is the velocity we want, so it goes straight in."},
    {"screen": _bul("The Top Speed", ["feedforward.maxAchievableVelocity(12.0, 0.0)", "(12 - 0.2) / 0.002 = 5900 R P M", "No setpoint above that is reachable, however good the controller", "Lesson 55.3 uses this"]),
     "speak": "The feedforward also tells you how fast the flywheel could ever go. Max achievable velocity, with twelve volts and zero acceleration, is twelve minus point two, divided by point zero zero two, which is fifty-nine hundred R P M. No setpoint above that is reachable, however good the controller. Lesson fifty-five point three uses this."},
    {"screen": _bul("A Little Feedback", ["Feedforward is only as good as its model", "Real bearing friction differs from the bench test", "A shot takes energy from the wheel", "A P I D controller with only kP handles the leftover", "And the spin-up"]),
     "speak": "Feedforward is only as good as the model behind it. The real flywheel has a different bearing friction than the bench test found, and a shot takes energy from it. A P I D controller with only a k P handles what is left. It also has a second job that is special to flywheels: the spin-up."},
    {"screen": _bul("Three Controllers, 3000 R P M From Standstill", ["Feedforward only: 1902 at 2 s, 2757 at 5 s, within 50 at 8.16 s", "Feedback only, kP 0.01: 2470 at 2 s, 2483 at 5 s, never; settles 517 short", "Both together: 2969 at 2 s, 3000 at 5 s, within 50 at 1.86 s"]),
     "speak": "The example flywheel is asked for three thousand R P M from a standstill. Feedforward only: nineteen oh two at two seconds, twenty-seven fifty-seven at five seconds, and within fifty R P M of the goal at eight point one six seconds. Feedback only, with k P point zero one: twenty-four seventy at two seconds, twenty-four eighty-three at five, and it never gets within fifty. It settles five hundred seventeen short. Both together: twenty-nine sixty-nine at two seconds, three thousand at five, within fifty at one point eight six seconds."},
    {"screen": _bul("Reading the Rows", ["Feedforward only: exactly right at the end, but slow", "Feedback only: fast, then stops 517 R P M short", "Together: first error is 3000, so feedback asks for 30 volts", "The battery gives 12: the wheel accelerates as hard as it can, then feedforward takes over"]),
     "speak": "Read each row. Feedforward only is exactly right at the end, but slow. It applies six point two volts, and the wheel creeps toward the goal because it has inertia. Feedback only reaches its speed fast, but stops five hundred seventeen short, because it needs that error to make the holding voltage. Together, the first loop has an error of three thousand, so the feedback asks for thirty volts. The battery gives the full twelve, and the wheel accelerates as hard as it can, until the error is small and the feedforward takes over. Nothing in the code decides this. It falls out of the sum."},
    {"screen": _bul("Drag the Feedforward Does Not Know", ["Add an extra 0.3 volts of bearing drag (made up)", "kP 0.01: settles at 2975, 25 short", "kP 0.05: settles at 2994, and arrives sooner: 1.46 s against 2.10 s", "A larger gain also reacts to noise and a slow sensor (Lesson 53.3)"]),
     "speak": "Now add a bearing drag the feedforward does not know about: an extra point three volts, made up. With the same k P, the speed settles at twenty-nine seventy-five, twenty-five short. That is the leftover the feedback has to fix. A bigger k P of point zero five settles at twenty-nine ninety-four, and arrives sooner: one point four six seconds against two point one oh. Remember lesson fifty-three point three, though. A larger gain reacts to noise and to a slow sensor too, so raise it in steps and watch the graph."},
    {"screen": _code("The Control Code", CTRL),
     "speak": "Put the three ideas together: a feedforward for the setpoint, feedback on the measured speed, and a limit on what is sent. The measurement is the first argument of calculate and the setpoint the second, as in lesson forty-four point one. The last line limits the voltage to the range zero to twelve."},
    {"screen": _bul("Why the Lower Limit Is Zero", ["Upper limit 12: the battery", "Lower limit 0: a design choice", "Lower the setpoint: feedback asks for negative volts, and a reversed motor brakes hard", "Zero volts lets the wheel coast: 3000 to within 50 of 2000 took 1.12 s"]),
     "speak": "The upper limit is the battery. The lower limit is a design choice worth understanding. If you lower the setpoint, from three thousand to two thousand R P M, say, the feedback asks for a negative voltage to slow the wheel, and a motor driven backward brakes hard. Cutting the voltage to zero instead lets the wheel coast down. On the example flywheel the coast to within fifty of two thousand took one point one two seconds. Many teams prefer that, because a hard reverse is hard on the motor, the gears and the battery."},
    {"screen": _bul("Idle Mode and Position", ["SPARK idle mode (Lesson 42.2) decides what happens at 0 volts", "kCoast lets the wheel spin down; kBrake stops it quickly", "A flywheel's I O class (Lesson 55.4) sets coast", "The feedback never needed a position: only speed is an input"]),
     "speak": "On the Rev spark max there is a second half to this. Its idle mode, from lesson forty-two point two, decides what happens at zero volts. Coast lets the wheel spin down, and brake stops it quickly. A flywheel's I O class, in lesson fifty-five point four, sets coast. Notice also what the feedback never needed: a position. The encoder still counts rotations, but only the speed matters here, so the position is not even in the inputs."},
    {"screen": _bul("It Is Not a Motion Profile", ["A step setpoint is violent for an elevator (Lesson 54.1)", "A flywheel spin-up takes full voltage on purpose", "No end stop, and the team wants it ready fast: a profile would only slow it", "Real limits: current limit and battery, set in the hardware configuration"]),
     "speak": "Chapter fifty-four warned that a step setpoint is violent. A flywheel's spin-up is a step setpoint too, and it takes full voltage on purpose. The difference is the goal. A position mechanism has a travel limit and a payload that should not be thrown around, so a profile gives it a gentle plan. A flywheel has no end stop and the team wants it ready as soon as possible, so a profile would only slow it down. The real limits are the controller's current limit and the battery, and they belong in the hardware configuration, not in the setpoint."},
    {"screen": _bul("Where the Gains Come From", ["Feedforward first, then feedback (Lessons 53.3, 54.4)", "Measure or calculate kS and kV; SysId measures both", "Check the wheel gets near the speed with kP at 0", "Then add a small kP, watching the speed graph", "Put kP and kV on the tunable path (Lesson 44.3)"]),
     "speak": "The order is the one lessons fifty-three point three and fifty-four point four gave: feedforward first, then feedback. Measure or calculate k S and k V. Sys I D measures both. Check that the flywheel gets near the right speed with k P at zero. Only then add a small k P and raise it while watching the speed graph from lesson forty-nine point two, for the leftover error and the spin-up time. Put k P and k V on the tunable path from lesson forty-four point three, so a dashboard change reaches the controller while the robot runs."},
    {"screen": _bul("The Other Approach", ["The SPARK can run this loop itself (Lesson 53.5)", "Not repeated here", "This chapter keeps the loop in robot code", "W P I Lib's classes, the logs and the simulation all see every number"]),
     "speak": "The spark can also run this loop itself, on the controller. That is lesson fifty-three point five, and it is not repeated here. This chapter keeps the loop in robot code, so that W P I Lib's classes, the logs and the simulation all see every number."},
    {"screen": _bul("Common Pitfalls (1)", ["Using feedback only", "Skipping the units", "Tuning kP first", "Passing the arguments of calculate the wrong way round"]),
     "speak": "Pitfalls. Using feedback only. A flywheel needs about k S plus k V times speed just to hold, so a proportional controller settles far below the setpoint. Skipping the units. A k V in volts per R P M with a setpoint in radians per second is wrong by nine point five four nine. Tuning k P first. A big k P fighting a missing feedforward is loud and jumpy. And passing the arguments of calculate the wrong way round. The measurement is first and the setpoint second. Swapped, the wheel runs away from its goal."},
    {"screen": _bul("Common Pitfalls (2)", ["Letting the feedback reverse the motor", "Asking for a speed the flywheel cannot reach", "Copying another team's gains"]),
     "speak": "More pitfalls. Letting the feedback reverse the motor. A negative voltage brakes a heavy wheel hard, so clamp the output to zero or more. Asking for a speed the flywheel cannot reach. Above max achievable velocity, the wheel runs at full voltage and never arrives. And copying another team's gains. Friction, inertia, gearing and wheels differ. Calculate, measure with Sys I D, then tune."},
    {"screen": _bul("Key Takeaways", ["A flywheel's goal is a speed; holding it takes kS + kV x speed volts continuously", "Feedforward gives the holding voltage; maxAchievableVelocity is the top speed", "Feedback fixes the leftover and spins the wheel up at full voltage", "Example: feedforward alone 8 s, feedback alone never, together 1.86 s", "One unit per mechanism, in the names", "Clamp 0 to 12 so the wheel coasts; no motion profile needed", "Feedforward first, then a small kP"]),
     "speak": "Takeaways. A flywheel's goal is a speed, and holding it takes k S plus k V times speed volts, continuously. That is why feedforward does most of the work. Feedback on the speed fixes the leftover and, because the first error is huge, spins the wheel up at full voltage. On the example flywheel, feedforward alone took about eight seconds, feedback alone never arrived, and together they arrived in one point eight six seconds. Pick one unit, and put it in the names. Clamp the voltage between zero and twelve so the wheel coasts. Tune the feedforward first, then add a small k P."},
    {"screen": _code("Try It Yourself: The Model", MODEL),
     "speak": "The lesson page has a checklist for your laptop. It uses this made-up flywheel model, in a new file next to Robot dot java. Each loop it limits the voltage to zero to twelve, then moves the speed by the voltage left after the friction and the back E M F, divided by the acceleration constant. The numbers in this lesson came from running this model on the course's code checker."},
    {"screen": _code("Try It Yourself: The Loop", LOOP),
     "speak": "Paste this loop into the constructor of your Robot class. It runs the feedforward plus feedback for one hundred loops of twenty milliseconds and prints the speed."},
    {"screen": _bul("Try It Yourself: Steps", ["Run Simulate Robot Code: expect 2969", "Feedforward alone: expect 1902", "Feedback alone, 250 loops: expect 2483", "Sum again, 250 loops, goal 6500: what speed? Compare with 5900", "Delete the added file, lines and imports"]),
     "speak": "Step one: run simulation. After one hundred loops you should see twenty-nine sixty-nine. Step two: use the feedforward alone. You should see nineteen oh two: right voltage, slow wheel. Step three: use the feedback alone, with two hundred fifty loops. You should see twenty-four eighty-three, short of the goal. Step four: put the sum back, and ask for sixty-five hundred. The feedforward alone would want thirteen point two volts. What speed does the model print, and how does it compare with fifty-nine hundred? Step five: delete the added file, lines and imports. Do not commit these changes."},
]
