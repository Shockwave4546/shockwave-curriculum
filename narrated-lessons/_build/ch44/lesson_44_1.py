BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 44 &middot; Subsystems II: Advanced</div>
      <h1>Control in the Loop</h1>
      <p class="scr-sub">Where the control code lives in a Commands v3 subsystem.</p>
    </div>''',
        "speak": "Lesson forty-three point four finished the elevator's structure, but its control was the simplest possible. This chapter makes the same elevator a real closed-loop subsystem. This lesson answers the first question: where does the control code live, now that a Commands version three mechanism has no periodic method? Tuning theory waits for Control Theory, in chapters fifty-three and fifty-four. The gains here are made-up numbers.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Three places control could live</span></li>
      <li><span class="num">2</span><span>Feedback and feedforward</span></li>
      <li><span class="num">3</span><span>The elevator, now with a goal</span></li>
      <li><span class="num">4</span><span>Gravity, and what feedforward buys you</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Three places control could live. The two controllers, feedback and feedforward. The elevator, now with a goal. And what feedforward buys you when gravity is pulling the carriage down.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Places Control Could Live</h2><ul>
      <li><span class="num">1</span><span>An addPeriodic side job: no. Side jobs have no requirements and should not control a mechanism, so one would fight the command that owns the elevator</span></li>
      <li><span class="num">2</span><span>The body of each command: partly. Every command needs its own copy, and when one ends, nothing holds the elevator</span></li>
      <li><span class="num">3</span><span>A private method in the subsystem, called by whichever command is running: yes. One copy, and a default command can call it too</span></li>
    </ul></div>''',
        "speak": "In Commands version two, control lived in the subsystem's periodic method. Version three has none, so there are three candidates. A side job: no. Side jobs have no requirements, so one would fight whichever command owns the elevator. The body of each command: partly. Every command needs its own copy, and when a command ends, nothing holds the elevator. A private method in the subsystem, called by whichever command is running: yes. One copy, and a default command can call it too.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Shape of This Chapter</h2><ul>
      <li><span class="num">1</span><span>The subsystem keeps a goal: where it should be</span></li>
      <li><span class="num">2</span><span>One private method, runControl, does one pass of the control loop toward that goal</span></li>
      <li><span class="num">3</span><span>Commands set the goal and keep calling runControl</span></li>
      <li><span class="num">4</span><span>A default command calls it all the time, so the elevator holds its last goal</span></li>
    </ul></div>''',
        "speak": "That third choice is the shape of this chapter. The subsystem keeps a goal, which is where it should be. One private method, run control, does one pass of the control loop toward that goal. Commands set the goal and keep calling run control. And a default command calls it all the time, so the elevator holds its last goal.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Feedback: PIDController</div>
    <pre class="code"><code>PIDController feedback = new PIDController(24.0, 0.0, 0.0);
double volts = feedback.calculate(positionMeters, goalMeters);</code></pre>''',
        "speak": "Feedback looks at the error, the difference between where the elevator should be and where it is, and reacts to it. W P I lib's class for it is the P I D controller. You give it three gains. Calculate takes the measurement first and the setpoint, the goal, second.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the PIDController</h2><ul>
      <li><span class="num">1</span><span>The three numbers are the gains kP, kI and kD; only kP is used here</span></li>
      <li><span class="num">2</span><span>The output is 24.0 times (goal minus position): 24 volts for each meter of error</span></li>
      <li><span class="num">3</span><span>So the output is in volts, because the gain is in volts per meter</span></li>
      <li><span class="num">4</span><span>Argument order: measurement first, setpoint second</span></li>
    </ul></div>''',
        "speak": "The three constructor numbers are the gains K P, K I and K D. Only K P is used here, so the output is twenty-four times the error: twenty-four volts for each meter. That is why the output is in volts: the gain's unit is volts per meter. And remember the argument order. The measurement comes first, and the setpoint, the goal, comes second.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Feedforward: ElevatorFeedforward</div>
    <pre class="code"><code>ElevatorFeedforward feedforward = new ElevatorFeedforward(0.0, 0.5, 12.0);
double volts = feedforward.calculate(0.0);</code></pre>''',
        "speak": "Feedforward does not look at the error at all. It uses what we know about the mechanism to guess the voltage it needs. W P I lib's class for an elevator is the elevator feedforward. Its constructor takes three gains, and calculate takes the velocity we want.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the ElevatorFeedforward</h2><ul>
      <li><span class="num">1</span><span>kS: volts to overcome friction</span></li>
      <li><span class="num">2</span><span>kG: volts to hold the carriage up against gravity</span></li>
      <li><span class="num">3</span><span>kV: volts for each meter per second of speed</span></li>
      <li><span class="num">4</span><span>calculate(0.0): velocity zero gives exactly kG</span></li>
      <li><span class="num">5</span><span>The two outputs add together: feedback corrects what feedforward missed</span></li>
      <li><span class="num">6</span><span>Version note: two numbers mean current velocity and next velocity; use the one-number form</span></li>
    </ul></div>''',
        "speak": "The three gains: K S, volts to overcome friction. K G, volts to hold the carriage up against gravity. K V, volts for each meter per second of speed. For an elevator that should stay still, the velocity is zero, and the answer is exactly K G. The two outputs add together. A version note: in W P I lib twenty twenty-seven, the two-number form means current velocity and next velocity, so older velocity and acceleration code means something else. Use the one-number form.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Elevator, Now With a Goal: Part 1</div>
    <pre class="code"><code>public class Elevator implements Mechanism
{
    private static final double MIN_METERS = 0.0;
    private static final double MAX_METERS = 1.2;
    private static final double MAX_GOAL_METERS = 1.15;
    private static final double TOLERANCE_METERS = 0.02;
    private static final double MAX_VOLTS = 12.0;

    // Example gains for this lesson's elevator, not Shockwave's real ones
    private static final double KP_VOLTS_PER_METER = 24.0;
    private static final double KG_VOLTS = 0.5;
    private static final double KV_VOLTS_PER_METER_PER_SECOND = 12.0;

    private final ElevatorIO io;
    private final ElevatorInputs inputs = new ElevatorInputs();
    private final PIDController feedback = new PIDController(KP_VOLTS_PER_METER, 0.0, 0.0);
    private final ElevatorFeedforward feedforward =
        new ElevatorFeedforward(0.0, KG_VOLTS, KV_VOLTS_PER_METER_PER_SECOND);

    private double goalMeters = 0.0;

    public Elevator(ElevatorIO io)
    {
        this.io = io;
        Scheduler.getDefault().addPeriodic(() -&gt; io.updateInputs(inputs));
        setDefaultCommand(holdCommand());
    }

    public double getPositionMeters()
    {
        return inputs.positionMeters;
    }

    public boolean atGoal()
    {
        return inputs.connected &amp;&amp; Math.abs(goalMeters - inputs.positionMeters) &lt;= TOLERANCE_METERS;
    }

    private void setGoal(double meters)
    {
        goalMeters = Math.max(MIN_METERS, Math.min(MAX_GOAL_METERS, meters));
    }
</code></pre>''',
        "speak": "Here is the elevator from lesson forty-three point four, with its control moved into one place. The constants include made-up gains, labeled as examples. The subsystem builds a P I D controller and a feedforward, and keeps the goal as a field. The constructor still adds the input side job and sets a default command. The at goal check and set goal come next.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Elevator, Now With a Goal: Part 2</div>
    <pre class="code"><code>    // One pass of the control loop: the voltage that moves the elevator toward the goal
    private void runControl()
    {
        double feedbackVolts = feedback.calculate(inputs.positionMeters, goalMeters);
        double feedforwardVolts = feedforward.calculate(0.0);
        setVoltage(feedbackVolts + feedforwardVolts);
    }

    private void setVoltage(double volts)
    {
        double limited = Math.max(-MAX_VOLTS, Math.min(MAX_VOLTS, volts));

        if (!inputs.connected)
        {
            limited = 0.0;
        }
        if (inputs.positionMeters &gt;= MAX_METERS &amp;&amp; limited &gt; 0.0)
        {
            limited = 0.0;
        }
        if (inputs.positionMeters &lt;= MIN_METERS &amp;&amp; limited &lt; 0.0)
        {
            limited = 0.0;
        }
        io.setVoltage(limited);
    }

    public Command holdCommand()
    {
        return runRepeatedly(this::runControl)
            .withPriority(Command.LOWEST_PRIORITY)
            .named("Hold Elevator");
    }

    public Command moveToCommand(double goalMeters)
    {
        return run(coroutine -&gt; {
            setGoal(goalMeters);
            while (!atGoal())
            {
                runControl();
                coroutine.yield();
            }
        }).named("Move Elevator To " + goalMeters + " m");
    }
}</code></pre>''',
        "speak": "Run control is the only place that calls the controllers. Feedback plus feedforward become one voltage, and that voltage goes through set voltage, the private door from lesson forty-three point four. The hold command runs run control repeatedly at the lowest priority. The move to command stores the goal, then keeps calling run control until the elevator is at goal.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Changed From Lesson 43.4</h2><ul>
      <li><span class="num">1</span><span>The goal is a field: setGoal stores it, limited to the allowed range</span></li>
      <li><span class="num">2</span><span>runControl is the only place that calls the controllers; its voltage still goes through setVoltage, so the 12 V cap, the connected check and the travel stops apply</span></li>
      <li><span class="num">3</span><span>When the move ends, the default holdCommand keeps calling runControl, so the elevator holds its position</span></li>
      <li><span class="num">4</span><span>MAX_GOAL_METERS is 1.15, not 1.2: a goal exactly at the top stop would be blocked</span></li>
      <li><span class="num">5</span><span>The default command has the lowest priority, so any other command can replace it</span></li>
    </ul></div>''',
        "speak": "What changed? The goal is a field, so every command and the default command agree on it. Run control is the only place that calls the controllers, and its voltage still goes through the private door, so the limits apply. When a move ends, the hold command keeps the elevator actively held, instead of relying on brake mode. The goal stops a little short of the top, because a goal at the stop would block the small upward voltage that gravity needs. And the default command has the lowest priority.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Gravity Needs a Simulation That Has Gravity</div>
    <pre class="code"><code>private static final double GRAVITY_VOLTS = 0.5;</code></pre>
    <pre class="code"><code>double targetSpeed = (appliedVolts - GRAVITY_VOLTS) / 12.0 * FREE_SPEED_METERS_PER_SECOND;</code></pre>''',
        "speak": "Lesson forty-three point three's simulation has no gravity, so K G could not matter. Give the simulation's update inputs a constant, gravity volts, of one half, and change the target speed line to subtract it. The simulated elevator now needs half a volt just to stand still. The number is made up, like the rest of the simulation. A real elevator has its own measured number, which is what K G stands for.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Feedforward Buys You</h2><ul>
      <li><span class="num">1</span><span>Same code, same goal of 0.5 m; only KG_VOLTS differs</span></li>
      <li><span class="num">2</span><span>kG 0.0: 0.465 m at 1.5 s, 0.479 m at 3.0 s, and at goal never becomes true</span></li>
      <li><span class="num">3</span><span>kG 0.5: 0.485 m at 1.5 s and at goal true, 0.500 m at 3.0 s</span></li>
      <li><span class="num">4</span><span>Feedback alone settles where 24 times the error equals 0.5, about 2.1 cm short, just outside the 2 cm tolerance</span></li>
      <li><span class="num">5</span><span>The move command never finishes without feedforward</span></li>
    </ul></div>''',
        "speak": "Both runs used the same code, started at the bottom with a goal of half a meter. Only K G differed. With K G zero, feedback alone has to hold the carriage up, and it can only make a voltage when there is an error. The elevator settles about two point one centimeters short, just outside the tolerance, so at goal never becomes true and the move never finishes. With K G at half a volt, it reaches half a meter, and the move ends.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>A control loop in an addPeriodic side job: it sends voltages while a command thinks it owns the elevator</span></li>
      <li><span class="num">2</span><span>A separate control loop in every command: the copies drift apart, and nothing controls the elevator when a command ends</span></li>
      <li><span class="num">3</span><span>Swapping the arguments of PIDController.calculate: measurement first, setpoint second</span></li>
      <li><span class="num">4</span><span>Calling the two-number feedforward with old velocity and acceleration arguments</span></li>
    </ul></div>''',
        "speak": "Some pitfalls. A control loop in a side job, which sends voltages while a command thinks it owns the elevator. A separate loop in every command, so the copies drift apart. Swapping the arguments of calculate, which gives the error the wrong sign, and the elevator runs away from its goal. And passing old velocity and acceleration arguments to the two-number feedforward.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Skipping feedforward for a mechanism that fights gravity: it settles short by about kG divided by kP</span></li>
      <li><span class="num">2</span><span>Sending the control output around the private voltage method: the limits no longer apply</span></li>
      <li><span class="num">3</span><span>Setting a goal exactly at a travel stop: the stop blocks the small holding voltage</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Skipping feedforward for a mechanism that fights gravity, so it settles short by about K G divided by K P, and an at goal check can fail forever. Sending the control output around the private voltage method, so the limits and the connected check no longer apply. And setting a goal exactly at a travel stop. Keep goals a little inside the stops.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>No periodic in Commands v3: control runs in commands, and side jobs only read and report</span></li>
      <li><span class="num">2</span><span>The subsystem stores a goal and has one private runControl; a default command makes it hold</span></li>
      <li><span class="num">3</span><span>PID calculate(measurement, setpoint) is feedback; feedforward calculate(0.0) gives kG</span></li>
      <li><span class="num">4</span><span>Add the two, send the sum through the one private voltage method</span></li>
      <li><span class="num">5</span><span>Without feedforward against gravity the elevator settles short, and a move may never end</span></li>
      <li><span class="num">6</span><span>Goals stay inside the limits; tuning theory is chapters 53 and 54</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Control runs in commands, not in side jobs, which only read and report. The subsystem stores a goal and has one private run control. The P I D controller is feedback and reacts to error. Feedforward with velocity zero gives K G, which holds the carriage against gravity. Add the two and send the sum through the one private voltage method. Without feedforward, the elevator settles short. Tuning theory comes in chapters fifty-three and fifty-four.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add GRAVITY_VOLTS to ElevatorIOSim and change the targetSpeed line</span></li>
      <li><span class="num">2</span><span>Replace Elevator.java with this lesson's class and add the imports</span></li>
      <li><span class="num">3</span><span>Simulate: the position settles at 0.50 and stays</span></li>
      <li><span class="num">4</span><span>Set KG_VOLTS to 0.0: it stops at 0.48, and the move never finishes</span></li>
      <li><span class="num">5</span><span>Restore 0.5, then try moveToCommand(5.0): the goal is limited to 1.15</span></li>
      <li><span class="num">6</span><span>Undo your changes with git restore</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist for your laptop. Add the gravity constant to the simulation, replace the elevator, and run the simulation. The position should settle at half a meter and stay there. Set K G to zero and it stops at point four eight, with the move still waiting. Then try a goal of five, and watch it limited to one point one five. Undo your changes when you finish.",
    },
]
