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


ATSPEED = """private boolean atSpeed()
{
    return spinRequested
        && inputs.connected
        && Math.abs(setpointRpm - inputs.velocityRpm) <= TOLERANCE_RPM;
}"""

DEB = """private final Debouncer readyFilter = new Debouncer(READY_SECONDS, DebounceType.RISING);

// once per loop, in the one place that refreshes the inputs
ready = readyFilter.calculate(atSpeed());"""

TRY = """FlywheelModel model = new FlywheelModel();
SimpleMotorFeedforward feedforward = new SimpleMotorFeedforward(0.2, 0.002);
PIDController feedback = new PIDController(0.01, 0.0, 0.0);
Debouncer readyFilter = new Debouncer(0.25, DebounceType.RISING);
int[] loop = {0};
boolean[] lastReady = {false};

Scheduler.getDefault().addPeriodic(() -> {
    loop[0]++;
    double measured = model.rpm() + 40.0 * Math.sin(1.9 * loop[0]);
    boolean ready = readyFilter.calculate(Math.abs(3000.0 - measured) <= 50.0);
    if (ready != lastReady[0])
    {
        lastReady[0] = ready;
        System.out.println("ready " + ready + " at loop " + loop[0]);
    }
    model.step(feedforward.calculate(3000.0) + feedback.calculate(measured, 3000.0));
});"""

BEATS = [
    {"screen": _title("Ready to Shoot", "Why the obvious one-liner is wrong, and an answer that is stable"),
     "speak": "Lesson fifty-five point one gets the flywheel to its speed. A shot needs more than the speed. It needs the robot to know the speed is right, and to know it for long enough that the answer can be trusted. Is the flywheel ready? That sounds like a one-line question. This lesson shows why the obvious one-liner is wrong, and builds an answer that is stable, which is not the same as instant."},
    {"screen": _bul("The Road Ahead", ["Ready is a question about two numbers", "Why not atSetpoint()?", "Why one good reading is not enough: the debounce", "Spin-up time and recovery after a shot", "Hysteresis, the other tool"]),
     "speak": "Here is the plan. Ready as a question about two numbers. Why not the controller's at setpoint. Why one good reading is not enough, and the debounce that fixes it. Spin-up time, and recovery after a shot. And hysteresis, the other tool. The numbers come from the made-up flywheel of the last lesson. A real shot's tolerance is measured on the real robot, never copied from an example."},
    {"screen": _code("Ready: Error Against Tolerance", ATSPEED),
     "speak": "The rule is the same as lesson forty-four point two's at goal: compare the error with a tolerance, never with double equals. A measured speed hovers near the setpoint and is never exactly on it. There are three conditions. Nobody has asked for a spin, so there is no meaning. The sensor is connected, because a sensor that stopped answering still holds a last known speed. And the error is within the tolerance, fifty R P M here, an example."},
    {"screen": _bul("Choosing the Tolerance", ["The unit is R P M, the same as the speed", "Too tight: flickers, or never becomes true", "Too loose: a shot goes out while the wheel is far off", "Find how far off the speed can be before shots miss; choose inside that", "Nothing in W P I Lib decides this for you"]),
     "speak": "Choosing the tolerance. The unit is R P M, the same as the speed it is compared with. Too tight, and the answer flickers or never becomes true. Too loose, and a shot goes out while the wheel is still a long way off. The right number comes from the shot. On the practice robot, find how far off the speed can be before shots miss, then choose a tolerance comfortably inside that. Nothing in W P I Lib decides this for you."},
    {"screen": _bul("Why Not atSetpoint()?", ["Lesson 44.2 gave three reasons to write your own check", "A flywheel adds a fourth: the default tolerance is 0.05", "That is 0.05 R P M: an untouched atSetpoint() stays false", "setTolerance(50.0) is correct, but still checks the last measurement it was given", "It returns false until calculate has run once"]),
     "speak": "The P I D controller has its own at setpoint, and lesson forty-four point two gave three reasons to prefer your own check. A flywheel adds a fourth. The default tolerance is point zero five, in the units of your measurement. For an elevator in meters that is five centimeters. For a flywheel in R P M it is point zero five R P M, which a real wheel almost never meets, so an untouched at setpoint stays false. Set tolerance of fifty is correct, but it still returns false until calculate has run once."},
    {"screen": _bul("Why One Good Reading Is Not Enough", ["A real encoder velocity jitters from loop to loop", "Example: a made-up 40 R P M sine wiggle, tolerance 50, goal 3000", "The raw at-speed answer changed 35 times in 8 seconds", "A feeder wired to it would start and stop over and over"]),
     "speak": "The measured speed is noisy. A real encoder velocity jitters from loop to loop. Add a made-up wiggle of forty R P M to the speed the controller reads, a sine wave so the run is repeatable. Keep the fifty R P M tolerance, and ask for three thousand. The raw at speed answer changed thirty-five times in an eight second run, a few of them real, from a later shot. True, false, true, false, even though the wheel was close to its setpoint almost the whole time. A feeder wired to that would start and stop over and over."},
    {"screen": _bul("The Cure: a RISING Debounce", ["From Lesson 39.3: the answer must stay true for a whole window", "RISING delays the change to true", "The change to false goes through immediately"]),
     "speak": "The cure is the one from lesson thirty-nine point three: a debounce. The answer must stay true for a whole window before the robot believes it. For ready, the right type is rising. A rising debounce delays the change to true, and lets the change to false through immediately."},
    {"screen": _code("The Debouncer", DEB),
     "speak": "Make a debouncer with the window length and the rising type. Then, once per loop, in the one place that refreshes the inputs, pass the raw at speed answer through it and keep the result in a field."},
    {"screen": _bul("The Window Trades Speed for Trust", ["No window: 35 changes, first ready at 1.74 s", "0.10 s: 7 changes, first ready at 2.26 s", "0.25 s: 3 changes, first ready at 2.56 s"]),
     "speak": "The window length trades speed against trust. Same eight seconds, same noise. With no window: thirty-five changes, first ready at one point seven four seconds. With a tenth of a second: seven changes, first ready at two point two six. With a quarter of a second: three changes, first ready at two point five six."},
    {"screen": _bul("Reading the Window Table", ["No window: the answer flickers", "0.10 s: still flickers; the wiggle can stay inside the band for a tenth of a second", "0.25 s: three changes, exactly right", "False to true on arrival, true to false when the ball leaves, false to true on recovery", "Price: about 0.8 s of waiting"]),
     "speak": "With no window the answer flickers. With a tenth of a second it still flickers a little, because the wiggle can stay inside the band for a tenth of a second. With a quarter of a second it changed three times, which is exactly what should happen: false to true when the wheel arrives, true to false when the ball leaves, and false to true when the wheel recovers. The price is about point eight seconds of waiting before the first ready, in this noisy example, compared with the raw answer."},
    {"screen": _bul("Why RISING Matters", ["FALLING or BOTH would delay the drop to false too", "A ball leaves, the speed dips, the robot keeps saying ready", "The feeder pushes in the next ball at the worst time", "With RISING, ready drops in the same loop the speed leaves the band"]),
     "speak": "Why does the rising type matter? A falling or both debounce would delay the drop to false too. Then, when a ball leaves and the speed dips, the robot would keep saying ready for a moment, and the feeder would push in the next ball at the worst time. With rising, ready drops in the same loop in which the speed leaves the band."},
    {"screen": _bul("A Debouncer Has Memory", ["It reads W P I Lib's clock", "Lesson 39.3: call calculate once per loop", "From one place: the job that refreshes the inputs (Lesson 43.1)", "Keep the result in a field; everyone reads the same answer", "On a robot the clock is set up for you; a plain Java program must provide one"]),
     "speak": "A debouncer has memory, and it reads W P I Lib's clock. Lesson thirty-nine point three's rules apply. Call calculate once per loop, from one place, here the job that refreshes the inputs from lesson forty-three point one, and keep the result in a field so every other piece of code reads the same answer. On a robot, W P I Lib sets up the clock for you. A plain Java program has to provide one, as this chapter's exercises do."},
    {"screen": _bul("A Tolerance Smaller Than the Noise", ["Tolerance 30 R P M, same 40 R P M wiggle", "The debounced answer stayed false for all 8 seconds", "The wheel was within a few R P M of its goal", "Compare the tolerance with the jitter on the graph (Lesson 49.2) before blaming the controller"]),
     "speak": "A tolerance that is smaller than the noise never becomes ready at all. With a tolerance of thirty R P M and the same forty R P M wiggle, the debounced answer stayed false for the whole eight seconds, even though the wheel was within a few R P M of its goal. If a wheel that looks fine on the graph never says ready, compare the tolerance with the jitter on the graph before blaming the controller."},
    {"screen": _bul("Spin-Up Time", ["Time until ready: spin-up time plus the window", "Noise 40, tolerance 50, window 0.25 s", "kP 0.01: first ready at 2.56 s", "kP 0.05: first ready at 1.76 s", "A driver waits, or starts spinning early (Lesson 55.3)"]),
     "speak": "How long until it is ready? That is the spin-up time plus the window. The same wheel with a bigger k P is ready sooner, because it accelerates harder for longer. With noise forty, tolerance fifty and a quarter second window: k P point zero one is first ready at two point five six seconds. K P point zero five is first ready at one point seven six. Spin-up time matters to the driver. A shooter that needs two and a half seconds before the first shot makes the driver wait or start spinning early, which is what the next lesson's states give you a place to do."},
    {"screen": _bul("Recovery After a Shot", ["A ball leaving takes energy: model it as an instant 300 R P M loss at 5.00 s", "kP 0.01: ready dropped at 5.00 s, ready again at 6.26 s: 1.26 s", "kP 0.05: dropped at 5.00 s, ready again at 5.60 s: 0.60 s"]),
     "speak": "A ball leaving the wheel takes energy, and the speed drops. The state that matters next is how long until the wheel is ready for the following ball. Model a shot as an instant loss of three hundred R P M, a made-up number, at five seconds. With k P point zero one, ready dropped at five seconds and came back at six point two six, a recovery of one point two six seconds. With k P point zero five, it came back at five point six, a recovery of point six seconds."},
    {"screen": _bul("Three Things to See", ["Ready drops immediately: the rising debounce stops a second ball being fed", "Recovery time is the cadence: how fast the robot can fire", "The window is part of it: raw speed back in band at 5.44 s, ready at 6.26 s"]),
     "speak": "Three things to see. Ready drops immediately. That is the rising debounce, and it stops a second ball being fed into a wheel that has not recovered. Recovery time is the cadence. If the robot can only shoot again once the wheel is ready, the recovery time is how fast it can fire. And the window is part of it. The raw speed was back inside the band at five point four four seconds for k P point zero one, but ready came at six point two six. A shorter window recovers sooner and trusts less."},
    {"screen": _bul("Staying Ready: Hysteresis", ["Become ready inside a narrow band", "Stay ready until the speed leaves a wider one", "For a speed that hovers at the edge of the tolerance", "Debounce for noise through the middle; a flywheel often uses the debounce first", "Log the raw answer too (Lesson 47.3)"]),
     "speak": "A second tool from lesson thirty-nine point three is hysteresis: become ready inside a narrow band, and stay ready until the speed leaves a wider one. It stops a speed that sits right at the edge of the tolerance from chattering, without making every ready answer wait. Use it when the raw reading hovers at the edge. Use the debounce when it is noisy through the middle. A flywheel often uses the debounce first, because it also protects against the speed passing through the band on the way up. Whichever you use, log the raw answer too, so the graph shows the loops the filter ignored."},
    {"screen": _bul("Common Pitfalls (1)", ["Comparing the speed with the setpoint using ==", "Trusting an untouched atSetpoint()", "Using the instant answer to start the feeder", "A FALLING or BOTH debounce for ready"]),
     "speak": "Pitfalls. Comparing the speed with the setpoint using double equals. Use a tolerance in the same unit. Trusting an untouched at setpoint. Its default is point zero five, which is point zero five R P M for a flywheel. Using the instant answer to start the feeder. One good reading is not a stable speed, so debounce it. And a falling or both debounce for ready. It keeps saying ready after the speed has left the band. Use rising: slow to become ready, instant to stop."},
    {"screen": _bul("Common Pitfalls (2)", ["Calling the debouncer twice per loop, or from two places", "A tolerance smaller than the noise", "Copying a tolerance or window from an example"]),
     "speak": "More pitfalls. Calling the debouncer twice per loop, or from two places. It keeps state, so use one caller, once per loop, and store the result. A tolerance smaller than the noise. The answer never settles, so compare the tolerance with the jitter on the graph. And copying a tolerance or window from an example. They depend on the shot, the sensor and the wheel. Measure on the practice robot."},
    {"screen": _bul("Key Takeaways", ["Ready: error against a tolerance, false with no setpoint or no connection", "The controller's default tolerance is 0.05 R P M on a flywheel: check from the inputs", "Raw answer: 35 changes; a RISING debounce is slow to become true, instant to become false", "Window: 0.10 s still flickered; 0.25 s clean but 0.8 s later", "One debouncer call per loop, from one place, stored", "Spin-up and recovery set the cadence; hysteresis for an edge-hovering speed"]),
     "speak": "Takeaways. Ready compares the error with a tolerance, never double equals, and is false when there is no setpoint or the sensor is not connected. The controller's default tolerance means point zero five R P M on a flywheel, so check from the inputs instead. A raw answer flickers in noise, thirty-five changes in the example. A rising debounce is slow to become true and instant to become false. A tenth of a second still flickered, and a quarter second was clean but point eight seconds later. Call the debouncer once per loop from one place. Spin-up and recovery set the firing cadence."},
    {"screen": _code("Try It Yourself: The Code", TRY),
     "speak": "The lesson page has a checklist for your laptop, in the robot project from lesson fifty-five point one, with the flywheel model class in place. Paste this into the constructor of your Robot class. It needs five imports, listed on the lesson page. It adds the made-up wiggle to the model's speed, passes the at speed check through a rising debouncer, prints a line whenever ready changes, and drives the pretend wheel with the feedforward plus feedback. It controls no real mechanism."},
    {"screen": _bul("Try It Yourself: Steps", ["Simulate: expect one line, ready true at loop 128 (about 2.56 s)", "Window 0.25 to 0.0: many lines, 17 in 10 s", "Window back; tolerance 50 to 30: no ready true line in 10 s", "Tolerance back; kP 0.01 to 0.05: ready at about loop 88", "Delete the added lines and imports"]),
     "speak": "Step one: run simulation. Near the start you should see one line, ready true at loop one hundred twenty-eight, about two point five six seconds in. Step two: change the window to zero. You should see many lines, seventeen in the first ten seconds, as ready flips. Step three: put the window back and change the tolerance to thirty. In ten seconds no ready true line should appear, because the tolerance is smaller than the noise. Step four: put the tolerance back and change k P to point zero five. Ready should come at about loop eighty-eight. Step five: delete the added lines and imports. Do not commit."},
]
