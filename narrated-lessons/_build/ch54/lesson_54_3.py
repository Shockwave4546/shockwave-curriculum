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


FIELDS = """private final ProfiledPIDController feedback = new ProfiledPIDController(
    KP_VOLTS_PER_METER, 0.0, 0.0,
    new TrapezoidProfile.Constraints(
        MAX_VELOCITY_METERS_PER_SECOND,
        MAX_ACCELERATION_METERS_PER_SECOND_SQUARED));
private final ElevatorFeedforward feedforward = new ElevatorFeedforward(
    0.0, KG_VOLTS, KV_VOLTS_PER_METER_PER_SECOND,
    KA_VOLTS_PER_METER_PER_SECOND_SQUARED);

private double lastSetpointVelocity = 0.0;
private boolean needsReset = true;"""

RUNCONTROL = """private void runControl()
{
    if (!inputs.connected)
    {
        needsReset = true;
        setVoltage(0.0);
        return;
    }
    if (needsReset)
    {
        feedback.reset(inputs.positionMeters, inputs.velocityMetersPerSecond);
        lastSetpointVelocity = feedback.getSetpoint().velocity;
        needsReset = false;
    }

    double feedbackVolts = feedback.calculate(inputs.positionMeters);
    double nextSetpointVelocity = feedback.getSetpoint().velocity;
    double feedforwardVolts =
        feedforward.calculate(lastSetpointVelocity, nextSetpointVelocity);
    lastSetpointVelocity = nextSetpointVelocity;

    setVoltage(feedbackVolts + feedforwardVolts);
}"""

GOAL = """private void setGoal(double meters)
{
    feedback.setGoal(Math.max(MIN_METERS, Math.min(MAX_GOAL_METERS, meters)));
}

public boolean atGoal()
{
    return inputs.connected && feedback.atGoal();
}"""

MOVETO = """public Command moveToCommand(double goalMeters)
{
    return run(coroutine -> {
        setGoal(goalMeters);
        while (!atGoal())
        {
            runControl();
            coroutine.yield();
        }
    }).named("Move Elevator To " + goalMeters + " m");
}"""

ARM = """ArmFeedforward feedforward = new ArmFeedforward(kS, kG, kV, kA);

// two numbers: angle and velocity, no acceleration
feedforward.calculate(position, velocity);
// three numbers: includes acceleration
feedforward.calculate(currentAngle, currentVelocity, nextVelocity);"""

BEATS = [
    {"screen": _title("The Complete Package", "Profile, feedforward and feedback, together in the elevator"),
     "speak": "Lesson fifty-four point two made a plan and a controller that follows it. Lesson forty-four point one added a feedforward for gravity. This lesson puts all three together in the elevator subsystem from chapters forty-three and forty-four. Nothing about its structure changes. The I O interface, the inputs, the simulation, the commands and the voltage method all stay as they were. Only the inside of run control grows."},
    {"screen": _bul("The Road Ahead", ["Three pieces, three questions", "One pass of the loop", "Why the feedforward takes two velocities", "The elevator with a profile", "What each piece buys you", "The same idea for an arm"]),
     "speak": "Here is the plan. Three pieces, and the question each one answers. One pass of the control loop. Why the feedforward takes two velocities. The elevator with a profile. What each piece buys you, measured in simulation. And the same idea for an arm. That is the benefit of the layout from chapter forty-three, and this lesson is where it pays off."},
    {"screen": _bul("Three Pieces, Three Questions (1)", ["Profile: TrapezoidProfile inside ProfiledPIDController", "Question: where should the mechanism be right now, and how fast?", "Looks at: the goal and the limits"]),
     "speak": "Three pieces, and each answers a different question. The profile, which is a trapezoid profile inside the profiled P I D controller, answers: where should the mechanism be right now, and how fast should it be moving? It looks at the goal and the limits."},
    {"screen": _bul("Three Pieces, Three Questions (2)", ["Feedforward: ElevatorFeedforward", "Question: what voltage does the plan need, if the mechanism behaves as the model says?", "Looks at: the plan's velocity, and its change", "Feedback: the PID part of ProfiledPIDController", "Question: how far off is the real mechanism from the plan, and what small voltage corrects it?"]),
     "speak": "The feedforward, elevator feedforward, answers: what voltage does the plan need, if the mechanism behaves as the model says? It looks at the plan's velocity, and how that velocity changes. The feedback, the P I D part of the profiled controller, answers: how far off is the real mechanism from the plan, and what small voltage corrects it? It looks at the measurement and the plan's position."},
    {"screen": _bul("How the Three Outputs Combine", ["The profile supplies the setpoint: a position and a velocity", "The feedforward turns the velocity into the bulk of the voltage", "The feedback adds a small correction", "Because the feedforward does most of the work, modest gains stay calm"]),
     "speak": "The three outputs combine simply. The profile supplies the setpoint, a position and a velocity. The feedforward turns the velocity into the bulk of the voltage. And the feedback adds a small correction. Because the feedforward already supplies most of the voltage, the feedback only has to fix what the model got wrong, so it can use modest gains and stay calm."},
    {"screen": _bul("One Pass of the Loop", ["1. Feedback first: feedback.calculate(position) advances the plan one loop", "2. Then read the setpoint: feedback.getSetpoint().velocity", "3. feedforward.calculate(lastSetpointVelocity, nextSetpointVelocity)", "4. Remember the velocity; send feedback plus feedforward through the voltage method"]),
     "speak": "This is run control in outline, and the order of the steps matters. Step one: feedback first. Calling calculate on the feedback advances the plan by one loop, and returns the P I D correction toward the new setpoint. Step two: then read the setpoint. Its velocity is now the plan's velocity for this loop. Step three: feedforward with two velocities, last loop's and this loop's. Step four: remember the velocity, then send feedback plus feedforward through the voltage method."},
    {"screen": _bul("Why Two Velocities?", ["WPILib 2027: ElevatorFeedforward.calculate(currentVelocity, nextVelocity)", "The velocity now, and the velocity one loop later", "Their difference is the acceleration: the kA term", "Older code passed velocity and acceleration to this same call: compiles, wrong voltage (Lesson 44.1)", "calculate(velocity) means calculate(velocity, velocity): no acceleration"]),
     "speak": "Why two velocities? In W P I Lib twenty twenty-seven, the elevator feedforward's calculate takes the velocity the mechanism has now, and the velocity you want it to have one loop later. Their difference is the acceleration, so the call includes the k A term, for speeding up and slowing down. Lesson forty-four point one warned that older code passed a velocity and an acceleration to this same call. That compiles, and gives the wrong voltage. The one-number form is the same as passing the same velocity twice. It assumes no acceleration."},
    {"screen": _bul("The Feedforward on the First Loop", ["kS = 0, kG = 0.5, kV = 12, kA = 1.2; velocity goes 0 to 0.03 m/s", "calculate(0.03), no acceleration: 0.860 V", "calculate(0.0, 0.03), speeding up: 2.486 V", "calculate(0.6, 0.6), cruising: 7.700 V", "calculate(0.0), stopped: 0.500 V, that is kG"]),
     "speak": "Here are the numbers, for this lesson's elevator, on the first loop of a move, when the plan's velocity goes from zero to zero point zero three. The one-number call, with no acceleration, gives zero point eight six volts. The two-number call, from zero to zero point zero three, gives two point four eight six volts. At a steady zero point six, the call gives seven point seven volts, which is k G plus twelve times zero point six. And stopped, it gives zero point five volts, which is just k G."},
    {"screen": _bul("The Voltage to Accelerate", ["About 1.6 V: the difference between the first two rows", "That is the voltage it takes to accelerate the carriage", "A feedforward that cannot see acceleration leaves all of it to the feedback", "kA of 0: the two-number call equals the one-number call"]),
     "speak": "The difference between the first two rows, about one point six volts, is the voltage it takes to accelerate the carriage. A feedforward that cannot see the acceleration leaves all of it to the feedback. And if k A is zero, the two-number call gives the same answers as the one-number call, so a forgotten k A has the same effect."},
    {"screen": _bul("The Elevator With a Profile", ["The plain PIDController is replaced by a ProfiledPIDController", "Inputs, IO interface and simulation are unchanged", "Limits and gains are private constants again", "Example numbers, not Shockwave's real ones"]),
     "speak": "Here is the elevator of lesson forty-four point one with the plain P I D controller replaced by a profiled P I D controller. The inputs, the I O interface and the simulation, with its gravity constant, are unchanged. The limits and gains are private constants again, in the same style as lesson forty-four point one. They are example numbers, not Shockwave's real ones. We will look at the new pieces one at a time."},
    {"screen": _code("The New Fields", FIELDS),
     "speak": "The new fields. A profiled P I D controller, built with the proportional gain and the two profile limits. An elevator feedforward with the four numbers: zero for friction, then k G, k V and k A. A variable that remembers the last setpoint velocity. And a flag called needs reset, which starts out true."},
    {"screen": _code("runControl", RUNCONTROL),
     "speak": "This is run control. If the sensor is not connected, set needs reset, send zero volts, and return. If needs reset is set, reset the plan to the elevator's real position and speed, remember the setpoint velocity, and clear the flag. Then the four steps. Feedback volts from calculate. Read the next setpoint velocity. Feedforward volts from the last and next velocities. Remember the next one. And send the sum through the voltage method."},
    {"screen": _code("Goal and atGoal", GOAL),
     "speak": "The goal lives inside the controller. Set goal clamps the request to the allowed range and hands it straight to the feedback. Run control calls calculate with no goal. If the goal were only passed inside run control, at goal would still compare the old goal with the plan, say yes, and a move command would end before it started. And at goal asks the controller."},
    {"screen": _code("moveToCommand", MOVETO),
     "speak": "The move command sets the goal, then loops until at goal is true, calling run control and yielding each time. The move ends when the plan has reached the goal and the real elevator is within two centimeters of it, not when the elevator merely passes by."},
    {"screen": _bul("What Changed From Lesson 44.1 (1)", ["The goal lives inside the controller; atGoal() asks it", "needsReset starts the plan from the real position and speed", "It is set again when the sensor is not connected", "One call per loop: runControl() is the only caller of feedback.calculate"]),
     "speak": "What changed from lesson forty-four point one. The goal lives inside the controller, and at goal asks the controller. Needs reset starts the plan from the elevator's real position and speed, using the rule from lesson fifty-four point two. It is set again whenever the inputs say the sensor is not connected, so the plan restarts from the truth when the sensor comes back. And run control is the only place that calls feedback calculate, and a command or the default command calls it once per loop, never both."},
    {"screen": _bul("What Changed From Lesson 44.1 (2)", ["A new move in the middle of a move is smooth (Lesson 25.3)", "Sent to 1.0 m, redirected to 0.2 m after 30 loops: never moved more than 1.2 cm per loop, ended at 0.199", "The default command still holds: the plan sits at the goal, feedforward is kG alone", "Chapter 45 moves constants into one place; Lesson 44.3's tunable gains extend to the profile"]),
     "speak": "A new move in the middle of a move is smooth. A command that needs the elevator replaces the running one, as in lesson twenty-five point three, and the plan simply continues from where it was toward the new goal. On the course's code checker, an elevator sent to one meter and redirected to two tenths after thirty loops never moved more than one point two centimeters in one loop. The default command still holds: the plan sits at the goal with a velocity of zero, so the feedforward is k G alone. Chapter forty-five moves constants into one place."},
    {"screen": _bul("What Each Piece Buys You", ["The same 0.5 m move on the real scheduler on the code checker", "Each row removes or weakens one piece", "Full package: calculate(last, next)", "One-number feedforward: calculate(next)", "kG only, like Lesson 44.1"]),
     "speak": "Now what each piece buys you. The same half meter move from the bottom, run on the real scheduler on the course's code checker. Each row removes or weakens one piece. The full package, with the two-velocity feedforward. The one-number feedforward, with no acceleration. And a constant k G only, like lesson forty-four point one."},
    {"screen": _bul("The Results", ["Full package: ends after 63 loops (1.26 s), furthest 0.501 m: follows the plan", "No acceleration term: 82 loops (1.64 s), furthest 0.531 m: overshoots by about 3 cm", "kG only: 105 loops (2.10 s), furthest 0.500 m: lags the plan and arrives late"]),
     "speak": "The full package ends the move after sixty-three loops, one point two six seconds, with a furthest position of zero point five zero one. It follows the plan, with no overshoot. With the one-number feedforward, the move ends after eighty-two loops, and the plan runs ahead, so the elevator overshoots by about three centimeters. With k G only, the move ends after one hundred five loops. The elevator lags the plan, and arrives late."},
    {"screen": _bul("Why Feedback Alone Cannot Do It", ["Without a velocity feedforward, the feedback does all the moving", "A PID can only act on an error that already exists", "The elevator trails the plan, then is going too fast at the end", "Largest gap between plan and elevator: 13 mm, 31 mm and 233 mm"]),
     "speak": "Without a feedforward that knows about the plan's velocity, the feedback has to do all the work of moving, and a P I D controller can only act on an error that already exists. The elevator trails the plan, and then, with feedback gains strong enough to catch up, it is still going too fast at the end. Measured another way, the largest gap between the plan and the elevator was thirteen millimeters with the full package, thirty-one with the one-number feedforward, and two hundred thirty-three with a constant k G."},
    {"screen": _bul("The Feedback Is Never Just for Show", ["Even the best row leaves 13 mm", "The simulation updates the elevator slightly differently from the feedforward formula", "That remainder is the feedback's job", "A real mechanism differs from its model by much more: friction, battery sag, wear"]),
     "speak": "The feedforward is not perfect even in the best row. This simulation updates the elevator in a simple way, and the feedforward formula assumes a slightly different one, so thirteen millimeters of difference remains. That remainder is exactly the job of the feedback. A real mechanism differs from its model by much more, in friction, battery sag and wear, so the feedback is never just for show."},
    {"screen": _code("The Same Idea for an Arm", ARM),
     "speak": "An arm follows the same recipe with arm feedforward, with the position in radians and the angle zero meaning horizontal, as in lesson forty-two point three. Its gravity term is k G times the cosine of the angle: biggest when the arm is horizontal, zero when it points straight up or down. The two-number call takes an angle and a velocity, with no acceleration. The three-number call includes acceleration, the way the elevator's two-number call does."},
    {"screen": _bul("Arm Cautions", ["The arm's two-number call is not the same shape as the elevator's (Lesson 44.5)", "With kA of 0.1 or more, the three-number call needs native libraries our practice tools lack", "No exercise here uses it", "If the angle wraps around, use enableContinuousInput (Chapter 53)"]),
     "speak": "Two things you can see in W P I Lib's source. The arm's two-number call is not the same shape as the elevator's two-number call, and lesson forty-four point five lists that. And the arm's three-number call, when k A is a tenth or more, needs native libraries that our practice tools do not have, so no exercise here uses it. If the arm's angle wraps around, use enable continuous input on the controller, from chapter fifty-three."},
    {"screen": _bul("Common Pitfalls (1)", ["Feeding the feedforward the goal's velocity", "Using calculate(velocity) and calling it done", "Mixing up which velocity is current and which is next", "Reading getSetpoint() before calling calculate"]),
     "speak": "Pitfalls. Feeding the feedforward the goal's velocity. It is zero for a move that ends at rest. The feedforward needs the setpoint's velocity, which changes during the move. Using the one-number call and calling it done. It compiles, it moves the elevator, and it ignores acceleration, so the end of the move overshoots. Mixing up which velocity is current and which is next. Swapped, the acceleration has the wrong sign. And reading the setpoint before calling calculate, so the feedforward is a loop late."},
    {"screen": _bul("Common Pitfalls (2)", ["Passing the goal only inside runControl", "Forgetting reset", "A goal at a travel stop", "Using an arm's feedforward calls like an elevator's", "Sending the sum around the private voltage method"]),
     "speak": "More pitfalls. Passing the goal only inside run control, so at goal sees the old goal and a move command may finish at once. Forgetting reset. A goal at a travel stop, which refuses the small voltage that holds the carriage, so keep goals a little inside it. Using an arm's feedforward calls like an elevator's, since the two-number calls mean different things. And sending the sum around the private voltage method. The twelve volt cap, the connected check and the travel stops must still apply."},
    {"screen": _bul("Key Takeaways", ["Three pieces: a profile, a feedforward and feedback", "One pass: calculate the feedback, read the setpoint velocity, feedforward with last and new velocity, remember it, add the voltages", "WPILib 2027: calculate(current, next) takes two velocities; their difference supplies kA", "Keep the goal inside the controller and ask atGoal()", "reset when the real position returns; calculate once per loop", "Dropping the acceleration term overshot by 3 cm; dropping velocity feedforward arrived late"]),
     "speak": "Takeaways. A complete mechanism controller has three pieces: a profile, a feedforward and feedback. One loop pass: calculate the feedback, read the setpoint velocity, give the feedforward the last and the new setpoint velocity, remember it, and add the two voltages. In W P I Lib twenty twenty-seven, the two-number call's difference supplies the k A term. Keep the goal inside the controller and ask at goal. Reset when the real position becomes known, and calculate once per loop. And feedback alone cannot do both jobs of the feedforward."},
    {"screen": _bul("Try It Yourself", ["Replace Elevator.java with the class in this lesson; keep the gravity constant in ElevatorIOSim", "Simulate, click Teleoperated: settles at 0.50 in about 1.3 s (63 loops on the checker)", "Use calculate(nextSetpointVelocity) only: 82 loops, up to about 0.53", "Use feedforwardVolts = KG_VOLTS: 105 loops, trails the plan", "Max velocity 0.3: about 1.9 s. Then undo with git restore"]),
     "speak": "The lesson page has a checklist, in simulation, in your project from lessons forty-three point one to forty-four point one. Replace the elevator with the class in this lesson, run, and click teleoperated. The position should rise and settle at point five in about one point three seconds. Change the feedforward to the one-number call, and the position should go up to about point five three before coming back. Replace it with k G alone, and the elevator trails the plan. Change the maximum velocity to point three, and the move takes about one point nine seconds. Then undo your changes with git restore."},
]
