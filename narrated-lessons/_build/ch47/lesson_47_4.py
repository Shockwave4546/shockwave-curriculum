BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 47 &middot; AdvantageKit: AutoLogging</div>
      <h1>Robot Setup</h1>
      <p class="scr-sub">Installing AdvantageKit, setting up the logger, and the data you get for free.</p>
    </div>''',
        "speak": "Lessons forty-seven point two and three changed the elevator. This lesson does everything else needed to make advantage kit run: install the library, switch the robot to advantage kit's base class, tell the logger where to send the data, and start it in the right order. It ends with the data advantage kit records without any code from you, and with the version differences. Everything here is text only. The try it yourself section is where it runs, in simulation.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Install the vendordep and the annotation processor</span></li>
      <li><span class="num">2</span><span>The robot base class</span></li>
      <li><span class="num">3</span><span>Metadata, receivers and Logger.start()</span></li>
      <li><span class="num">4</span><span>Recording the code version</span></li>
      <li><span class="num">5</span><span>The finished Robot class</span></li>
      <li><span class="num">6</span><span>The data you get for free, and version notes</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Install the vendordep and the annotation processor. The robot base class. Metadata, receivers and logger start. Recording the code version. The finished robot class. And the data you get for free, with the version notes.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Install the Vendordep</h2><ul>
      <li><span class="num">1</span><span>AdvantageKit is a vendor library, installed as in Lesson 42.1</span></li>
      <li><span class="num">2</span><span>Use the Dependency Manager, the WPILib logo in VS Code, and click Install. It lists only libraries built for your WPILib version</span></li>
      <li><span class="num">3</span><span>27.0.0-alpha-7 was built for WPILib 2027 alpha 7, wpilibYear 2027_alpha7. The course uses alpha 8, so it may be missing from the list</span></li>
      <li><span class="num">4</span><span>If it is, ask a mentor before installing from a web address. The "latest" link is not necessarily the version this course teaches</span></li>
    </ul></div>''',
        "speak": "Advantage kit is a vendor library, installed the way lesson forty-two point one describes. Use the dependency manager, the W P I lib logo in V S Code's activity bar, and click install. Version twenty-seven point zero point zero, alpha seven, was built for W P I lib twenty twenty-seven alpha seven. The course uses alpha eight, so it may be missing from the list. If it is, ask a mentor before installing it from a web address.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Vendordep Fields</h2><ul>
      <li><span class="num">1</span><span>name: AdvantageKit. version: 27.0.0-alpha-7. Check this field when something breaks</span></li>
      <li><span class="num">2</span><span>uuid: d820cc26-74e3-11ec-90d6-0242ac120003, AdvantageKit's fixed ID</span></li>
      <li><span class="num">3</span><span>wpilibYear: 2027_alpha7, the WPILib release it was built for</span></li>
      <li><span class="num">4</span><span>mavenUrls: https://frcmaven.wpi.edu/artifactory/littletonrobotics-mvn-release/</span></li>
      <li><span class="num">5</span><span>javaDependencies: akit-java (group org.littletonrobotics.akit)</span></li>
      <li><span class="num">6</span><span>jniDependencies: akit-wpilibio, native libraries for the Systemcore and desktop simulation</span></li>
    </ul></div>''',
        "speak": "The vendordep is a file in the vendordeps folder. Its name is advantage kit, and its version is the release, so check that field when something breaks. The U U I D is advantage kit's fixed I D. The W P I lib year field names the release it was built for. The maven address is where Gradle downloads it. The Java dependency is the Java code, and the J N I dependency holds native libraries for the Systemcore and for desktop simulation.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Offline Zip and the 30-Day Rule</h2><ul>
      <li><span class="num">1</span><span>AdvantageKit publishes an offline zip with its release, for schools that block the download site</span></li>
      <li><span class="num">2</span><span>Lesson 42.1's rule still holds: an online install needs a reconnect and rebuild about every 30 days</span></li>
    </ul></div>''',
        "speak": "Advantage kit also publishes an offline zip with its release, for schools that block the download site. The rule from lesson forty-two point one still holds: an online install needs a reconnect and rebuild about every thirty days.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Annotation Processor in build.gradle</div>
    <pre class="code"><code>dependencies {
    // ... the lines that are already there ...
    def akitJson = new groovy.json.JsonSlurper().parseText(new File(projectDir.getAbsolutePath() + "/vendordeps/AdvantageKit.json").text)
    annotationProcessor "org.littletonrobotics.akit:akit-autolog:$akitJson.version"
}</code></pre>''',
        "speak": "The vendordep alone does not turn on the auto log annotation. The annotation processor from lesson forty-seven point two is a separate dependency, and you add it to build dot Gradle yourself, inside the existing dependencies block. The first line reads the version out of the vendordep, so the annotation processor always matches the library. If the generated class is reported as cannot find symbol, this line is the first place to look.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Robot Base Class</h2><ul>
      <li><span class="num">1</span><span>WPILib OpModeRobot is replaced by LoggedOpModeRobot: this course, Commands v3 and opmodes</span></li>
      <li><span class="num">2</span><span>WPILib TimedRobot is replaced by LoggedRobot: AdvantageKit's own templates, which use Commands v2</span></li>
      <li><span class="num">3</span><span>LoggedOpModeRobot keeps the same lifecycle: it finds @Teleop, @Autonomous and @Utility classes, and still calls robotPeriodic()</span></li>
    </ul></div>''',
        "speak": "With advantage kit, robot extends one of advantage kit's own base classes, which replace W P I lib's. Op mode robot is replaced by logged op mode robot, which this course uses with commands version three and opmodes. Timed robot is replaced by logged robot, used by advantage kit's own templates, which use commands version two. Logged op mode robot keeps the same lifecycle, and adds the logging around it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Loop, Step by Step</h2><ul>
      <li><span class="num">1</span><span>Before your code: a new entry with one timestamp for the whole loop. Dashboard inputs are read from the LoggedNetwork classes. In replay, the recorded data loads here</span></li>
      <li><span class="num">2</span><span>Your code: robotPeriodic(), where Scheduler.getDefault().run() runs the side jobs, then the commands</span></li>
      <li><span class="num">3</span><span>After your code: save Driver Station and system data, record @AutoLogOutput values, alerts, console and timing, then hand the entry to every receiver</span></li>
    </ul></div>''',
        "speak": "Every twenty millisecond loop now goes like this. Before your code, advantage kit starts a new entry with one timestamp for the whole loop, and reads the dashboard inputs. Then your code runs: robot periodic, where the scheduler runs the side jobs and then the commands. After your code, advantage kit saves the Driver Station and system data, records the annotated outputs, alerts, console output and its own timing, and hands the entry to every receiver.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">No Custom Periodic Callbacks</h2><ul>
      <li><span class="num">1</span><span>AdvantageKit's base classes do not support custom periodic callbacks</span></li>
      <li><span class="num">2</span><span>The robot class's own addPeriodic from Lesson 35.4 is not available. An opmode that asks gets a warning and the callbacks are ignored</span></li>
      <li><span class="num">3</span><span>The scheduler's addPeriodic side jobs (Lesson 25.3) are not affected: they run inside Scheduler.run()</span></li>
    </ul></div>''',
        "speak": "One thing from the twenty twenty-six setup does not carry over. Advantage kit's base classes do not support custom periodic callbacks. The robot class's own add periodic from lesson thirty-five point four is not available, and an opmode that asks for callbacks gets a warning and the callbacks are ignored. The scheduler's add periodic side jobs are not affected, because they run inside the scheduler's run.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Logger Setup</div>
    <pre class="code"><code>public Robot()
{
    // 1. Tell the logger what to record and where to send it
    Logger.recordMetadata("ProjectName", "ElevatorPractice");

    if (RobotBase.isReal())
    {
        Logger.addDataReceiver(new WPILOGWriter());   // a log file on the USB drive
        Logger.addDataReceiver(new NT4Publisher());   // live data for AdvantageScope
    }
    else
    {
        Logger.addDataReceiver(new NT4Publisher());   // simulation: live data only
    }

    // 2. Start logging. After this line no metadata or receiver can be added
    Logger.start();

    // 3. Only now create the subsystems and the rest of the robot
    // ...
}</code></pre>''',
        "speak": "All the logger setup goes at the top of the robot constructor, before anything else. It has three parts, and their order is the rule. One: tell the logger what to record and where to send it. The metadata, then receivers: on the real robot, a W P I log writer and a network tables publisher, and in simulation, live data only. Two: logger start, after which no metadata or receiver can be added. Three: only now create the subsystems.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Metadata and Receivers</h2><ul>
      <li><span class="num">1</span><span>Metadata: text values saved at the top of the log. Logger.recordMetadata(key, value). Appears under RealMetadata. Say what code produced the log</span></li>
      <li><span class="num">2</span><span>WPILOGWriter writes a .wpilog file: /U/logs on a USB drive on the robot, a logs folder in the project in simulation. Named akit_ plus a random number, then renamed to the date and time, and on a field the event and match, such as q12</span></li>
      <li><span class="num">3</span><span>NT4Publisher publishes every value on NetworkTables under /AdvantageKit for live viewing</span></li>
      <li><span class="num">4</span><span>Receivers are independent: use both, or one</span></li>
    </ul></div>''',
        "speak": "Metadata is a set of text values saved at the top of the log, under real metadata. Receivers decide where each loop's entry goes. The W P I log writer writes a W P I log file: on the robot to slash U slash logs on a U S B drive, and in simulation to a logs folder in the project, renamed to the date and time. The N T four publisher publishes every value on network tables under slash advantage kit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Logger.start() Closes the Setup</h2><ul>
      <li><span class="num">1</span><span>The source ignores recordMetadata and addDataReceiver after it</span></li>
      <li><span class="num">2</span><span>From this call on, RobotController.getTime() and Timer.getTimestamp() return AdvantageKit's timestamp</span></li>
      <li><span class="num">3</span><span>Create subsystems after Logger.start(): before it, the timestamp and Driver Station data are not recorded</span></li>
      <li><span class="num">4</span><span>Assign Robot's fields in the constructor. final Elevator elevator = new Elevator(...) at the declaration runs too early</span></li>
    </ul></div>''',
        "speak": "Logger start closes the setup. The source ignores record metadata and add data receiver after it. It also hands the clock over: from this call on, the time functions return advantage kit's timestamp. Create subsystems after logger start. Until then, the timestamp and the Driver Station data are not recorded, so a constructor that reads them uses values nobody saved. A field written with new at its declaration would run before the constructor body, so assign robot's fields inside the constructor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The USB Drive on the Robot</h2><ul>
      <li><span class="num">1</span><span>WPILOGWriter waits up to 15 seconds for the drive to mount</span></li>
      <li><span class="num">2</span><span>If it does not, it prints a warning, raises an alert, and writes no log at all</span></li>
      <li><span class="num">3</span><span>The docs say FAT32, written for the roboRIO's USB ports. What the Systemcore's USB drives need: ask a mentor before you trust a match to it</span></li>
    </ul></div>''',
        "speak": "The W P I log writer waits up to fifteen seconds for the U S B drive to mount. If it does not, the program prints a warning, raises an alert, and writes no log at all. Advantage kit's page says the drive must be fat thirty-two and was written for the roboRIO's U S B ports. What the Systemcore's U S B drives need is a question for a mentor before you trust a match to it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Recording the Code Version</h2><ul>
      <li><span class="num">1</span><span>To replay a match you need the exact code that ran in it</span></li>
      <li><span class="num">2</span><span>Record the Git commit as metadata</span></li>
      <li><span class="num">3</span><span>AdvantageKit does it with a Gradle plugin called gversion, which writes a BuildConstants class on every build</span></li>
      <li><span class="num">4</span><span>Shockwave's mentors approved gversion (12-01-2026). A mentor adds it to the team project: do not add plugins on your own</span></li>
    </ul></div>''',
        "speak": "To replay a match you need the exact code that ran in it, and a log can tell you which, if you record the Git commit as metadata. Advantage kit's templates do it with a Gradle plugin called G version, which writes a small class named build constants every time it builds. Shockwave's mentors approved G version on twelve, one, twenty twenty-six. It is a third-party Gradle plugin, so a mentor adds it to the team project. Do not add plugins on your own.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Git Metadata Lines</div>
    <pre class="code"><code>Logger.recordMetadata("GitSHA", BuildConstants.GIT_SHA);
Logger.recordMetadata(
    "GitDirty",
    switch (BuildConstants.DIRTY) {
        case 0 -&gt; "All changes committed";
        case 1 -&gt; "Uncommitted changes";
        default -&gt; "Unknown";
    });</code></pre>''',
        "speak": "These lines go in the constructor next to the other metadata. Git shah is the commit's I D, so git checkout with it returns to the same code. Git dirty says whether the robot was running changes that were never committed, which means the commit alone would not be enough to reproduce the match.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">gversion: The Plugin</div>
    <pre class="code"><code>plugins {
    // ...
    id "com.peterabeles.gversion" version "1.10"
}</code></pre>''',
        "speak": "Advantage kit's version control page sets G version up in build dot Gradle in two parts. First, the plugin at the top, in the plugins block.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">gversion: The Task</div>
    <pre class="code"><code>project.compileJava.dependsOn(createVersionFile)
gversion {
  srcDir       = "src/main/java/"
  classPackage = "frc.robot"
  className    = "BuildConstants"
  dateFormat   = "yyyy-MM-dd HH:mm:ss z"
  timeZone     = "America/New_York"
  indent       = "  "
}</code></pre>''',
        "speak": "Then the task that writes build constants before every compile. Set class package to the package on the first line of your robot dot java. The documentation uses frc dot robot.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">gversion: .gitignore</div>
    <pre class="code"><code>src/main/java/frc/robot/BuildConstants.java</code></pre>''',
        "speak": "Build constants dot java is rebuilt on every build, so it goes in the project's dot gitignore file, with the path matching your package. Git has to be installed for the plugin to work. The robot class below leaves the two metadata lines out, so it also builds in a project without the plugin.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Robot Class, Finished</div>
    <pre class="code"><code>public class Robot extends LoggedOpModeRobot
{
    // Set to true on the bench, never for a match (Lesson 44.3)
    private static final boolean TUNING_MODE = false;

    private static final double ELEVATOR_KP = 24.0;
    private static final double ELEVATOR_KG = 0.5;

    final Elevator elevator;

    public Robot()
    {
        Logger.recordMetadata("ProjectName", "ElevatorPractice");

        if (RobotBase.isReal())
        {
            Logger.addDataReceiver(new WPILOGWriter());
            Logger.addDataReceiver(new NT4Publisher());
        }
        else
        {
            Logger.addDataReceiver(new NT4Publisher());
        }

        Logger.start();

        TunableNumber.setTuningMode(TUNING_MODE);
        TunableNumber kP = new TunableNumber("Elevator/kP", ELEVATOR_KP);
        TunableNumber kG = new TunableNumber("Elevator/kG", ELEVATOR_KG);

        ElevatorIO io = RobotBase.isReal() ? new ElevatorIOSparkMax() : new ElevatorIOSim();
        elevator = new Elevator(io, kP, kG);

        RobotModeTriggers.teleop().onTrue(elevator.moveToCommand(0.5));
    }

    @Override
    public void robotPeriodic()
    {
        Scheduler.getDefault().run();
    }
}</code></pre>''',
        "speak": "Here is robot with everything from this chapter: the base class, the logger setup, the tunable numbers from lesson forty-seven point two, and the elevator. Compared with lesson forty-three point four, the base class, the logger setup block and the tunable number lines are new. Choosing the I O with is real, the elevator, the binding and robot periodic are the same. The simulation branch logs to network tables only.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Robot Imports</div>
    <pre class="code"><code>import org.littletonrobotics.junction.LoggedOpModeRobot;
import org.littletonrobotics.junction.Logger;
import org.littletonrobotics.junction.networktables.NT4Publisher;
import org.littletonrobotics.junction.wpilog.WPILOGWriter;
import org.wpilib.command3.Scheduler;
import org.wpilib.command3.button.RobotModeTriggers;
import org.wpilib.framework.RobotBase;</code></pre>''',
        "speak": "And its imports. Chapter forty-eight adds a third mode for replay, with its own receivers.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Data You Get for Free: Part 1</h2><ul>
      <li><span class="num">1</span><span>DriverStation/...: enabled state, mode, e-stop, FMS, match and event data, every controller's buttons, axes and POVs</span></li>
      <li><span class="num">2</span><span>The clock: Timer.getTimestamp() and RobotController.getTime() return a timestamp read once per loop and logged</span></li>
      <li><span class="num">3</span><span>SystemStats/...: battery voltage, brownout and CAN faults, CPU, memory and storage, CAN bus status, NetworkTables clients, the built-in IMU, OS, WPILib and AdvantageKit versions</span></li>
    </ul></div>''',
        "speak": "Besides the inputs and outputs you wrote, advantage kit records a lot by itself. The Driver Station: enabled state, robot mode, emergency stop, match data, and every controller. The clock: a timestamp read once per loop and logged. System stats: battery voltage, brownout and C A N faults, C P U and memory use, and the versions of W P I lib and advantage kit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Data You Get for Free: Part 2</h2><ul>
      <li><span class="num">1</span><span>RealOutputs/Console: everything the robot printed, including exceptions that crashed it</span></li>
      <li><span class="num">2</span><span>RealOutputs/Alerts: WPILib alerts from Chapter 40</span></li>
      <li><span class="num">3</span><span>RealOutputs/LoggedOpModeRobot/...: FullCycleMS, UserCodeMS, LogPeriodicMS, garbage-collection time and counts</span></li>
      <li><span class="num">4</span><span>Logger/...: time of each step of AdvantageKit's own work</span></li>
      <li><span class="num">5</span><span>NetworkInputs/... and RealMetadata/...</span></li>
      <li><span class="num">6</span><span>PowerDistribution/...: the PDH, only after you configure it</span></li>
    </ul></div>''',
        "speak": "Also free: the console, everything the robot printed, including exceptions that crashed it. Alerts from chapter forty. Timing: full cycle, user code and log periodic milliseconds, and garbage collection. The time of each step of advantage kit's own work. Dashboard values under network inputs, and your metadata. And the P D H's voltage, currents and faults, only after you configure it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three That Matter Right Away</h2><ul>
      <li><span class="num">1</span><span>Battery voltage answers the question from Lesson 47.1 the elevator's inputs could not</span></li>
      <li><span class="num">2</span><span>FullCycleMS should stay below the 20 ms loop</span></li>
      <li><span class="num">3</span><span>The clock is what makes replay possible: it stays fixed for the whole loop</span></li>
      <li><span class="num">4</span><span>Only Timer.getMonotonicTimestamp() returns the real, unlogged clock. For IO classes and timing your own code. Nothing that makes a decision should call it</span></li>
    </ul></div>''',
        "speak": "Three of these matter right away. The battery voltage answers the question from lesson forty-seven point one that the elevator's own inputs could not. The timing values show whether your code fits in the twenty millisecond loop: full cycle should stay below it. And the clock is what makes a later replay possible, because it stays fixed for the whole loop. Only get monotonic timestamp returns the real clock. It is for I O classes and timing your own code, and nothing that makes a decision should call it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Configuring the PDH</div>
    <pre class="code"><code>LoggedPowerDistribution.getInstance(CANPort.CAN_S0.value, 1, PowerDistribution.ModuleType.REV);</code></pre>''',
        "speak": "The P D H's data is not automatic in this version. The twenty twenty-six documentation says it works by default, but in the alpha seven source nothing is logged until you configure it, with the C A N bus, the P D H's C A N I D and its type, before logger start. This example assumes a P D H on the first C A N bus at its default I D, one. Use the values from your wiring sheet.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Version Notes for the Alpha</h2><ul>
      <li><span class="num">1</span><span>Version and WPILib year: built for 2027_alpha7, the course targets alpha 8. A mentor confirms the project builds and runs</span></li>
      <li><span class="num">2</span><span>Timing keys: the docs say LoggedRobot/..., the source writes LoggedOpModeRobot/...</span></li>
      <li><span class="num">3</span><span>The PDH: the docs say logged by default, with a two-argument getInstance. The source needs three arguments, and ModuleType.REV</span></li>
      <li><span class="num">4</span><span>The USB drive: the docs describe FAT32 in a roboRIO port. The source mentions Systemcore drives and gives up after 15 seconds</span></li>
    </ul></div>''',
        "speak": "This chapter follows the source, and the source differs from the documentation in these places. The library was built for alpha seven and the course targets alpha eight, so a mentor should confirm that the project builds and runs. The timing keys are logged op mode robot in the source, not logged robot. The P D H needs three arguments and the type is rev, not the documented two. And the U S B drive section differs, as covered earlier.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Version Notes</h2><ul>
      <li><span class="num">1</span><span>Templates: the installation page says template projects are not available for the 2027 alphas, while the source tree still has them, written for LoggedRobot and Commands v2</span></li>
      <li><span class="num">2</span><span>Names in examples: some snippets use older WPILib names, including a misspelled getFPGATimstamp and SmartDashboard. Use Timer.getTimestamp() and the classes from this course</span></li>
    </ul></div>''',
        "speak": "Two more. The installation page says template projects are not available for the twenty twenty-seven alphas, while the source tree still contains them, written for logged robot and commands version two. And some documentation snippets use older W P I lib names, including a misspelled timestamp call and smart dashboard. Use the timer's get timestamp and the classes from this course.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Creating subsystems before Logger.start()</span></li>
      <li><span class="num">2</span><span>Adding a receiver or metadata after start(): ignored without an error</span></li>
      <li><span class="num">3</span><span>Forgetting the annotationProcessor line: cannot find symbol</span></li>
      <li><span class="num">4</span><span>Extending OpModeRobot or TimedRobot instead of AdvantageKit's class: the logger stops the program on startup</span></li>
      <li><span class="num">5</span><span>Using the robot class's addPeriodic</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Creating subsystems before logger start. Adding a receiver or metadata after start, which is ignored without an error. Forgetting the annotation processor line, which gives cannot find symbol. Extending op mode robot or timed robot instead of advantage kit's class: the logger stops the program on startup. And using the robot class's add periodic, which advantage kit's base classes do not have.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Pitfalls</h2><ul>
      <li><span class="num">1</span><span>No USB drive at a match: the robot runs fine but writes no log. Put it on the pre-match checklist</span></li>
      <li><span class="num">2</span><span>Copying the 2026 documentation's PDH or timing keys</span></li>
      <li><span class="num">3</span><span>Leaving a tuning switch on. TUNING_MODE is still a match-day risk, and now the values you change are also recorded</span></li>
    </ul></div>''',
        "speak": "More pitfalls. No U S B drive at a match: the robot runs fine but writes no log, and nobody finds out until after the match. Put the drive on the pre-match checklist. Copying the twenty twenty-six documentation's P D H or timing keys. And leaving a tuning switch on: it is still a match-day risk, and now the values you change are also recorded.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Install the 27.0.0-alpha-7 vendordep with the Dependency Manager and add the annotationProcessor line. Ask a mentor if it is not in the list</span></li>
      <li><span class="num">2</span><span>Robot extends LoggedOpModeRobot. No custom periodic callbacks</span></li>
      <li><span class="num">3</span><span>Order: metadata and receivers, then Logger.start(), then subsystems</span></li>
      <li><span class="num">4</span><span>Record the Git commit and dirty flag as metadata. gversion needs the mentors</span></li>
      <li><span class="num">5</span><span>Free: Driver Station, clock, system stats, console, alerts, timing. The PDH needs the three-argument getInstance</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Install the vendordep with the dependency manager and add the annotation processor line to build dot Gradle. Robot extends logged op mode robot, which has no custom periodic callbacks. The order is the rule: metadata and receivers, then logger start, then the subsystems. Record the Git commit and whether the tree was dirty as metadata. You get the Driver Station, the clock, system stats, console, alerts and timing for free. Where the twenty twenty-six documentation differs from the source, follow the source.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself: Setup</h2><ul>
      <li><span class="num">1</span><span>Create a branch: git switch -c try-advantagekit</span></li>
      <li><span class="num">2</span><span>Install AdvantageKit with the Dependency Manager. Check vendordeps/AdvantageKit.json says 27.0.0-alpha-7</span></li>
      <li><span class="num">3</span><span>Add the annotationProcessor lines to build.gradle</span></li>
      <li><span class="num">4</span><span>Make the edits from Lessons 47.2 and 47.3</span></li>
      <li><span class="num">5</span><span>Replace Robot.java with the class in this lesson. Build. If it cannot find ElevatorIOInputsAutoLogged, check step 3</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist to try on your own laptop, in simulation. Work on a new branch and do not commit these changes. Ask a mentor first which version of advantage kit to install. Install it with the dependency manager, add the annotation processor line, make the edits from lessons forty-seven point two and three, replace robot dot java with the class in this lesson, and build.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself: Run It</h2><ul>
      <li><span class="num">1</span><span>Add a WPILOGWriter receiver to the else branch to get a log file in simulation, then run and click Teleoperated</span></li>
      <li><span class="num">2</span><span>A logs folder appears with a non-empty .wpilog file. You open it in AdvantageScope in Chapter 49</span></li>
      <li><span class="num">3</span><span>In NetworkTables, find AdvantageKit: Elevator, RealOutputs, DriverStation, SystemStats, RealMetadata. Compare the eleven keys with your predictions</span></li>
      <li><span class="num">4</span><span>FullCycleMS should be well below 20</span></li>
      <li><span class="num">5</span><span>Set TUNING_MODE to true: a Tuning folder appears at the top. Change kP and watch NetworkInputs follow</span></li>
      <li><span class="num">6</span><span>Undo everything: git restore, git switch -, delete the logs folder and the branch</span></li>
    </ul></div>''',
        "speak": "Then run it. Add a W P I log writer to the else branch to get a log file in simulation, click teleoperated, and a logs folder should appear with a non-empty file. In the network tables window, find advantage kit, and compare the eleven keys with your predictions from lesson forty-seven point three. Full cycle should be well below twenty. Turn on tuning mode, change a gain, and watch it follow under network inputs. Then undo everything.",
    },
]
