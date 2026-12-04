import html as _h

EYEBROW = "Ch. 54 &middot; Motion Profiles"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


BASIC = """import org.wpilib.math.trajectory.TrapezoidProfile;

TrapezoidProfile.Constraints constraints = new TrapezoidProfile.Constraints(0.6, 1.5);
TrapezoidProfile profile = new TrapezoidProfile(constraints);

TrapezoidProfile.State start = new TrapezoidProfile.State(0.0, 0.0);
TrapezoidProfile.State goal = new TrapezoidProfile.State(0.5, 0.0);

TrapezoidProfile.State plan = profile.calculate(0.4, start, goal);"""

WAY1 = """Timer timer = Timer.createStarted();
// every loop:
TrapezoidProfile.State plan = profile.calculate(timer.get(), start, goal);"""

WAY2 = """// every loop:
plan = profile.calculate(0.020, plan, goal);"""

QUESTIONS = """double seconds = profile.timeLeftUntil(start, goal);   // 2.5 for the 2 m move
double total = profile.duration();
boolean done = profile.isFinished(elapsedSeconds);"""

PPC = """import org.wpilib.math.controller.ProfiledPIDController;

ProfiledPIDController controller = new ProfiledPIDController(
    24.0, 0.0, 0.0,
    new TrapezoidProfile.Constraints(0.6, 1.5));
controller.setTolerance(0.02);

// once, when the real position is known:
controller.reset(positionMeters);

// every loop:
double feedbackVolts = controller.calculate(positionMeters, goalMeters);"""

RESET = """controller.reset(positionMeters);                          // at rest at this position
controller.reset(positionMeters, velocityMetersPerSecond); // moving"""

BEATS = [
    {"screen": _title("Profiles in Code", "TrapezoidProfile, ProfiledPIDController, and the mistakes everyone makes once"),
     "speak": "Lesson fifty-four point one described the plan: a trapezoid with two limits. This lesson writes it in code. W P I Lib has two classes for it. Trapezoid profile makes the plan and does nothing else. Profiled P I D controller is a P I D controller from chapter fifty-three that has a trapezoid profile inside it and follows the plan for you."},
    {"screen": _bul("The Road Ahead", ["TrapezoidProfile: constraints, state and calculate", "Two ways to use calculate", "Asking questions about a plan", "The profile is not a controller", "ProfiledPIDController, goal and setpoint", "Reset, one call per loop, and which one to use"]),
     "speak": "Here is the plan. Trapezoid profile: constraints, state, and the calculate method. Two ways to use calculate. Questions you can ask a plan. Why a profile is not a controller. Profiled P I D controller, and the difference between a goal and a setpoint. Then reset, the one call per loop rule, and how to choose between the two classes. The numbers come from runs on the course's code checker. The limits and gains are made up."},
    {"screen": _code("TrapezoidProfile", BASIC),
     "speak": "Here is the first piece of code. Make a constraints object with the two limits, zero point six and one point five. Make a trapezoid profile from it. Make a start state, at position zero with speed zero, and a goal state at zero point five, speed zero. Then ask the profile to calculate, for a time of zero point four seconds, from the start to the goal."},
    {"screen": _bul("Three Small Pieces", ["Constraints(maxVelocity, maxAcceleration): both must be positive", "Zero or negative throws IllegalArgumentException: Constraints must be positive", "State(position, velocity): where, and how fast; plain public fields", "new TrapezoidProfile(constraints): only the constraints"]),
     "speak": "Three small pieces. Constraints holds the two limits, in the units of your position. Both must be positive. A zero or a negative number throws an illegal argument exception that says constraints must be positive. State is a point on the plan: where, and how fast. Its two fields, position and velocity, are plain public fields. And the profile itself takes only the constraints. The start and the goal are not part of the profile. You give them each time you ask a question."},
    {"screen": _bul("The Question calculate Asks", ["calculate(t, current, goal)", "If the mechanism is in state current right now and should end in state goal, what state should it be in t seconds from now?", "It returns a new State; the two you pass in are not changed", "A goal velocity of 0 means: arrive and stop"]),
     "speak": "The question is calculate of t, current, goal. If the mechanism is in the state current right now, and should end in the state goal, what state should it be in, t seconds from now? It returns a new state. The two you pass in are not changed. A goal state with a speed of zero means arrive and stop. The goal may carry a speed, but a stop is what you want almost every time."},
    {"screen": _bul("The Plan for a 0.5 m Move (1)", ["0.2 s: position 0.030, speed 0.300, speeding up", "0.4 s: position 0.120, speed 0.600, reached the limit", "0.6 s: position 0.240, speed 0.600, cruising", "0.8 s: position 0.360, speed 0.600, cruising"]),
     "speak": "For the half meter move from lesson fifty-four point one, starting from rest, here is what calculate returns. At two tenths of a second: position zero point zero three, speed zero point three, still speeding up. At four tenths: position zero point one two, speed zero point six, the limit is reached. At six tenths: position zero point two four four, speed zero point six, cruising. At eight tenths: position zero point three six, cruising."},
    {"screen": _bul("The Plan for a 0.5 m Move (2)", ["1.0 s: position 0.459, speed 0.350, slowing down", "1.2 s: position 0.499, speed 0.050, almost there", "1.4 s: position 0.500, speed 0.000, arrived", "Any time after the end gives the goal itself"]),
     "speak": "At one second: position zero point four five nine, speed zero point three five, slowing down. At one point two: position zero point four nine nine, speed zero point zero five, almost there. At one point four: position zero point five, speed zero, arrived. Ask for any time after the end, and you get the goal itself."},
    {"screen": _bul("Two Ways to Use calculate", ["Way 1: sample from the start, with a stopwatch", "Way 2: step the plan one loop at a time", "Way 1 fixes the goal once the move starts", "Way 2 lets the goal change between calls"]),
     "speak": "There are two ways to use calculate. Way one: sample from the start. Way two: step the plan one loop at a time. Way one is simple, but the goal is fixed once the move starts. Way two lets the goal change between calls."},
    {"screen": _code("Way 1: Sample From the Start", WAY1),
     "speak": "Way one. Keep the starting state and a stopwatch from lesson thirty-five point two, and every loop ask for the state at the elapsed time. This is the picture from the table. To change the goal, you must restart the timer with a new start state."},
    {"screen": _code("Way 2: Step the Plan", WAY2),
     "speak": "Way two. Keep the latest plan, and advance it by one loop period, which is twenty milliseconds. Each call starts from where the previous call ended, so the goal is free to change between calls. W P I Lib's own class documentation describes this as the intended use: a filter that turns a goal that jumps around into a reference that obeys the limits."},
    {"screen": _bul("Why Way 2 Fits a Subsystem", ["A subsystem's control code runs once per loop (Lesson 44.1)", "The driver can pick a new goal at any time", "Limits 1.0 and 2.0, goal 2.0 m, 125 steps: arrives at 2.5 s", "plan.equals(goal) asks: has the plan arrived?"]),
     "speak": "This is the way a subsystem uses it, because a subsystem's control code runs once per loop, and the driver can pick a new goal at any time. As a check: with limits of one and two, and a goal of two meters, one hundred twenty-five steps of twenty milliseconds reach the goal exactly, at two and a half seconds. The state at the end of the last step equals the goal state, so plan dot equals goal is a way to ask, has the plan arrived?"},
    {"screen": _bul("Changing the Goal Mid-Move", ["Goal 2.0 m; at 1.2 s the goal changes to 0.5 m", "At 1.2 s: position 0.950, speed 1.000", "1.5 s: position 1.160, speed 0.400", "1.8 s: position 1.190, speed -0.200", "2.4 s: position 0.750, speed -1.000; 3.0 s: at 0.500, stopped"]),
     "speak": "What happens when the goal changes in the middle of a move? Same limits, goal two meters, and at one point two seconds the goal changes to half a meter. At that moment the plan is at zero point nine five, moving at one. By one point five it is at one point one six and slowing. By one point eight the speed is negative zero point two, so it has turned around. At two point four it is at zero point seven five, speed negative one. At three seconds it is at half a meter, stopped."},
    {"screen": _bul("Brake First, Then Come Back", ["The plan cannot stop instantly: that would break the acceleration limit", "It brakes first, carries on to about 1.20 m, then returns to 0.5 m", "Changing your mind is safe; the motion stays smooth", "A moving plan takes time and distance to turn around"]),
     "speak": "The plan cannot stop instantly, because that would break the acceleration limit. It brakes first, carries on to about one point two meters, and then comes back to half a meter. Changing your mind is safe, and the motion stays smooth. But a plan that is moving takes time and distance to turn around."},
    {"screen": _code("Asking Questions About a Plan", QUESTIONS),
     "speak": "Three questions you can ask. Time left until asks how long a move would take, without disturbing anything. It is how lesson fifty-four point one's formula was checked. Duration is the length of the most recent calculate call's plan. Before you have called calculate at all it is zero. Is finished of t is true when t is at least the duration."},
    {"screen": _bul("A Trap in isFinished", ["isFinished(t) is t >= duration()", "On a brand new profile, duration() is 0.0", "So isFinished is true for every t, including zero", "Call calculate first, then ask", "Way 2 does not need it: use plan.equals(goal)"]),
     "speak": "That gives a trap. Is finished is t greater than or equal to duration. On a brand new profile the duration is zero, so is finished is true for every t, including zero. Call calculate first, then ask. Way one can use it with the timer's value. Way two does not need it, because of plan dot equals goal."},
    {"screen": _bul("The Profile Is Not a Controller", ["TrapezoidProfile produces setpoints: a position and a speed", "It sends no voltage anywhere", "Something else turns the plan into a voltage", "Feedback plus feedforward (Lesson 54.3), or a controller in the motor controller", "REV's SPARK has MAXMotion built in (Lesson 42.3)"]),
     "speak": "Trapezoid profile produces setpoints: a position and a speed. It sends no voltage anywhere. Something else has to turn, be at zero point four three meters, moving at zero point three five, into a motor voltage. That can be a feedback controller plus a feedforward, which is lesson fifty-four point three, or a controller that lives in the motor controller. Rev's spark has a profile built in, called max motion, from lesson forty-two point three. With it you may not need W P I Lib's profile at all. This chapter keeps the loop on the robot's computer, where you can see and log everything."},
    {"screen": _code("ProfiledPIDController", PPC),
     "speak": "When the plan is followed by a P I D controller, W P I Lib bundles the two. The first three numbers are k P, k I and k D, exactly as in a P I D controller, and the fourth argument is the constraints. Set a tolerance. Call reset once, when the real position is known. Then every loop, call calculate with the measurement and the goal, and you get the feedback voltage."},
    {"screen": _bul("What calculate Does, in Order", ["1. It stores the goal", "2. It steps its internal plan forward by one period, 0.02 s by default", "3. It runs its PID on the error between the new plan's position and your measurement", "The PID chases the setpoint, the moving plan, not the goal"]),
     "speak": "Calculate does three things in order, which you can see in W P I Lib's source. One, it stores the goal. Two, it steps its internal plan forward by one period, which is twenty milliseconds unless you give a different one as the last constructor argument. Three, it runs its P I D controller on the error between the new plan's position and your measurement, and returns the result. So the P I D controller is not chasing the goal. It is chasing the setpoint, the moving plan."},
    {"screen": _bul("Goal Versus Setpoint", ["Goal: where the mechanism should end up; getGoal()", "Setpoint: where the plan says it should be right now; getSetpoint(), position and velocity", "atSetpoint(): the measurement is within tolerance of the setpoint", "atGoal(): the plan has reached the goal and the measurement is within tolerance of it"]),
     "speak": "The two words now mean different things. The goal is where the mechanism should end up. The setpoint is where the plan says the mechanism should be right now. It has a position and a velocity. At setpoint is true when the measurement is within tolerance of the setpoint. At goal is true only when the plan has reached the goal and the measurement is within tolerance of it. The setpoint's velocity is the reason the profile matters beyond smoothness, because lesson fifty-four point three feeds it to a feedforward."},
    {"screen": _bul("The Tolerance Default", ["Never call setTolerance: the position tolerance is 0.05", "In whatever unit your position uses", "5 cm for an elevator in meters; about 2.9 degrees for an arm in radians", "setTolerance(position) or setTolerance(position, velocity)", "atGoal() is false until calculate has run once"]),
     "speak": "The tolerance matters. If you never call set tolerance, the position tolerance is zero point zero five, in whatever unit your position uses. That is five centimeters for an elevator in meters, but about two point nine degrees for an arm in radians. Set it on purpose, with a position, or a position and a velocity. Also, at goal is false until calculate has run at least once. Everything else you know from the P I D controller carries over, including enable continuous input for a turret."},
    {"screen": _bul("Reset: Where Does the Plan Start?", ["A new controller starts with a setpoint of position 0, speed 0", "Whatever the mechanism is really doing", "Elevator at 0.8 m, sent to 0.5 m: the plan starts at 0", "The error is 0.8 m the wrong way: the elevator is slammed downward"]),
     "speak": "A new profiled P I D controller starts with a setpoint of position zero, speed zero, whatever the mechanism is really doing. If the elevator is resting at point eight meters and you send it to half a meter without telling the controller, the plan starts at zero. The error is point eight meters the wrong way, and the controller slams the elevator downward."},
    {"screen": _bul("Reset on the Code Checker", ["No reset: first calculate(0.8, 0.5) gives -19.2 V, before the 12 V cap", "Plan afterward: position 0.000", "reset(0.8) first: -0.007 V", "Plan afterward: position 0.800"]),
     "speak": "On the course's code checker, with the gains above, here is the difference. With no reset, the first calculate gives negative nineteen point two volts, before the twelve volt cap, and the plan is at position zero. With reset of point eight first, it gives negative zero point zero zero seven volts, and the plan is at position point eight. That is a rounding error instead of a slam."},
    {"screen": _code("Reset Has Two Forms", RESET),
     "speak": "Reset sets the plan to where the mechanism really is, and clears the integral term. Use the first form for a mechanism at rest at a position. Use the second form for a mechanism that is moving."},
    {"screen": _bul("When to Call reset", ["Once at startup, when the first real measurement is available", "After the robot was disabled and someone pushed the arm by hand", "After the encoder was zeroed (Lesson 41.4)", "After a different controller drove the mechanism", "After a lost sensor came back"]),
     "speak": "Call reset once at startup, when the first real measurement is available. And call it again whenever the mechanism may have moved without this controller. After the robot was disabled and someone pushed the arm by hand. After the encoder was zeroed, as in lesson forty-one point four. After a different controller drove the mechanism. Or after a lost sensor came back."},
    {"screen": _bul("One Call per Loop", ["The plan advances by the period you gave, not the time that passed", "Two calls per loop: the plan runs twice as fast", "Test: 10 loops with two calls reached 0.120 m; one call reached 0.030 m", "A loop overrun (Lesson 51.4) is invisible to the plan: cure the overrun"]),
     "speak": "The plan advances by the period you gave, not by the time that really passed. That has two consequences. Call calculate once per loop. Calling it twice makes the plan run twice as fast. In a test, ten loops with two calls each moved the setpoint to point one two meters, which is where the plan is four tenths of a second along, although only two tenths had passed. One call per loop reached zero point zero three. And if the loop overruns, the plan does not know. It still moves twenty milliseconds per call. The fix is to cure the overrun."},
    {"screen": _bul("Which One to Use", ["TrapezoidProfile alone: a plan; you write the step, the PID call, the combination", "ProfiledPIDController: a plan and a PID output; almost nothing more than a plain PIDController", "Motor controller's own PID: TrapezoidProfile, send it the plan's position", "Feedforward speed: the held state, or getSetpoint().velocity"]),
     "speak": "Which one to use? Trapezoid profile alone gives you a plan, and you write the step each loop, the P I D call, and the combination. Profiled P I D controller gives you a plan and a P I D output that follows it, with almost nothing more to write than for a plain P I D controller. With a motor controller's own P I D, use the profile alone and send it the plan's position. For a subsystem that runs its loop on the robot, profiled P I D controller is the short way, and lesson fifty-four point three uses it."},
    {"screen": _bul("Common Pitfalls (1)", ["Forgetting reset", "Calling isFinished before calculate", "Comparing the measurement with the goal to decide the move is done", "Calling calculate twice in one loop"]),
     "speak": "Pitfalls. Forgetting reset. The plan starts at position zero, and the first output is a violent jump toward zero. Calling is finished on a profile before calculate. It answers true at once. Comparing the measurement with the goal to decide the move is done. Use at goal, which also needs the plan itself to have arrived. And calling calculate twice in one loop, for example once to get the voltage and once to log it. Call once and keep the result."},
    {"screen": _bul("Common Pitfalls (2)", ["Leaving the default tolerance of 0.05", "Mixing up goal and setpoint", "Examples that give the profile its goal or start in the constructor", "Passing Constraints that are zero or negative"]),
     "speak": "More pitfalls. Leaving the default tolerance on a mechanism whose unit makes zero point zero five too big or too small. Mixing up goal and setpoint. Feedforward wants the setpoint's velocity. The goal's velocity is the velocity at the end of the move, normally zero. Examples that give the profile its goal or start in the constructor. In W P I Lib twenty twenty-seven the constructor takes only the constraints, so code written the other way does not match this version. And passing constraints that are zero or negative, which throws on the first run."},
    {"screen": _bul("Key Takeaways", ["new TrapezoidProfile(constraints); calculate(t, current, goal) returns the state t seconds from now", "In a loop: plan = profile.calculate(0.020, plan, goal)", "duration() and isFinished(t) describe the latest calculate: call it first", "ProfiledPIDController: goal is where you end up, setpoint is where to be now", "reset(position) when the real position is known; otherwise the plan starts at 0", "One calculate per loop; set the tolerance; use atGoal()"]),
     "speak": "Takeaways. Trapezoid profile makes a plan, and calculate returns the state the mechanism should be in, t seconds from now. In a loop, step the plan, and the goal can change at any time. Duration and is finished describe the latest calculate call, so call it first. Profiled P I D controller follows a built-in profile. Its goal is where you want to end up, and its setpoint is where the plan says to be now. Call reset when the real position is known. Call calculate once per loop, set the tolerance on purpose, and use at goal to decide a move is done."},
    {"screen": _bul("Try It Yourself", ["Add a ProfiledPIDController (24, 0, 0; limits 0.6 and 1.5) and print calculate(0.8, 0.5): about -19.19 V, plan at 0.0", "Add reset(0.8) first: about -0.007 V, plan at 0.8", "Step a plain profile (limits 1.0 and 2.0) 125 times to 2.0 m: prints 2.0 and 0.0", "Change the goal to 0.5 after step 60: the position rises past 1.1 first", "Delete the added lines"]),
     "speak": "The lesson page has a checklist for your laptop, in simulation. Print the output and plan position for a profiled P I D controller's calculate of point eight and half a meter. You should see about negative nineteen point one nine volts and a plan position of zero. Add reset of point eight first, and you should see about negative zero point zero zero seven volts and a plan position of point eight. Then step a plain profile a hundred twenty-five times, changing the goal to half a meter after step sixty. The position should rise past one point one first. Delete your added lines afterward."},
]
