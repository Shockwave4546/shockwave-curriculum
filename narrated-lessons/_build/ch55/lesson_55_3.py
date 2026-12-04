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


ENUM = """public enum State
{
    IDLE, SPINNING_UP, READY, FEEDING
}"""

GETSTATE = """public State getState()
{
    if (!spinRequested)
    {
        return State.IDLE;
    }
    if (!ready)
    {
        return State.SPINNING_UP;
    }
    return feedRequested ? State.FEEDING : State.READY;
}"""

TRANS = """private void request(double rpm, boolean feed)
{
    setpointRpm = Math.max(0.0, Math.min(MAX_SETPOINT_RPM, rpm));
    feedRequested = feed;
    spinRequested = true;
}

private void release()
{
    spinRequested = false;
    feedRequested = false;
}"""

CMDS = """public Command shootCommand(double rpm)
{
    return run(coroutine -> {
        request(rpm, true);
        while (true)
        {
            runControl();
            coroutine.yield();
        }
    }).whenExited(this::release).named("Shoot At " + rpm + " RPM");
}"""

TRIG = """public final Trigger feedAllowed = new Trigger(() -> getState() == State.FEEDING);

// In the code that wires the robot:
driver.rightTrigger().whileTrue(flywheel.shootCommand(3000.0));
flywheel.feedAllowed.whileTrue(feeder.feedCommand());"""

TIMEOUT = """Command shootForFourSeconds = flywheel.shootCommand(3000.0).withTimeout(Seconds.of(4.0));"""

BEATS = [
    {"screen": _title("Simple State Coordination", "A state is a summary of facts, and every state needs a way out"),
     "speak": "A shooter does more than one thing. It sits still until the driver wants it. It spins up. It waits until the speed is trustworthy. It lets game pieces through, and it recovers when one leaves. Other parts of the robot need to know which of these is happening: a feeder wants to know when it may push, a light wants to show it, an autonomous routine wants to wait for it. This lesson gives those situations names with an enum."},
    {"screen": _bul("The Road Ahead", ["Four states", "Facts in, state out", "Why not store the state?", "Transitions are commands and methods", "What drives a transition", "Avoiding states that cannot be left"]),
     "speak": "The plan. Four states. Facts in, state out. Why not simply store the state. Transitions as commands and methods. What drives a transition. And avoiding states that cannot be left. The rule that keeps a state machine simple is this: a state is a summary of facts, not a fact of its own, and every state must have a way out. Lesson forty-four point two built the same idea for the elevator."},
    {"screen": _code("Four States", ENUM),
     "speak": "Lesson eleven's enums are the right tool, because the flywheel is always in exactly one of a short list of named situations. Idle, spinning up, ready, and feeding."},
    {"screen": _bul("What Each State Means", ["IDLE: nobody asked it to spin; other code does nothing; it coasts", "SPINNING_UP: a speed is requested and it is not ready; wait, do not feed", "READY: speed requested and stable, nobody asked for a game piece; feed if asked", "FEEDING: ready, and a game piece requested; push it through"]),
     "speak": "Idle: nobody has asked the flywheel to spin. Other code does nothing, and the wheel coasts. Spinning up: a speed is requested and the flywheel is not ready. Wait, and do not feed. Ready: speed requested, stable, and nobody has asked for a game piece. Feed if asked. Feeding: ready, and a game piece has been requested. Push the game piece through."},
    {"screen": _bul("Which Are Facts?", ["spinRequested: a command sets it when it starts; cleanup clears it", "feedRequested: a shoot command asks for game pieces", "setpointRpm: a command, through request", "ready: the refresh job, once per loop, from the debounce", "The state is not on the list"]),
     "speak": "Which of these are facts that somebody has to write? Spin requested: a command writes it when it starts, and its cleanup when it ends. Feed requested: a shoot command asks for game pieces. Setpoint R P M: a command, through the request method. Ready: the refresh job, once per loop, from the measurement and the debounce of lesson fifty-five point two. The state is not on that list. Each state follows from the facts."},
    {"screen": _code("Derive the State From the Facts", GETSTATE),
     "speak": "Here is the method. If spin is not requested, the state is idle. Otherwise, if not ready, it is spinning up. Otherwise it is feeding when a feed was requested, and ready when it was not. Order matters. The checks run from the most important fact to the least, so the first one that applies wins."},
    {"screen": _bul("Why the Order Works", ["spinRequested first: nobody asked, so IDLE, even if the debouncer still says ready", "FEEDING needs ready true", "A game piece leaves: ready falls that very loop (rising debounce)", "State returns to SPINNING_UP by itself; the feeder stops in that loop", "Speed recovers: FEEDING again, no extra code"]),
     "speak": "Spin requested comes first, so a flywheel that nobody asked to spin is idle even if the debouncer still says ready for a moment. A feeding state can only exist if ready is true. So when a game piece leaves and the speed drops, ready falls in that very loop, and the state returns to spinning up by itself. The feeder, which only pushes while the state is feeding, stops in that same loop. When the speed recovers, the state is feeding again with no extra code, as long as the driver is still asking."},
    {"screen": _bul("A Shoot Command, Change by Change (1)", ["0.00 s: IDLE, 0 R P M, nobody asked", "0.50 s: SPINNING_UP, shoot command started", "2.60 s: FEEDING, 2977 R P M, inside tolerance for 0.25 s"]),
     "speak": "Here is a run on the course's code checker, with a fake clock. A shoot command for three thousand R P M is scheduled at half a second, a game piece leaves the wheel at six seconds, a drop of three hundred R P M, made up, and the command is canceled at nine seconds. Only the changes are listed. At zero: idle, nobody asked. At half a second: spinning up, the shoot command started. At two point six seconds: feeding, at twenty-nine seventy-seven R P M. The speed has been inside the tolerance for a quarter second."},
    {"screen": _bul("A Shoot Command, Change by Change (2)", ["6.00 s: SPINNING_UP, 2703 R P M, a game piece left: ready dropped at once", "6.82 s: FEEDING, 2977 R P M, recovered, driver still asking", "9.00 s: IDLE, 3000 R P M, command canceled"]),
     "speak": "At six seconds: spinning up, at twenty-seven oh three R P M. A game piece left, and ready dropped at once. At six point eight two: feeding again, recovered, with the driver still asking. At nine seconds: idle, at three thousand R P M, because the command was canceled. Nobody wrote go to spinning up at six seconds, and nobody wrote go to idle at nine. The facts changed, and get state reported the truth. A spin-up command, which never asks for a game piece, stops at ready and never reaches feeding."},
    {"screen": _bul("Why Not Store the State?", ["The tempting design: a field, state = READY wherever something happens", "A canceled command never reaches its last line", "State stays wrong forever: FEEDING with a feeder that keeps pushing", "Two copies of one truth disagree sooner or later", "Store the facts, derive the state"]),
     "speak": "The tempting design is a state field, with a line that sets it wherever something happens. Lesson forty-four point two showed what goes wrong. A command that is canceled never reaches its last line, and the state stays wrong forever. Here that would be feeding forever after the driver lets go, with a feeder that keeps pushing. Two copies of one truth, the stored state and the facts, disagree sooner or later. Store the facts, derive the state."},
    {"screen": _bul("When to Store a State", ["Only when the state remembers something the facts do not", "For example: one game piece per button press, or a timed sequence", "Commands v3 has a StateMachine class for that (Lesson 44.2)", "The flywheel follows from four facts: it does not need one"]),
     "speak": "Storing a state is the right tool only when the state remembers something the facts do not, such as one game piece per button press, or a timed sequence. W P I Lib twenty twenty-seven's Commands version three has a state machine class for that. The flywheel's states follow entirely from four facts, so it does not need one."},
    {"screen": _code("Transitions: Two Methods", TRANS),
     "speak": "The facts change in two places: in the methods the commands call, and in the cleanup that runs when they end. Request limits the setpoint between zero and the maximum, records whether to feed, and marks spin requested. Release clears both requests."},
    {"screen": _code("Transitions: A Command", CMDS),
     "speak": "The shoot command calls request with feed set to true, then loops forever, running the control and yielding each pass. The spin-up command is the same, except it asks for no game pieces. Both loop forever, because a flywheel is not done at its speed. And when exited runs release however the command ends: finished, canceled or interrupted. That one line is what keeps the facts honest."},
    {"screen": _bul("The Default Command", ["Lesson 38.2: a low-priority coastCommand()", "It sends 0 volts", "With no command running, the facts say IDLE and the motor coasts"]),
     "speak": "The default command, from lesson thirty-eight point two, is a low priority coast command that sends zero volts. So with no command running, the facts say idle, and the motor coasts."},
    {"screen": _bul("What Drives a Transition", ["A person: holding the shoot button starts a command; releasing ends it", "A sensor: the speed enters the tolerance", "A clock: stays inside for 0.25 s; a timeout can end a command", "Another mechanism: an autonomous routine starts the shoot command"]),
     "speak": "Four kinds of event change the facts, and the state follows. A person: the driver holds the shoot button, so a command starts and request sets the facts. Releasing ends the command, so release clears them. A sensor: the speed enters the tolerance. A clock: the speed stays inside for a quarter second, so the debounce makes ready true. A timeout can also end a command. And another mechanism: an autonomous routine starts the shoot command, the same as a person."},
    {"screen": _code("The Feeder Reads the State", TRIG),
     "speak": "Wire a button to the command with a trigger from lesson thirty-nine point one, and let the feeder read the state with another. Feed allowed is true while the state is feeding. The right trigger runs the shoot command while held. And while feed allowed is true, the feeder runs its feed command, and cancels it when the trigger falls. The flywheel never calls the feeder, and the feeder never calls the flywheel. The coupling is one trigger."},
    {"screen": _bul("Avoiding States That Cannot Be Left", ["1. A state that waits for something that never happens", "2. A state that depends on one caller cleaning up", "3. A command that can wait forever"]),
     "speak": "A state machine is only as good as its exits. Three things leave a state stuck, and each has a simple defense. One: a state that waits for something that never happens. Two: a state that depends on one caller cleaning up. Three: a command that can wait forever."},
    {"screen": _bul("1. Waiting for the Unreachable", ["Top speed: maxAchievableVelocity, 5900 R P M", "6500 with the limit raised out of the way: 5818 R P M after 8.5 s, still SPINNING_UP", "With the limit, the command asks for 5000: FEEDING at 4.54 s", "Defense: the clamp in request, MAX_SETPOINT_RPM, below what the voltage can reach"]),
     "speak": "One. Spinning up waits for the speed to reach the tolerance. Ask for a setpoint the wheel cannot reach and it waits forever. The example flywheel's top speed is fifty-nine hundred R P M. A shoot command for sixty-five hundred, with the limit raised out of the way to test, left the wheel at fifty-eight eighteen after eight and a half seconds, still spinning up and never ready. With the limit in place, the same command asks for five thousand, and the state reached feeding at four point five four seconds. The defense is the clamp in request, set below what the voltage can reach."},
    {"screen": _bul("2. Depending on One Caller", ["A stored state field is wrong after a canceled command", "Defense: store facts, derive the state", "Clear the facts in whenExited"]),
     "speak": "Two. A stored state field is left wrong when a command is canceled halfway. The defense is the one above: store facts, derive the state, and clear the facts in when exited."},
    {"screen": _code("3. A Timeout", TIMEOUT),
     "speak": "Three. An autonomous routine that says shoot, and wait until done, hangs the whole routine if the wheel never gets ready. A jammed wheel, a dead sensor, a flat battery. The defense is a timeout. With timeout ends the command, whatever it is doing, after the given time, and when exited still runs. Started at half a second in the same test run, this command ended at four and a half seconds, and the state went to idle."},
    {"screen": _bul("Every State Has an Exit", ["IDLE: leaves when a command starts", "SPINNING_UP: leaves when ready, or the command ends", "READY and FEEDING: leave when the speed leaves the band, or the command ends", "Any command can be canceled, and then the state is IDLE", "Check this whenever you add a state"]),
     "speak": "Every state in this machine can be left. Idle leaves when a command starts. Spinning up leaves when the wheel is ready, or the command ends. Ready and feeding leave when the speed leaves the band, or the command ends. The or the command ends is on every line, and it is what makes the machine safe. Any command can always be canceled, and when it is, the state is idle. Check that property whenever you add a state."},
    {"screen": _bul("Common Pitfalls (1)", ["Storing the state in a field every command must update", "Checking the facts in the wrong order", "Clearing the facts at the end of a command body", "A setpoint the wheel cannot reach"]),
     "speak": "Pitfalls. Storing the state in a field that every command must update. One canceled command skips its update, and the state lies. Checking the facts in the wrong order. Test the most important fact first, or you report ready for a wheel nobody asked to spin. Clearing the facts at the end of a command's body. A canceled command never gets there, so use when exited. And a setpoint the wheel cannot reach. The state waits forever, so limit the setpoint below max achievable velocity."},
    {"screen": _bul("Common Pitfalls (2)", ["No timeout on a routine that waits for READY", "Making the flywheel call the feeder", "Adding a state without checking its exits"]),
     "speak": "More pitfalls. No timeout on a routine that waits for ready. A stuck wheel hangs the whole routine, so add with timeout. Making the flywheel call the feeder. Then the two mechanisms cannot be tested or changed apart. Let a trigger on the state do the wiring. And adding a state without checking its exits. Every state needs a way out that does not depend on something that may never happen."},
    {"screen": _bul("Key Takeaways", ["Four states: IDLE, SPINNING_UP, READY, FEEDING; four facts", "getState() derives the state, most important fact first", "Transitions: request, release and whenExited; four kinds of event", "Other mechanisms read the state through a trigger", "Limit the setpoint, clear facts in whenExited, time out anything waiting for READY", "Store a state only to remember what facts cannot"]),
     "speak": "Takeaways. The four states are a summary, and the facts are spin requested, feed requested, the setpoint, and the debounced ready. Get state derives the state from the facts, most important first, so it survives any cancellation. Transitions are the methods commands call, and the cleanup in when exited. Other mechanisms read the state through a trigger. A state machine needs exits: limit the setpoint to a reachable speed, clear the facts in when exited, and time out anything that waits for ready. Store a state only to remember something the facts do not."},
    {"screen": _bul("Try It Yourself", ["1. Add a button that runs flywheel.shootCommand(3000.0) while held; log getState()", "2. Simulate: IDLE, then SPINNING_UP, FEEDING after about 2 s", "3. Release: IDLE at once, though the wheel still spins", "4. 6500: clamped to 5000, FEEDING after about 4 s; raise the limit to 7000: stuck SPINNING_UP", "5. Add withTimeout(4 s): IDLE after 4 s with the button held", "6. git restore"]),
     "speak": "These steps use the finished flywheel of the next lesson. One: add a button that runs the shoot command for three thousand while held, and log the state. Two: simulate. With the button up the state reads idle. Hold it: spinning up, then feeding after about two seconds. Three: release. The state returns to idle at once, although the wheel is still spinning. Four: ask for sixty-five hundred. The clamp makes it five thousand, and the state still reaches feeding. Raise the limit to seven thousand, and the state stays spinning up. Five: add a four second timeout, and the state returns to idle with the button still held. Six: git restore."},
]
