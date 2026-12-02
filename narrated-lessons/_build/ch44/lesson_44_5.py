BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 44 &middot; Subsystems II: Advanced</div>
      <h1>Common Gotchas and the Pro Subsystem</h1>
      <p class="scr-sub">The deck's gotchas checked for 2027, and one finished subsystem to copy.</p>
    </div>''',
        "speak": "Lessons forty-four point one to forty-four point four added the pieces one at a time. This lesson does two jobs. It checks the four gotchas from the Team six three two eight deck against W P I lib 2027, along with what that deck, and most guides you will find online, gets wrong for this year. And it puts every piece into the one finished elevator, to use as a model for the team's other mechanisms.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The deck's four gotchas, checked</span></li>
      <li><span class="num">2</span><span>What older guides get wrong for 2027</span></li>
      <li><span class="num">3</span><span>The finished elevator</span></li>
      <li><span class="num">4</span><span>What makes it pro</span></li>
    </ul></div>''',
        "speak": "Here is the plan. The deck's four gotchas, checked. What older guides get wrong for twenty twenty-seven. The finished elevator. And what makes it pro.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Four Gotchas: All Still True</h2><ul>
      <li><span class="num">1</span><span>Standardize units early: meters and radians. Every number carries its unit in its name, and conversions live in the real IO (Lessons 34.3 and 43.2)</span></li>
      <li><span class="num">2</span><span>Simulation gear ratios: ElevatorSim takes gearing as a reduction above 1, so 10.0 means 10:1; keep shared numbers in one place (Lesson 44.4)</span></li>
      <li><span class="num">3</span><span>Tolerance: never test position == goal; PIDController.atSetpoint has a default of 0.05, which is 5 cm (Lesson 44.2)</span></li>
      <li><span class="num">4</span><span>Simulation divergence: a simulation does not model a loose bolt; use it for logic, tune on the robot (Lesson 44.4)</span></li>
    </ul></div>''',
        "speak": "The four gotchas, all still true. Standardize units early: meters and radians, with the unit in every name, and conversions in the real I O. Simulation gear ratios: the simulation's ratio must match the gearbox exactly, and a ten means ten to one. Tolerance: never test position equals goal. And simulation divergence: a simulation does not model a loose bolt, so use it for logic and tune on the robot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Older Guides: Control and Logging</h2><ul>
      <li><span class="num">1</span><span>Control in the subsystem's periodic(): no such method in Commands v3; control runs in commands through a private runControl, and a default command holds the goal</span></li>
      <li><span class="num">2</span><span>Logger.processInputs and Logger.recordOutput: those are AdvantageKit (Chapter 47); this chapter uses a plain inputs class and WPILib Telemetry</span></li>
      <li><span class="num">3</span><span>LoggedTunableNumber and kP.hasChanged(hashCode()): replaced by WPILib Tunables and a plain comparison; Chapter 45 builds a small class like 6328's on top</span></li>
    </ul></div>''',
        "speak": "The deck was written for twenty twenty-six and Advantage Kit. Control in the subsystem's periodic method: a Commands version three mechanism has none, so control runs in commands, through a private run control. Logger process inputs and record outputs are Advantage Kit, which comes in chapter forty-seven. This chapter uses a plain inputs class and W P I lib's telemetry. And logged tunable number is replaced by W P I lib's tunables. Chapter forty-five builds a small class like it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Older Guides: Commands and Math</h2><ul>
      <li><span class="num">1</span><span>runOnce(() -&gt; ...) to set a goal: Commands v3 mechanisms have run, runRepeatedly and idle, and no runOnce; use run(coroutine -&gt; ...)</span></li>
      <li><span class="num">2</span><span>ff.calculate(goalRad, 0.0) for an arm: correct for ArmFeedforward, but for ElevatorFeedforward in WPILib 2027 two numbers mean current and next velocity</span></li>
      <li><span class="num">3</span><span>DCMotor.getKrakenX60(1): Shockwave's motors are REV, so use DCMotor.getNEO(1) or getNeoVortex(1)</span></li>
      <li><span class="num">4</span><span>A profiled PID controller: ProfiledPIDController is still in WPILib 2027, but profiles are chapters 53 and 54</span></li>
    </ul></div>''',
        "speak": "Run once to set a goal: Commands version three mechanisms have run, run repeatedly and idle, and no run once, so use run with a coroutine. Feedforward with a goal and zero: right for an arm, but for the elevator feedforward in W P I lib twenty twenty-seven, two numbers mean current and next velocity. The Kraken motor in the simulation: Shockwave's motors are rev, so use the knee-oh or the neo vortex. And a profiled controller: that waits for chapters fifty-three and fifty-four.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Still Exists</h2><ul>
      <li><span class="num">1</span><span>SingleJointedArmSim, Mechanism2d and ArmFeedforward all still exist in WPILib 2027</span></li>
      <li><span class="num">2</span><span>Only the way they are wired in changed: periodic(), Logger, LoggedTunableNumber</span></li>
    </ul></div>''',
        "speak": "The deck's single jointed arm sim, mechanism two D and arm feedforward all still exist in W P I lib twenty twenty-seven. Only the way they are wired in changed: the periodic method, the logger, and logged tunable numbers.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Pro Subsystem: Part 1</div>
    <pre class="code"><code>public class Elevator implements Mechanism
{
    public enum State
    {
        IDLE, MOVING, HOLDING, HOMING
    }

    private static final double MIN_METERS = 0.0;
    private static final double MAX_METERS = 1.2;
    private static final double MAX_GOAL_METERS = 1.15;
    private static final double TOLERANCE_METERS = 0.02;
    private static final double MAX_VOLTS = 12.0;
    private static final double HOMING_VOLTS = 2.0;
    private static final double KV_VOLTS_PER_METER_PER_SECOND = 12.0;

    private final ElevatorIO io;
    private final ElevatorInputs inputs = new ElevatorInputs();
    private final DoubleSupplier kP;
    private final DoubleSupplier kG;
    private final PIDController feedback = new PIDController(0.0, 0.0, 0.0);
    private final ElevatorFeedforward feedforward =
        new ElevatorFeedforward(0.0, 0.0, KV_VOLTS_PER_METER_PER_SECOND);

    private double appliedKp = Double.NaN;
    private double appliedKg = Double.NaN;
    private boolean hasGoal = false;
    private double goalMeters = 0.0;
    private boolean homing = false;
    private double commandedVolts = 0.0;

    public Elevator(ElevatorIO io, DoubleSupplier kP, DoubleSupplier kG)
    {
        this.io = io;
        this.kP = kP;
        this.kG = kG;

        Scheduler.getDefault().addPeriodic(() -&gt; io.updateInputs(inputs));
        Scheduler.getDefault().addPeriodic(this::logTelemetry);
        setDefaultCommand(holdCommand());
    }

    public double getPositionMeters()
    {
        return inputs.positionMeters;
    }

    public boolean atGoal()
    {
        return hasGoal
            &amp;&amp; inputs.connected
            &amp;&amp; Math.abs(goalMeters - inputs.positionMeters) &lt;= TOLERANCE_METERS;
    }

    public State getState()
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
    }

    private void setGoal(double meters)
    {
        goalMeters = Math.max(MIN_METERS, Math.min(MAX_GOAL_METERS, meters));
        hasGoal = true;
    }

    // Apply a gain only when it has changed and is valid (Lesson 44.3)
    private void applyGains()
    {
        double newKp = kP.getAsDouble();
        if (newKp != appliedKp &amp;&amp; newKp &gt;= 0.0)
        {
            feedback.setP(newKp);
            appliedKp = newKp;
        }

        double newKg = kG.getAsDouble();
        if (newKg != appliedKg &amp;&amp; newKg &gt;= 0.0)
        {
            feedforward.setKg(newKg);
            appliedKg = newKg;
        }
    }
</code></pre>''',
        "speak": "Here is the finished elevator, with everything from the chapter in it. The state enum from forty-four point two. The constants and fields: gains as double suppliers, the controllers built with zero gains, and the stored facts. The constructor adds two side jobs, inputs first and telemetry second. At goal and get state, set goal, and apply gains with its validation.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Pro Subsystem: Part 2</div>
    <pre class="code"><code>    // One pass of the control loop (Lesson 44.1)
    private void runControl()
    {
        applyGains();
        double feedbackVolts = feedback.calculate(inputs.positionMeters, goalMeters);
        double feedforwardVolts = feedforward.calculate(0.0);
        send(feedbackVolts + feedforwardVolts, true);
    }

    // The one private door to the IO. Homing turns the travel stops off, because the
    // position cannot be trusted until the elevator has been zeroed.
    private void send(double volts, boolean useTravelStops)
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
        commandedVolts = limited;
        io.setVoltage(limited);
    }

    // A side job: it only reads and reports (Lesson 44.4)
    private void logTelemetry()
    {
        Telemetry.log("Elevator/connected", inputs.connected);
        Telemetry.log("Elevator/positionMeters", inputs.positionMeters);
        Telemetry.log("Elevator/goalMeters", goalMeters);
        Telemetry.log("Elevator/atGoal", atGoal());
        Telemetry.log("Elevator/state", getState());
        Telemetry.log("Elevator/commandedVolts", commandedVolts);
        Telemetry.log("Elevator/appliedVolts", inputs.appliedVolts);
        Telemetry.log("Elevator/currentAmps", inputs.currentAmps);
    }

    public Command holdCommand()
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

    public Command homeCommand()
    {
        return run(coroutine -&gt; {
            homing = true;
            send(-HOMING_VOLTS, false);
            coroutine.wait(Seconds.of(0.3));
            coroutine.waitUntil(() -&gt; Math.abs(inputs.velocityMetersPerSecond) &lt; 0.01);
            io.zeroPosition();
            setGoal(0.0);
        }).whenExited(() -&gt; homing = false).named("Home Elevator");
    }
}</code></pre>''',
        "speak": "Run control applies the gains, then adds feedback and feedforward, and sends the sum. Send is the one private door, with the cap, the connected check, and travel stops that homing turns off. It records the commanded volts. Log telemetry only reads. The hold command, the move to command and the home command follow, exactly as in lessons forty-four point one and forty-four point two.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Imports</div>
    <pre class="code"><code>import static org.wpilib.units.Units.Seconds;

import java.util.function.DoubleSupplier;
import org.wpilib.command3.Command;
import org.wpilib.command3.Mechanism;
import org.wpilib.command3.Scheduler;
import org.wpilib.math.controller.ElevatorFeedforward;
import org.wpilib.math.controller.PIDController;
import org.wpilib.telemetry.Telemetry;</code></pre>''',
        "speak": "The class needs these imports. Seconds from the units class, the double supplier, and the command, mechanism and scheduler classes from command three. The elevator feedforward and P I D controller from the math package. And telemetry.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Run of the Finished Elevator</h2><ul>
      <li><span class="num">1</span><span>0.02 s: IDLE at 0.000 m, no goal yet, 0 V</span></li>
      <li><span class="num">2</span><span>0.80 s: MOVING at 0.475 m, moveToCommand(0.6) is controlling</span></li>
      <li><span class="num">3</span><span>1.60 s: HOLDING at 0.585 m, within 2 cm, and the move has ended</span></li>
      <li><span class="num">4</span><span>2.40 s: HOLDING at 0.598 m, the default command holds the goal</span></li>
      <li><span class="num">5</span><span>3.20 s: HOMING at 0.600 m, homeCommand has started</span></li>
      <li><span class="num">6</span><span>4.00 s: HOMING at 0.450 m, driving down at -2 V</span></li>
      <li><span class="num">7</span><span>5.60 s: HOMING at 0.116 m, still driving down</span></li>
      <li><span class="num">8</span><span>6.40 s: HOLDING at 0.000 m, zeroed against the bottom</span></li>
    </ul></div>''',
        "speak": "This was run on the course's code checker, with a stand-in for telemetry, because the real class needs native libraries. Idle, with no goal. Moving at point four seven five. Holding from one point six seconds, and still at two point four. Homing from three point two, driving down at minus two volts, point one one six meters at five point six seconds. And at six point four seconds, holding at zero, zeroed against the bottom.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Makes It Pro, Part 1</h2><ul>
      <li><span class="num">1</span><span>The deck says an advanced subsystem is not more code but more predictable code</span></li>
      <li><span class="num">2</span><span>Hardware access is private: only the IO talks to a motor controller, and only the subsystem talks to the IO</span></li>
      <li><span class="num">3</span><span>One private door to the IO (send): the 12 V cap, the connected check and the travel stops are written once</span></li>
      <li><span class="num">4</span><span>Facts are stored once: goal, hasGoal and homing are fields; the state and atGoal are computed</span></li>
    </ul></div>''',
        "speak": "The deck's last slide says an advanced subsystem is not more code but more predictable code. Here is a checklist the finished elevator satisfies. Hardware access is private: only the I O talks to a motor controller, and only the subsystem talks to the I O. There is one private door to the I O, where the cap, the connected check and the travel stops are written once. And facts are stored once. The state and at goal are computed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Makes It Pro, Part 2</h2><ul>
      <li><span class="num">1</span><span>Control is one private method, run by commands; a default command keeps the mechanism held</span></li>
      <li><span class="num">2</span><span>Gains come in as suppliers and are applied only when they change and are valid</span></li>
      <li><span class="num">3</span><span>Reporting only reads</span></li>
      <li><span class="num">4</span><span>Public methods are small: read the position, ask atGoal or getState, or get a command</span></li>
      <li><span class="num">5</span><span>Everything but the real IO was run without the robot</span></li>
    </ul></div>''',
        "speak": "Control is one private method, run by commands, and a default command keeps the mechanism held. Gains come in as suppliers, and are applied only when they change and are valid. Reporting only reads. Public methods are small: read the position, ask at goal or get state, or get a command. Nothing else can touch the hardware. And everything but the real I O was run without the robot, so the first thing the hardware can reveal is a wiring or configuration problem.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Other Mechanisms</h2><ul>
      <li><span class="num">1</span><span>An arm uses ArmFeedforward: its gravity term is multiplied by the cosine of the angle, so the holding voltage changes as the arm swings</span></li>
      <li><span class="num">2</span><span>A flywheel has a speed goal instead of a position goal, and "at goal" means "at speed" (Lesson 43.4's shooter)</span></li>
      <li><span class="num">3</span><span>The pieces stay where they are</span></li>
    </ul></div>''',
        "speak": "For a different mechanism, the same structure holds with different numbers. An arm uses arm feedforward, whose gravity term is multiplied by the cosine of the angle, so the holding voltage changes as the arm swings. A flywheel has a speed goal instead of a position goal, and at goal means at speed, like lesson forty-three point four's shooter. The pieces stay where they are.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Copying the deck's periodic() code: it would never run</span></li>
      <li><span class="num">2</span><span>Using runOnce from a 2026 example: not in Commands v3</span></li>
      <li><span class="num">3</span><span>Passing ElevatorFeedforward.calculate a velocity and an acceleration</span></li>
      <li><span class="num">4</span><span>Forgetting that the deck assumes AdvantageKit: Logger, @AutoLog and LoggedTunableNumber are not WPILib classes</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Copying the deck's periodic code, which would never run. Using run once from a twenty twenty-six example. Passing the elevator feedforward a velocity and an acceleration. And forgetting that the deck assumes Advantage Kit: the logger, auto log and logged tunable number are not W P I lib classes.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Letting a command call io.setVoltage directly: it skips the limits in send</span></li>
      <li><span class="num">2</span><span>Skipping the checklist for a "quick" mechanism: it cannot be tested or simulated when you need it</span></li>
      <li><span class="num">3</span><span>Trusting the simulation's gains: tune on the robot, with tunables on and telemetry running</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Letting a command call the I O's set voltage directly, which skips the limits in send. Skipping the checklist for a quick mechanism: a small mechanism with direct motor calls is the one that cannot be tested or simulated when you need it. And trusting the simulation's gains. Tune on the robot, with tunables on and telemetry running.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>The deck's four gotchas are all still true in 2027</span></li>
      <li><span class="num">2</span><span>Older code differs in wiring: no periodic, no runOnce, Telemetry and Tunables instead of Logger and LoggedTunableNumber, a different feedforward calculate, REV motors</span></li>
      <li><span class="num">3</span><span>The finished elevator: private hardware, one send, stored facts and derived state, control in runControl, supplier gains, a read-only side job</span></li>
      <li><span class="num">4</span><span>A new mechanism follows the same structure with its own numbers</span></li>
      <li><span class="num">5</span><span>Everything except the real IO can be written and run without the robot</span></li>
    </ul></div>''',
        "speak": "Key takeaways. The deck's four gotchas are all still true in twenty twenty-seven. Older code differs in how it is wired: no periodic, no run once, telemetry and tunables instead of the logger, a different feedforward calculate, and rev motors. The finished elevator keeps hardware private, sends every voltage through send, stores facts and derives state, controls in run control, takes gains as suppliers, and reports from a read-only side job. Everything except the real I O runs without the robot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Replace Elevator.java with this lesson's class and add its imports; keep TUNING_MODE true and ElevatorIOSim</span></li>
      <li><span class="num">2</span><span>Make sure the printing side job prints the state</span></li>
      <li><span class="num">3</span><span>Bind the home command to autonomous: RobotModeTriggers.autonomous().onTrue(elevator.homeCommand())</span></li>
      <li><span class="num">4</span><span>Simulate: disabled shows 0.00 IDLE; Teleoperated rises to 0.50 HOLDING</span></li>
      <li><span class="num">5</span><span>Autonomous: HOMING while it drops toward 0 in about 2.5 to 3 seconds, then 0.00 HOLDING</span></li>
      <li><span class="num">6</span><span>Watch Telemetry, Elevator in the NetworkTables window; undo with git restore</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist for your laptop. Replace the elevator with this lesson's class, keep tuning mode true and the plain simulation, and bind the home command to autonomous. Disabled, you see idle. Teleoperated rises to half a meter and holds. Click autonomous, and the state becomes homing while the position drops, then holding at zero. Watch the telemetry in the network tables window, then undo your changes.",
    },
]
