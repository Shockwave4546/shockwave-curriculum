BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 44 &middot; Subsystems II: Advanced</div>
      <h1>Subsystem State</h1>
      <p class="scr-sub">Goals, measurements, an at-goal check and a derived state enum.</p>
    </div>''',
        "speak": "Lesson forty-four point one gave the elevator a goal and a control loop. Now other code wants to know things that are not a single number. Is it at the goal yet? Is it still moving? Is it busy zeroing itself? This lesson keeps three kinds of information apart, builds an at goal check, and adds a small state enum that never gets out of step with the facts.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Goal, measured and state</span></li>
      <li><span class="num">2</span><span>The at-goal check</span></li>
      <li><span class="num">3</span><span>A small state enum, derived not stored</span></li>
      <li><span class="num">4</span><span>Homing, and using the state</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Goal, measured and state, which are three different things. The at goal check. A small state enum, derived rather than stored. And homing, followed by how other code uses the state.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Goal, Measured and State Are Different</h2><ul>
      <li><span class="num">1</span><span>Goal: what we want, such as goalMeters. A command writes it through setGoal; it lives in a private field</span></li>
      <li><span class="num">2</span><span>Measured: what the hardware says, such as positionMeters. The IO writes it once per loop into the inputs object</span></li>
      <li><span class="num">3</span><span>State: what the mechanism is doing, such as HOLDING. Nobody writes it: it follows from the other two, through getState</span></li>
    </ul></div>''',
        "speak": "Three kinds of information. The goal is what we want. A command writes it, and it lives in a private field. The measured values are what the hardware says. The I O writes them once per loop into the inputs object. The state is what the mechanism is doing. Nobody writes it: it follows from the other two.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Facts and a Summary</h2><ul>
      <li><span class="num">1</span><span>The goal and the measurement are facts: someone wrote them, and each has exactly one home</span></li>
      <li><span class="num">2</span><span>The state is a summary of the facts</span></li>
      <li><span class="num">3</span><span>The usual bug: treating the summary as a third fact that must be kept up to date by hand</span></li>
    </ul></div>''',
        "speak": "The first two are facts. Someone wrote them, and each has exactly one home. The third is a summary of the facts. Keep that difference in mind, because the usual way a subsystem's state goes wrong is to treat the summary as a third fact that has to be kept up to date by hand.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The At-Goal Check</div>
    <pre class="code"><code>public boolean atGoal()
{
    return hasGoal
        &amp;&amp; inputs.connected
        &amp;&amp; Math.abs(goalMeters - inputs.positionMeters) &lt;= TOLERANCE_METERS;
}</code></pre>''',
        "speak": "Is the elevator at its goal? That is a question about two numbers, and it must never use double equals. A measured position hovers near the goal and is never exactly it. The answer is a tolerance. Three conditions: there is a goal, the sensor is connected, and the error is within the tolerance.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Conditions, Three Reasons</h2><ul>
      <li><span class="num">1</span><span>hasGoal: until a command sets a goal, "at the goal" has no meaning</span></li>
      <li><span class="num">2</span><span>inputs.connected: a silent sensor keeps a last known position that may look perfect (Lesson 43.2)</span></li>
      <li><span class="num">3</span><span>The tolerance: 2 cm here, chosen for the mechanism. Too small and it flickers; too large and it fires while the elevator is far off</span></li>
    </ul></div>''',
        "speak": "Each condition has a reason. Has goal: until some command sets a goal, at the goal means nothing, so the answer is no. Connected: a sensor that stopped talking still has a last known position that may look perfectly at goal. And the tolerance: two centimeters here. Too small and the check flickers or never becomes true. Too large and it fires while the elevator is still a long way off.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Not PIDController.atSetpoint?</h2><ul>
      <li><span class="num">1</span><span>Its default tolerance is 0.05: 5 cm for an elevator measured in meters, unless you call setTolerance</span></li>
      <li><span class="num">2</span><span>It returns false until calculate has been called at least once</span></li>
      <li><span class="num">3</span><span>It compares the last measurement the controller was given, which goes stale when the control loop is not running</span></li>
      <li><span class="num">4</span><span>A check written from inputs is always based on this loop's snapshot</span></li>
    </ul></div>''',
        "speak": "The P I D controller has its own at setpoint. Why not use it? Its default tolerance is point oh five, which is five centimeters for an elevator measured in meters. It returns false until calculate has been called at least once. And it compares the last measurement it was given, which goes stale whenever the control loop is not running. A check written from the inputs is always based on this loop's snapshot.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Small State Enum</div>
    <pre class="code"><code>public enum State
{
    IDLE, MOVING, HOLDING, HOMING
}</code></pre>''',
        "speak": "States give the facts names that the rest of the robot can use. Four of them: idle, moving, holding and homing.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Each State Means</h2><ul>
      <li><span class="num">1</span><span>IDLE: nobody has given the elevator a goal yet, so nothing drives it</span></li>
      <li><span class="num">2</span><span>MOVING: it has a goal and is not within the tolerance of it</span></li>
      <li><span class="num">3</span><span>HOLDING: it has a goal and is within the tolerance of it</span></li>
      <li><span class="num">4</span><span>HOMING: it is zeroing itself against the bottom</span></li>
    </ul></div>''',
        "speak": "Idle: nobody has given the elevator a goal yet, so nothing drives it. Moving: it has a goal and is not within the tolerance. Holding: it has a goal and is within the tolerance. Homing: it is zeroing itself against the bottom, which the next section covers.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Decisions Versus Descriptions</h2><ul>
      <li><span class="num">1</span><span>Lesson 25.4's intake had a stored currentState: its states were decisions, made by a button or a sensor</span></li>
      <li><span class="num">2</span><span>The elevator's states are descriptions of a goal and a measurement that already exist</span></li>
      <li><span class="num">3</span><span>A stored field for a description is a risk</span></li>
    </ul></div>''',
        "speak": "Lesson twenty-five point four stored a current state field, because that intake's states were decisions: a driver pressed a button, a sensor flipped, and the machine had to remember where it was. The elevator's states are different. They are descriptions of a goal and a measurement that already exist. That makes a stored field a risk.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Obvious Version, and Its Bug</div>
    <pre class="code"><code>// Do not write it this way
public Command moveToCommand(double goalMeters)
{
    return run(coroutine -&gt; {
        state = State.MOVING;
        setGoal(goalMeters);
        while (!atGoal())
        {
            runControl();
            coroutine.yield();
        }
        state = State.HOLDING;
    }).named("Move Elevator To " + goalMeters + " m");
}</code></pre>''',
        "speak": "Here is the obvious version, and its bug. The command sets the state to moving, runs, then sets it to holding on the last line. When another command cancels this one halfway, the last line never runs. The state stays moving for ever while the elevator sits still. Every command must remember to update a second copy of the truth, and one forgotten line leaves a lie.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Fix: Derive the State</div>
    <pre class="code"><code>public State getState()
{
    if (homing)
    {
        return State.HOMING;
    }
    if (!hasGoal)
    {
        return State.IDLE;
    }
    return atGoal() ? State.HOLDING : State.MOVING;
}</code></pre>''',
        "speak": "The fix is to store only the facts, and derive the state when someone asks. The stored facts are the goal, has goal and homing, plus the measurement. Get state reads them in order of importance, so it can never disagree with them. Cancel any command at any time and the state is still correct, because it is computed from what is true now.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Run of the Whole Subsystem</h2><ul>
      <li><span class="num">1</span><span>0.02 s: IDLE at 0.000 m, no goal yet</span></li>
      <li><span class="num">2</span><span>0.80 s: MOVING at 0.475 m, a command set a goal of 0.6 m</span></li>
      <li><span class="num">3</span><span>1.60 s: HOLDING at 0.585 m, within 2 cm</span></li>
      <li><span class="num">4</span><span>2.40 s: HOLDING at 0.598 m, the default command keeps holding</span></li>
      <li><span class="num">5</span><span>3.20 s: HOMING at 0.600 m, the home command just started</span></li>
      <li><span class="num">6</span><span>4.00 s: HOMING at 0.450 m, driving down slowly</span></li>
      <li><span class="num">7</span><span>6.40 s: HOLDING at 0.000 m, zeroed and holding the bottom</span></li>
    </ul></div>''',
        "speak": "Here is a run on the course's code checker, asking for the state every eight tenths of a second. Idle at the start, with no goal. Moving at point four seven five meters. Holding at one point six seconds, within two centimeters. Still holding at two point four. Homing from three point two seconds, driving down, at point four five meters at four seconds. And at six point four seconds, holding at zero, zeroed against the bottom.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Homing: A State With a Flag</div>
    <pre class="code"><code>public Command homeCommand()
{
    return run(coroutine -&gt; {
        homing = true;
        send(-HOMING_VOLTS, false);
        coroutine.wait(Seconds.of(0.3));
        coroutine.waitUntil(() -&gt; Math.abs(inputs.velocityMetersPerSecond) &lt; 0.01);
        io.zeroPosition();
        setGoal(0.0);
    }).whenExited(() -&gt; homing = false).named("Home Elevator");
}</code></pre>''',
        "speak": "Lesson forty-one point four explained that a relative encoder counts from wherever it was at power-on. A homing command drives the elevator slowly down until it stops against the frame, then zeroes the encoder. It waits point three seconds, because a motor that is still starting is not moving yet, then waits until the speed is almost zero. The homing flag is a fact, and when exited clears it however the command ends.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Homing Needs the Travel Stops Off</div>
    <pre class="code"><code>private void send(double volts, boolean useTravelStops)
{
    double limited = Math.max(-MAX_VOLTS, Math.min(MAX_VOLTS, volts));

    if (!inputs.connected)
    {
        limited = 0.0;
    }
    if (useTravelStops &amp;&amp; inputs.positionMeters &gt;= MAX_METERS &amp;&amp; limited &gt; 0.0)
    {
        limited = 0.0;
    }
    if (useTravelStops &amp;&amp; inputs.positionMeters &lt;= MIN_METERS &amp;&amp; limited &lt; 0.0)
    {
        limited = 0.0;
    }
    io.setVoltage(limited);
}</code></pre>''',
        "speak": "Homing needs one change to the private voltage method. While the position is not trustworthy, the travel stops must be off, otherwise a stale encoder that says zero would refuse any downward voltage. The method gets a second parameter. It is still the one private door: the twelve volt cap and the connected check apply to homing too. Only the homing command passes false.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Default Command With No Goal</div>
    <pre class="code"><code>public Command holdCommand()
{
    return runRepeatedly(() -&gt; {
        if (hasGoal)
        {
            runControl();
        }
        else
        {
            send(0.0, true);
        }
    }).withPriority(Command.LOWEST_PRIORITY).named("Hold Elevator");
}</code></pre>''',
        "speak": "The default command also changes now that a goal can be missing. With no goal it sends zero volts; once there is a goal, it controls toward it. And set goal now also sets has goal to true, after limiting the goal.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Using the State</div>
    <pre class="code"><code>public final Trigger isReady = new Trigger(() -&gt; getState() == State.HOLDING);</code></pre>''',
        "speak": "Because get state and at goal only read, any code can call them safely. A command can wait with wait until at goal. Other code can turn the check into a trigger, as in lesson thirty-nine point one. An L E D subsystem can show a color per state, and lesson forty-four point four logs it. W P I lib 2027 also has a state machine class, but the elevator does not need it: its state is a description, so an enum and one method are enough.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Comparing a measured position to the goal with ==: use a tolerance</span></li>
      <li><span class="num">2</span><span>An at-goal check that ignores connected</span></li>
      <li><span class="num">3</span><span>Storing the state in a field that every command must update: store the facts, derive the state</span></li>
      <li><span class="num">4</span><span>Two copies of the same fact, such as a goal in the subsystem and another in a command</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Comparing a measured position to the goal with double equals. Use a tolerance. An at goal check that ignores connected. Storing the state in a field that every command must update, where one canceled command skips its update and the state lies. And two copies of the same fact, which will eventually disagree. Keep one home for each fact.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Letting the travel stops block homing: a stale encoder reading 0 refuses any downward voltage</span></li>
      <li><span class="num">2</span><span>Not clearing a flag when a command is canceled: put the cleanup in whenExited</span></li>
      <li><span class="num">3</span><span>Choosing a tolerance by guessing</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Letting the travel stops block homing. After a power-up with the elevator halfway up, the encoder reads zero, so the bottom stop refuses any downward voltage. Not clearing a flag when a command is canceled: put the cleanup in when exited, which runs however the command ends. And choosing a tolerance by guessing, which is too tight or too loose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Keep three things apart: the goal, the measured values and the state</span></li>
      <li><span class="num">2</span><span>atGoal compares the error to a tolerance, never with ==, and is false with no goal or no connection</span></li>
      <li><span class="num">3</span><span>Derive the state in getState from stored facts instead of storing it</span></li>
      <li><span class="num">4</span><span>A homing command zeroes the encoder; the homing flag is cleared in whenExited, and the travel stops are skipped while homing</span></li>
      <li><span class="num">5</span><span>The default command sends 0 V until there is a goal, then holds it</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Keep the goal, the measured values and the state apart. At goal compares the error to a tolerance, and is false with no goal or no connection. For a closed-loop mechanism, derive the state from stored facts so it cannot go out of step. Homing zeroes the encoder against the frame, with its flag cleared in when exited and the travel stops skipped. And the default command sends zero volts until there is a goal.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add the State enum, hasGoal, homing, getState and the new atGoal; set hasGoal in setGoal; replace holdCommand</span></li>
      <li><span class="num">2</span><span>Extend the printing side job to print elevator.getState()</span></li>
      <li><span class="num">3</span><span>Simulate disabled: position 0.00 IDLE. Teleoperated: MOVING, then HOLDING</span></li>
      <li><span class="num">4</span><span>Set TOLERANCE_METERS to 0.2: HOLDING shows too early. Then put it back to 0.02</span></li>
      <li><span class="num">5</span><span>Undo your changes with git restore</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist for your laptop. Add the state enum, the two new fields and get state, then print the state from the side job. Disabled, you should see idle. In teleoperated, the state goes from moving to holding. Then set the tolerance to point two and see holding appear too early. Put it back, and undo your changes.",
    },
]
