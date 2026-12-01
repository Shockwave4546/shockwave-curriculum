BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 47 &middot; AdvantageKit: AutoLogging</div>
      <h1>The IO Boundary and @AutoLog</h1>
      <p class="scr-sub">Turning the inputs class into an AdvantageKit one, and recording it every loop.</p>
    </div>''',
        "speak": "Lesson forty-three point four's first golden rule said that everything from hardware goes through the inputs class. With advantage kit, that becomes the whole mechanism: the inputs object is the one place outside data is recorded. This lesson turns the elevator's inputs class into an advantage kit one, shows what the generated code does, and adds the one call that records the inputs every loop. This code is text only; the exercise rebuilds the idea in plain Java.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Step 1: the inputs class and @AutoLog</span></li>
      <li><span class="num">2</span><span>What the generated class does</span></li>
      <li><span class="num">3</span><span>Step 2: Logger.processInputs</span></li>
      <li><span class="num">4</span><span>Dashboard inputs are inputs too</span></li>
      <li><span class="num">5</span><span>What changes and what stays</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Step one, the inputs class and the auto log annotation. What the generated class does. Step two, the process inputs call. Dashboard values, which are inputs too. And what changes and what stays.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Step 1: ElevatorIO with @AutoLog</div>
    <pre class="code"><code>import org.littletonrobotics.junction.AutoLog;

public interface ElevatorIO
{
    @AutoLog
    public static class ElevatorIOInputs
    {
        public boolean connected = false;
        public double positionMeters = 0.0;
        public double velocityMetersPerSecond = 0.0;
        public double appliedVolts = 0.0;
        public double currentAmps = 0.0;
    }

    void updateInputs(ElevatorIOInputs inputs);

    void setVoltage(double volts);

    void zeroPosition();
}</code></pre>''',
        "speak": "In lesson forty-three point two the inputs were a separate class. Advantage kit's templates declare the inputs class inside the I O interface, name it elevator I O inputs, and add the auto log annotation. The five fields, their units and their defaults are the same. The interface's three methods are untouched, apart from the type name in update inputs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Can Go in an @AutoLog Class</h2><ul>
      <li><span class="num">1</span><span>boolean, int, long, float, double and String, and arrays of those</span></li>
      <li><span class="num">2</span><span>Enums, stored as their names</span></li>
      <li><span class="num">3</span><span>WPILib geometry classes such as Pose2d, and Measure types, always in their base unit</span></li>
      <li><span class="num">4</span><span>Java records of those, and other @AutoLog inputs nested inside</span></li>
      <li><span class="num">5</span><span>Not accepted: boxed types like Double or Integer, and List. The build stops and names the field</span></li>
    </ul></div>''',
        "speak": "What can go in an auto log class? Everything advantage kit can log: booleans, integers, longs, floats, doubles and strings, and arrays of those. Enums, stored as their names. W P I lib geometry classes like pose two D, and unit measure types, always stored in their base unit. Records, and other auto log inputs nested inside. It does not accept the boxed types: a field declared capital Double or capital Integer stops the build. A list is refused too.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Generated Class</div>
    <pre class="code"><code>public class ElevatorIOInputsAutoLogged extends ElevatorIO.ElevatorIOInputs
    implements LoggableInputs, Cloneable
{
    @Override
    public void toLog(LogTable table)
    {
        table.put("Connected", connected);
        table.put("PositionMeters", positionMeters);
        table.put("VelocityMetersPerSecond", velocityMetersPerSecond);
        table.put("AppliedVolts", appliedVolts);
        table.put("CurrentAmps", currentAmps);
    }

    @Override
    public void fromLog(LogTable table)
    {
        connected = table.get("Connected", connected);
        positionMeters = table.get("PositionMeters", positionMeters);
        velocityMetersPerSecond = table.get("VelocityMetersPerSecond", velocityMetersPerSecond);
        appliedVolts = table.get("AppliedVolts", appliedVolts);
        currentAmps = table.get("CurrentAmps", currentAmps);
    }

    public ElevatorIOInputsAutoLogged clone()
    {
        ElevatorIOInputsAutoLogged copy = new ElevatorIOInputsAutoLogged();
        copy.connected = this.connected;
        copy.positionMeters = this.positionMeters;
        copy.velocityMetersPerSecond = this.velocityMetersPerSecond;
        copy.appliedVolts = this.appliedVolts;
        copy.currentAmps = this.currentAmps;
        return copy;
    }
}</code></pre>''',
        "speak": "When Gradle compiles the project, the annotation processor writes a subclass next to your inputs class, with auto logged added to the name. You never edit it. The to log method writes every field into a log table, the framework's name for one loop's table of values, keyed by the field name with its first letter capitalized. The from log method reads every field back out, using the field's own value as the default. Clone makes a copy for snapshots.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why the Subclass Matters</h2><ul>
      <li><span class="num">1</span><span>The generated class is a subclass of ElevatorIOInputs</span></li>
      <li><span class="num">2</span><span>So the IO implementations keep working unchanged</span></li>
      <li><span class="num">3</span><span>ElevatorIOSim receives an ElevatorIOInputsAutoLogged and fills in its inherited fields</span></li>
      <li><span class="num">4</span><span>Only the code that creates the object, the subsystem, uses the generated name</span></li>
    </ul></div>''',
        "speak": "Because the generated class is a subclass, the I O implementations keep working unchanged. The simulation I O receives an elevator I O inputs auto logged and fills in its inherited fields, and never needs to know the subclass exists. Only the code that creates the object, the subsystem, uses the generated name.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Step 2: Logger.processInputs</div>
    <pre class="code"><code>private final ElevatorIOInputsAutoLogged inputs = new ElevatorIOInputsAutoLogged();

// In the constructor, replacing the one-line side job from Lesson 43.1:
Scheduler.getDefault().addPeriodic(() -&gt; {
    io.updateInputs(inputs);
    Logger.processInputs("Elevator", inputs);
});</code></pre>''',
        "speak": "The subsystem needs two edits. Its field becomes the generated class, and the side job that refreshes the inputs gets a second line. Process inputs is the call that does the recording. The order matters: first the I O fills in the inputs, then process inputs takes them. It calls to log, which copies the numbers into the current entry under the name elevator.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What processInputs Does</h2><ul>
      <li><span class="num">1</span><span>On the robot and in simulation it calls toLog, so the log has Elevator/PositionMeters and so on</span></li>
      <li><span class="num">2</span><span>In replay (Chapter 48) it calls fromLog instead, so recorded values overwrite what the IO produced</span></li>
      <li><span class="num">3</span><span>It does nothing until Logger.start() has run (Lesson 47.4)</span></li>
      <li><span class="num">4</span><span>Main thread only</span></li>
      <li><span class="num">5</span><span>Inputs live at the top of the log. Outputs live under RealOutputs (Lesson 47.3)</span></li>
    </ul></div>''',
        "speak": "On the robot and in simulation, process inputs calls to log, so the log has elevator slash position meters, and so on. In replay it calls from log instead, so the recorded values overwrite whatever the I O produced. The rest of the subsystem is the same code in both cases, which is the whole idea. It does nothing until logger start has run, and it must be called from the main thread only. Inputs are logged under their own key, not under real outputs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Subsystem Stays the Same</h2><ul>
      <li><span class="num">1</span><span>getPositionMeters() and every command still read inputs, the snapshot from the start of the loop</span></li>
      <li><span class="num">2</span><span>The side job still runs before any command</span></li>
      <li><span class="num">3</span><span>So every command in a loop sees the numbers that were logged</span></li>
    </ul></div>''',
        "speak": "Everything else stays. Get position meters and every command still read the inputs, the cached snapshot from the start of the loop. The side job still runs before any command, so every command in a loop sees the numbers that were logged.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Dashboard Inputs Are Inputs Too</h2><ul>
      <li><span class="num">1</span><span>A value typed on a dashboard is data flowing into the robot code</span></li>
      <li><span class="num">2</span><span>WPILib Tunables read straight from NetworkTables. AdvantageKit does not log or replay them</span></li>
      <li><span class="num">3</span><span>Only values read through LoggedNetworkNumber, LoggedNetworkBoolean, LoggedNetworkString and LoggedNetworkChooser are recorded</span></li>
      <li><span class="num">4</span><span>Otherwise a replayed match would run on the wrong gain</span></li>
    </ul></div>''',
        "speak": "A value you type on a dashboard is data flowing into the robot code, so it counts as an input. W P I lib's tunables read straight from network tables, and advantage kit does not log or replay them. The only dashboard values it records are the ones read through its own classes: logged network number, boolean, string and chooser. Otherwise a replayed match that used a dashboard gain would run on the wrong gain.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">TunableNumber with AdvantageKit: Part 1</div>
    <pre class="code"><code>import java.util.IdentityHashMap;
import java.util.Map;
import java.util.function.DoubleSupplier;
import org.littletonrobotics.junction.networktables.LoggedNetworkNumber;   // changed

public class TunableNumber implements DoubleSupplier
{
    private static boolean tuningMode = false;

    private final double defaultValue;
    private final LoggedNetworkNumber input;   // changed: null when tuning mode is off
    private final Map&lt;Object, Double&gt; lastSeen = new IdentityHashMap&lt;&gt;();

    // Call once, first thing in Robot's constructor, before any TunableNumber exists
    public static void setTuningMode(boolean enabled)
    {
        tuningMode = enabled;
    }

    public TunableNumber(String name, double defaultValue)
    {
        this.defaultValue = defaultValue;
        this.input = tuningMode ? new LoggedNetworkNumber("/Tuning/" + name, defaultValue) : null;   // changed
    }</code></pre>''',
        "speak": "Lesson forty-five point two's tunable number was written so that the subsystem only sees a double supplier, and that pays off now. Only the inside of the class changes. Four lines change: an import, the field's type, the constructor, and get. Here is the first half. The import is now logged network number, the field is a logged network number, and the constructor makes one, with the path slash tuning slash the name.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">TunableNumber with AdvantageKit: Part 2</div>
    <pre class="code"><code>    public double get()
    {
        return input == null ? defaultValue : input.get();   // changed
    }

    @Override
    public double getAsDouble()
    {
        return get();
    }

    // True the first time each owner asks, and again whenever the value differs
    // from what that owner saw last time
    public boolean hasChanged(Object owner)
    {
        double current = get();
        Double previous = lastSeen.get(owner);

        if (previous == null || Double.compare(previous, current) != 0)
        {
            lastSeen.put(owner, current);
            return true;
        }
        return false;
    }
}</code></pre>''',
        "speak": "In the second half, get returns the logged network number's value when tuning is on. The has changed logic, the tuning mode switch and every call site stay the same.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What the Swap Changes</h2><ul>
      <li><span class="num">1</span><span>Where it appears: Elevator/kP becomes /Tuning/Elevator/kP, not /Tunables/Tuning/Elevator/kP</span></li>
      <li><span class="num">2</span><span>Read once per loop: copied from NetworkTables before your code runs, saved under NetworkInputs. A raw Tunables value can change mid-loop</span></li>
      <li><span class="num">3</span><span>With tuning off, nothing is created: a constant needs no recording</span></li>
      <li><span class="num">4</span><span>LoggedNetworkChooser plays the part of Selectable. Autonomous is chosen as an opmode on the Driver Station (Lesson 31.4)</span></li>
    </ul></div>''',
        "speak": "What the swap changes in behavior. First, where it appears: the name elevator slash k P becomes slash tuning slash elevator slash k P, and advantage scope's tuning mode looks in the tuning table. Second, it is read once per loop: advantage kit copies it from network tables before your code runs and saves it under network inputs, so every reader sees the same number. With tuning off, nothing is created at all.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Changes and What Stays</h2><ul>
      <li><span class="num">1</span><span>ElevatorIO.java: inputs class moves inside, renamed, gets @AutoLog. The three methods stay</span></li>
      <li><span class="num">2</span><span>ElevatorIOSim and ElevatorIOSparkMax: only the parameter type changes</span></li>
      <li><span class="num">3</span><span>FakeElevatorIO: the type of its scripted field. Tests still work, since processInputs does nothing without Logger.start()</span></li>
      <li><span class="num">4</span><span>Elevator.java: the inputs field type and one line in the refresh job</span></li>
      <li><span class="num">5</span><span>TunableNumber.java: four lines</span></li>
    </ul></div>''',
        "speak": "Here is the change list. The I O interface: the inputs class moves inside, is renamed, and gets the annotation. The simulation and SPARK MAX I O classes: only the parameter type changes. The fake I O: the type of its scripted field. A test still works, because process inputs does nothing when no one called logger start. The elevator: the field type, and one line in the refresh job. And tunable number: four lines.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Reading hardware outside the IO: not in the inputs, so not recorded</span></li>
      <li><span class="num">2</span><span>Calling processInputs before updateInputs: the log holds last loop's numbers</span></li>
      <li><span class="num">3</span><span>Declaring a field Double, Integer or List</span></li>
      <li><span class="num">4</span><span>Using the plain ElevatorIOInputs where the generated class belongs</span></li>
      <li><span class="num">5</span><span>Two subsystems logging under the same key</span></li>
      <li><span class="num">6</span><span>Reading Tunables or raw NetworkTables values in robot code</span></li>
      <li><span class="num">7</span><span>Expecting new input data in the constructor</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Reading hardware outside the I O: it is not recorded. Calling process inputs before update inputs, so the log holds last loop's numbers. Declaring a field as capital Double, capital Integer or a list. Creating the plain inputs class where the generated one belongs, which has nothing to log. Two subsystems logging under the same key overwrite each other. Reading tunables or raw network tables values, which are not recorded. And expecting new data in the constructor, before the first loop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>The inputs object is the one place outside data is recorded</span></li>
      <li><span class="num">2</span><span>@AutoLog generates ElevatorIOInputsAutoLogged, a subclass with toLog, fromLog and clone</span></li>
      <li><span class="num">3</span><span>The subsystem creates the generated class. The IO implementations still take ElevatorIOInputs</span></li>
      <li><span class="num">4</span><span>Call Logger.processInputs("Elevator", inputs) after io.updateInputs(inputs)</span></li>
      <li><span class="num">5</span><span>Dashboard values are inputs too: use LoggedNetworkNumber and its relatives</span></li>
    </ul></div>''',
        "speak": "Key takeaways. The inputs object is the one place outside data is recorded. The auto log annotation generates a subclass with to log, from log and clone. The subsystem creates the generated class, while the I O implementations still take the plain one. Call process inputs once per loop, after update inputs. And dashboard values are inputs too: read them through logged network number and its relatives.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Move the fields into a nested ElevatorIOInputs, without @AutoLog yet</span></li>
      <li><span class="num">2</span><span>Let the compiler guide you through the rename</span></li>
      <li><span class="num">3</span><span>Find the four marked lines in TunableNumber. Do not change them yet</span></li>
      <li><span class="num">4</span><span>Compare your Elevator.java with the refresh job in this lesson</span></li>
      <li><span class="num">5</span><span>Keep your changes for Lesson 47.4, or undo with git restore</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist to try on your own laptop. You rename the inputs class and let the compiler guide you, without adding the annotation yet. You find the four marked lines in tunable number, and compare your refresh job with the one in this lesson. Keep your changes for lesson forty-seven point four, where advantage kit is installed.",
    },
]
