BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 47 &middot; AdvantageKit: AutoLogging</div>
      <h1>Logging Outputs</h1>
      <p class="scr-sub">Recording what the Elevator decides, and finishing the AdvantageKit Elevator.</p>
    </div>''',
        "speak": "Lesson forty-seven point two recorded everything the elevator learns from the outside world. This lesson records what it decides: the goal, the state, the voltage it commands. These are outputs in advantage kit's sense, any calculated value that could be recreated by running the code again on the same inputs. The lesson shows two ways to log them, helps you choose what is worth logging, and ends with the finished elevator, with telemetry gone.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Logger.recordOutput</span></li>
      <li><span class="num">2</span><span>@AutoLogOutput</span></li>
      <li><span class="num">3</span><span>Choosing what to log</span></li>
      <li><span class="num">4</span><span>The finished Elevator with AdvantageKit</span></li>
      <li><span class="num">5</span><span>Mechanisms</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Logger record output. The auto log output annotation. Choosing what to log. The finished elevator with advantage kit. And mechanisms.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Logger.recordOutput</div>
    <pre class="code"><code>// A number, with its unit stored as metadata so AdvantageScope can label it
Logger.recordOutput("Elevator/FeedbackVolts", feedbackVolts, Volts);
Logger.recordOutput("Elevator/GoalMeters", goalMeters, "meters");

// A WPILib measure keeps the unit you give it
Logger.recordOutputMeasure("Elevator/GoalDistance", Meters.of(goalMeters));

// Booleans, strings and arrays
Logger.recordOutput("Elevator/AtGoal", atGoal());
Logger.recordOutput("Elevator/Positions", new double[] {0.0, 0.6, 1.15});

// An enum is stored as its name, and geometry classes such as Pose2d are stored as structs
Logger.recordOutput("Elevator/State", getState());
Logger.recordOutput("Robot/Pose", pose);</code></pre>''',
        "speak": "Record output takes a key and a value and records one value under a name, at the moment you call it. It has a version for every type advantage kit can log. A number can carry a unit, stored as metadata so advantage scope can label it. A measure keeps its unit. Booleans, strings and arrays work. An enum is stored as its name, and geometry classes such as pose two D are stored as structs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How recordOutput Behaves</h2><ul>
      <li><span class="num">1</span><span>The key is a path: slashes make subtables. Stored under RealOutputs, so RealOutputs/Elevator/FeedbackVolts</span></li>
      <li><span class="num">2</span><span>In replay, outputs go under ReplayOutputs, so the two can be compared</span></li>
      <li><span class="num">3</span><span>Values persist until you record a new one. The file stores a value only when it changes</span></li>
      <li><span class="num">4</span><span>A unit makes a graph useful: AdvantageScope plots on the right axes</span></li>
    </ul></div>''',
        "speak": "The key is a path, and slashes make subtables. The value is stored under real outputs, so the first example lands at real outputs, elevator, feedback volts. When a log is replayed, outputs go under replay outputs instead, so the two can be compared. A recorded value persists on every later loop until you record a new one, and the file writer only stores it when it changes. A unit, as a unit object or a string, lets advantage scope plot on the right axes.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Rules for recordOutput</h2><ul>
      <li><span class="num">1</span><span>Main thread only: it is not thread-safe</span></li>
      <li><span class="num">2</span><span>It does nothing before Logger.start(). Earlier calls are silently dropped</span></li>
      <li><span class="num">3</span><span>Capitalize every part of the key, as AdvantageKit's examples and @AutoLogOutput do</span></li>
    </ul></div>''',
        "speak": "Three more rules. Main thread only: record output is not thread-safe, so call it only from the robot's normal loop, never from a thread you started. It does nothing before logger start, so earlier calls are silently dropped. And capitalize every part of the key, the way advantage kit's examples do, so all your keys look alike.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">@AutoLogOutput</div>
    <pre class="code"><code>@AutoLogOutput(unit = "meters")
private double goalMeters = 0.0;

@AutoLogOutput
public boolean atGoal()
{
    return hasGoal &amp;&amp; inputs.connected &amp;&amp; Math.abs(goalMeters - inputs.positionMeters) &lt;= TOLERANCE_METERS;
}</code></pre>''',
        "speak": "Writing a record output call for every number gets repetitive. The auto log output annotation marks a field or a method to be logged automatically. Advantage kit finds these once, at start-up, and records them every loop, after your code has run, so they show the loop's final values. Private fields and methods work.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How @AutoLogOutput Names and Finds Things</h2><ul>
      <li><span class="num">1</span><span>Default key: class name, a slash, then the name with get removed and the first letter capitalized. goalMeters in Elevator is Elevator/GoalMeters</span></li>
      <li><span class="num">2</span><span>Custom key: @AutoLogOutput(key = "Odometry/Robot"). {name} in a key is replaced by a field of the same class</span></li>
      <li><span class="num">3</span><span>unit is metadata for number fields</span></li>
      <li><span class="num">4</span><span>A logged method must return a value, take no arguments, and only read</span></li>
    </ul></div>''',
        "speak": "The default key is the class name, a slash, and the name of the field or method with get removed and the first letter capitalized. So goal meters in elevator becomes elevator slash goal meters, and at goal becomes elevator slash at goal. You can give a custom key, and a key may contain a field name in braces so several instances log under different names. A logged method must return a value, take no arguments, and only read, because it runs every loop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where @AutoLogOutput Looks</h2><ul>
      <li><span class="num">1</span><span>At start-up, AdvantageKit walks the fields of your Robot object, then the fields of those objects, and registers every annotation</span></li>
      <li><span class="num">2</span><span>The class must be in Robot's package or a subpackage, unless you call AutoLogOutputManager.addPackage</span></li>
      <li><span class="num">3</span><span>The object must exist and be reachable from a Robot field by the first loop</span></li>
      <li><span class="num">4</span><span>Missed objects are skipped silently. Use Logger.recordOutput every loop, or AutoLogOutputManager.addObject during start-up</span></li>
    </ul></div>''',
        "speak": "At start-up, advantage kit walks the fields of your robot object, and the fields of those objects, and so on, registering every annotation it finds. The class must be in the same package as robot, or a subpackage, unless you add a package yourself. And the object must exist, and be reachable from a robot field, by the first loop. An object created later is skipped silently. For those, call record output every loop, or hand the object over during start-up.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Choose What to Log</h2><ul>
      <li><span class="num">1</span><span>Goals and setpoints: they explain what the robot was trying to do. GoalMeters</span></li>
      <li><span class="num">2</span><span>States: they explain which branch ran. State, AtGoal</span></li>
      <li><span class="num">3</span><span>The voltage you sent: compare with the applied voltage, an input. CommandedVolts</span></li>
      <li><span class="num">4</span><span>Intermediate calculations: FeedbackVolts, FeedforwardVolts</span></li>
      <li><span class="num">5</span><span>Anything that distinguishes two behaviors, such as a travel stop flag</span></li>
    </ul></div>''',
        "speak": "Both ways cost a little time and file space every loop, so log with a purpose. Log goals and setpoints, because they explain what the robot was trying to do. Log states, which explain which branch of the logic ran. Log the voltage you sent, to compare with the voltage the controller applied. Log intermediate calculations, the first thing you want in a controller bug. And log anything that distinguishes two behaviors.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Not to Log as an Output</h2><ul>
      <li><span class="num">1</span><span>Inputs: already in the log from processInputs. A second copy can disagree</span></li>
      <li><span class="num">2</span><span>Constants: they are in your code, and the code version is in the metadata (Lesson 47.4)</span></li>
      <li><span class="num">3</span><span>Giant arrays that change every loop: written 50 times a second</span></li>
      <li><span class="num">4</span><span>A missing output is cheap: add the line and replay. A missing input is gone</span></li>
    </ul></div>''',
        "speak": "What not to log as an output. Inputs: position meters is already in the log, and a second copy can disagree. Constants: they are in your code, and the code version is in the metadata. Giant arrays that change every loop, which are written fifty times a second. Remember that a missing output is cheap, because you can add the line later and replay the match. Missing inputs are the ones you cannot get back.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Telemetry Translated: Inputs</h2><ul>
      <li><span class="num">1</span><span>Elevator/connected, positionMeters, appliedVolts, currentAmps are inputs, logged automatically: Elevator/Connected, PositionMeters, AppliedVolts, CurrentAmps</span></li>
      <li><span class="num">2</span><span>velocityMetersPerSecond was never logged before. Now it is an input, logged automatically: the field Lesson 47.1 found missing</span></li>
    </ul></div>''',
        "speak": "Here is the telemetry list from lesson forty-four point four, translated. Connected, position meters, applied volts and current amps are inputs, logged automatically by process inputs. And velocity meters per second, which telemetry never logged, is now an input too, logged automatically. It is the field lesson forty-seven point one found missing.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Telemetry Translated: Outputs</h2><ul>
      <li><span class="num">1</span><span>goalMeters: @AutoLogOutput(unit = "meters") on the field</span></li>
      <li><span class="num">2</span><span>atGoal and state: @AutoLogOutput on atGoal() and getState()</span></li>
      <li><span class="num">3</span><span>commandedVolts: @AutoLogOutput(unit = "volts") on the field</span></li>
      <li><span class="num">4</span><span>Feedback and feedforward voltages, not logged before: Logger.recordOutput inside runControl()</span></li>
      <li><span class="num">5</span><span>Four of the eight Telemetry lines disappear. logTelemetry and its side job are deleted</span></li>
    </ul></div>''',
        "speak": "Goal meters gets the annotation with a unit of meters on the field. At goal and state get the annotation on the methods. Commanded volts gets it with a unit of volts. The feedback and feedforward voltages, which were not logged before, get record output calls inside run control. Four of the eight telemetry lines simply disappear, because the inputs object already covers them. The log telemetry method and its side job are deleted.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Finished Elevator: Part 1</div>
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
    private final ElevatorIOInputsAutoLogged inputs = new ElevatorIOInputsAutoLogged();   // changed type
    private final DoubleSupplier kP;
    private final DoubleSupplier kG;
    private final PIDController feedback = new PIDController(0.0, 0.0, 0.0);
    private final ElevatorFeedforward feedforward =
        new ElevatorFeedforward(0.0, 0.0, KV_VOLTS_PER_METER_PER_SECOND);

    private double appliedKp = Double.NaN;
    private double appliedKg = Double.NaN;
    private boolean hasGoal = false;
    @AutoLogOutput(unit = "meters")   // new
    private double goalMeters = 0.0;
    private boolean homing = false;
    @AutoLogOutput(unit = "volts")   // new
    private double commandedVolts = 0.0;

    public Elevator(ElevatorIO io, DoubleSupplier kP, DoubleSupplier kG)
    {
        this.io = io;
        this.kP = kP;
        this.kG = kG;

        // Changed: the refresh job also records the inputs; the telemetry job is gone
        Scheduler.getDefault().addPeriodic(() -&gt; {
            io.updateInputs(inputs);
            Logger.processInputs("Elevator", inputs);
        });
        setDefaultCommand(holdCommand());
    }

    public double getPositionMeters()
    {
        return inputs.positionMeters;
    }

    @AutoLogOutput   // new
    public boolean atGoal()
    {
        return hasGoal
            &amp;&amp; inputs.connected
            &amp;&amp; Math.abs(goalMeters - inputs.positionMeters) &lt;= TOLERANCE_METERS;
    }

    @AutoLogOutput   // new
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
    }</code></pre>''',
        "speak": "Here is lesson forty-four point five's pro subsystem with the changes from lessons forty-seven point two and three. The inputs field is now the generated class. Goal meters and commanded volts carry output annotations. The constructor's refresh job also records the inputs, and the telemetry job is gone. At goal and get state each get an annotation. Everything not mentioned in the comments is identical.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Finished Elevator: Part 2</div>
    <pre class="code"><code>    // One pass of the control loop (Lesson 44.1)
    private void runControl()
    {
        applyGains();
        double feedbackVolts = feedback.calculate(inputs.positionMeters, goalMeters);
        double feedforwardVolts = feedforward.calculate(0.0);
        Logger.recordOutput("Elevator/FeedbackVolts", feedbackVolts, Volts);   // new
        Logger.recordOutput("Elevator/FeedforwardVolts", feedforwardVolts, Volts);   // new
        send(feedbackVolts + feedforwardVolts, true);
    }

    // The one private door to the IO (Lesson 43.4)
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
        "speak": "In run control, two record output lines send the feedback and feedforward voltages to the log. Nothing in send, the control math, the state logic or the commands changed. Count the changes: the type of inputs, two lines in the refresh job, four annotations, two record output lines, and one deleted method.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Elevator Imports</div>
    <pre class="code"><code>import static org.wpilib.units.Units.Seconds;
import static org.wpilib.units.Units.Volts;

import java.util.function.DoubleSupplier;
import org.littletonrobotics.junction.AutoLogOutput;
import org.littletonrobotics.junction.Logger;
import org.wpilib.command3.Command;
import org.wpilib.command3.Mechanism;
import org.wpilib.command3.Scheduler;
import org.wpilib.math.controller.ElevatorFeedforward;
import org.wpilib.math.controller.PIDController;</code></pre>''',
        "speak": "The class needs two more imports than before, and no telemetry import: the auto log output annotation and the logger, plus the volts unit for the record output calls.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Does the Behavior Change?</h2><ul>
      <li><span class="num">1</span><span>The course's code checker ran this class on the real Commands v3 scheduler (alpha 8) with its fake clock</span></li>
      <li><span class="num">2</span><span>Same as Lesson 44.5: IDLE at 0.02 s, MOVING at 0.80 s with 0.475 m, HOLDING at 1.60 s with 0.585 m</span></li>
      <li><span class="num">3</span><span>HOMING at 3.20 s, 4.00 s and 5.60 s, back to HOLDING at 6.40 s with 0.000 m</span></li>
      <li><span class="num">4</span><span>Logging changed nothing about what the elevator does</span></li>
    </ul></div>''',
        "speak": "To check the claim that behavior is unchanged, the code checker ran this class on the real commands version three scheduler, with its fake clock and small stand-ins for the logger. The elevator moves exactly as in lesson forty-four point five: idle at the start, moving at point eight seconds, holding by one point six seconds, homing from three point two, and holding at zero by six point four. Logging changed nothing about what the elevator does.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Log at 1.6 Seconds: Inputs</h2><ul>
      <li><span class="num">1</span><span>Elevator/Connected: true</span></li>
      <li><span class="num">2</span><span>Elevator/PositionMeters: 0.585</span></li>
      <li><span class="num">3</span><span>Elevator/VelocityMetersPerSecond: 0.042</span></li>
      <li><span class="num">4</span><span>Elevator/AppliedVolts: 0.890</span></li>
      <li><span class="num">5</span><span>Elevator/CurrentAmps: 1.171</span></li>
    </ul></div>''',
        "speak": "At one point six seconds, the stand-in's table held these entries. The five inputs sit under elevator: connected is true, position is point five eight five meters, velocity is point zero four two meters per second, applied volts is point eight nine, and current is one point one seven one amps.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Log at 1.6 Seconds: Outputs</h2><ul>
      <li><span class="num">1</span><span>RealOutputs/Elevator/GoalMeters: 0.600</span></li>
      <li><span class="num">2</span><span>RealOutputs/Elevator/AtGoal: true</span></li>
      <li><span class="num">3</span><span>RealOutputs/Elevator/State: HOLDING</span></li>
      <li><span class="num">4</span><span>RealOutputs/Elevator/CommandedVolts: 0.870</span></li>
      <li><span class="num">5</span><span>RealOutputs/Elevator/FeedbackVolts: 0.370, FeedforwardVolts: 0.500, from Logger.recordOutput</span></li>
    </ul></div>''',
        "speak": "The six outputs sit under real outputs, elevator. Goal meters is point six, at goal is true, state is holding, and commanded volts is point eight seven. Feedback volts is point three seven and feedforward volts is point five, from record output calls. The commanded and applied voltages differ slightly. On a real robot, when they differ a lot, a limit or a fault is the first thing to look for.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Mechanisms</h2><ul>
      <li><span class="num">1</span><span>WPILib's Mechanism2d cannot be recorded by AdvantageKit</span></li>
      <li><span class="num">2</span><span>Use LoggedMechanism2d, LoggedMechanismRoot2d and LoggedMechanismLigament2d in org.littletonrobotics.junction.mechanism</span></li>
      <li><span class="num">3</span><span>Log them with @AutoLogOutput or Logger.recordOutput</span></li>
      <li><span class="num">4</span><span>generate3dMechanism() produces 3D poses AdvantageScope can draw</span></li>
    </ul></div>''',
        "speak": "W P I lib's mechanism two D, which lesson forty-four point four logged through telemetry, cannot be recorded by advantage kit. Its own equivalent classes, logged mechanism two D and its root and ligament classes, work the same way, and can be logged with the annotation or record output. Their generate three D mechanism method also produces three D poses that advantage scope can use to draw a moving part.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Logging an input as an output</span></li>
      <li><span class="num">2</span><span>A logged method with side effects</span></li>
      <li><span class="num">3</span><span>An annotated class outside Robot's package: silently ignored</span></li>
      <li><span class="num">4</span><span>An object created after the first loop</span></li>
      <li><span class="num">5</span><span>Recording from your own thread</span></li>
      <li><span class="num">6</span><span>Calling recordOutput before Logger.start()</span></li>
      <li><span class="num">7</span><span>Two values under one key: the last call wins</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Logging an input as an output. A logged method with side effects, which would change the robot. An annotated class outside robot's package, which is silently ignored. An object created after the first loop, which the start-up scan misses. Recording from your own thread. Calling record output before logger start. And two values under one key, where the last call in the loop wins.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Pitfalls</h2><ul>
      <li><span class="num">1</span><span>First-time logging of a record or protobuf value during a match: can take over 100 ms. Log it first while disabled</span></li>
      <li><span class="num">2</span><span>Logging more than you can read. Log goals, states and decisions, with clear names</span></li>
    </ul></div>''',
        "speak": "Two more. The first use of each record or protobuf type can take over a hundred milliseconds, so log it for the first time while the robot is disabled. And logging more than you can read: a log with hundreds of unlabeled values is hard to use. Log goals, states and decisions, and give them clear names.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Logger.recordOutput(key, value) is stored under RealOutputs and persists until you record a new value</span></li>
      <li><span class="num">2</span><span>@AutoLogOutput on a field or method records it every loop, after your code. Use key and unit to adjust</span></li>
      <li><span class="num">3</span><span>It only finds objects in Robot's package, reachable from a Robot field, created by the first loop</span></li>
      <li><span class="num">4</span><span>Log goals, states, voltages and intermediate calculations. Not inputs again, not constants</span></li>
      <li><span class="num">5</span><span>Telemetry is replaced by four annotations and two recordOutput lines. Behavior does not change</span></li>
      <li><span class="num">6</span><span>Use LoggedMechanism2d, not Mechanism2d</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Record output stores a value under real outputs, and it persists until you record a new one. The auto log output annotation records a field or method every loop, after your code. It only finds objects in robot's package, reachable from a robot field, created by the first loop. Log goals, states, voltages and intermediate calculations, not inputs again or constants. The telemetry job becomes four annotations and two record output lines, and behavior does not change.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>A prediction exercise: check your answers in Lesson 47.4</span></li>
      <li><span class="num">2</span><span>Write the eleven keys you expect: five under Elevator/, six under RealOutputs/Elevator/</span></li>
      <li><span class="num">3</span><span>Predict the default keys for a Climber: Climber/GoalMeters, Climber/HeightMeters, Climber/IsReady</span></li>
      <li><span class="num">4</span><span>Which old Telemetry value has no line in the finished class? velocityMetersPerSecond</span></li>
      <li><span class="num">5</span><span>Where would you record the voltage before the limits in send?</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a prediction exercise, and you check your answers in lesson forty-seven point four. Write the eleven keys you expect, five under elevator and six under real outputs. Predict the default key of three annotated members of a climber class. And name the one old telemetry value that has no line in the finished class at all.",
    },
]
