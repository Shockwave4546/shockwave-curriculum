BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 48 &middot; Log Replay</div>
      <h1>The Determinism Rules and Replay Gotchas</h1>
      <p class="scr-sub">What must be true of your code for replay to work.</p>
    </div>''',
        "speak": "Replay works when the robot code is a pure function of its logged inputs. Lesson forty-three point four's golden rules already said be deterministic. This lesson says exactly what that means. Which data advantage kit records for you, which data you must route through an I O, which habits quietly break replay, and how to notice when one has. It ends by checking the chapter forty-four elevator against the rules.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>What is recorded for you, and what is not</span></li>
      <li><span class="num">2</span><span>The eight rules</span></li>
      <li><span class="num">3</span><span>Two traps with uninitialized inputs</span></li>
      <li><span class="num">4</span><span>The tunables trap</span></li>
      <li><span class="num">5</span><span>Auditing the elevator, finding a leak, and more gotchas</span></li>
    </ul></div>''',
        "speak": "Here is the plan. What is recorded for you, and what is not. The eight rules. Two traps with uninitialized inputs. The tunables trap. And then an audit of the elevator, how to find a leak, and some more gotchas.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Test Replay Regularly</h2><ul>
      <li><span class="num">1</span><span>It is easy to accidentally use data that is not properly logged</span></li>
      <li><span class="num">2</span><span>AdvantageKit's advice: test replay regularly and confirm replayed outputs match the real ones</span></li>
      <li><span class="num">3</span><span>Find the mistake early, before an event</span></li>
      <li><span class="num">4</span><span>A replay that quietly differs is worse than no replay, because you would trust it</span></li>
    </ul></div>''',
        "speak": "Advantage kit's documentation puts it plainly. It is easy to accidentally use data that is not properly logged. Its advice is to test replay regularly during development, and confirm that the replayed outputs match the real ones, because finding the mistake early is the key to fixing it before an event. A replay whose outputs quietly differ from the original is worse than no replay, because you would trust it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Recorded for You (1)</h2><ul>
      <li><span class="num">1</span><span>Time: Timer.getTimestamp() and RobotController.getTime() are replay-safe</span></li>
      <li><span class="num">2</span><span>AdvantageKit installs its own time source when the logger starts</span></li>
      <li><span class="num">3</span><span>It reads the clock once at the start of each loop and replays the logged value</span></li>
      <li><span class="num">4</span><span>Every call in one loop returns the same number</span></li>
    </ul></div>''',
        "speak": "The first rows are free. Time is replay safe: get timestamp and get time. Advantage kit installs its own time source when the logger starts, reads the clock once at the start of each loop, and replays the logged value. Every call in one loop returns the same number.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Recorded for You (2)</h2><ul>
      <li><span class="num">1</span><span>Driver Station and controller data: enabled state, match info, joysticks, buttons; recorded automatically under DriverStation</span></li>
      <li><span class="num">2</span><span>Dashboard values read through LoggedNetworkNumber, LoggedNetworkString, LoggedNetworkBoolean or LoggedNetworkChooser: recorded under NetworkInputs</span></li>
      <li><span class="num">3</span><span>Everything an I/O reads: replay-safe if it goes through an I/O's inputs and Logger.processInputs</span></li>
    </ul></div>''',
        "speak": "Driver Station and controller data, such as the enabled state, match info, joysticks and buttons, is recorded and replayed automatically. Dashboard values read through advantage kit's logged network classes are recorded every loop under network inputs. And everything an I O reads is replay safe, if it goes through the I O's inputs and process inputs. That is what the inputs class is for.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Not Recorded</h2><ul>
      <li><span class="num">1</span><span>Anything else: the computer's own clock, random numbers, other threads, files, plain NetworkTables reads</span></li>
      <li><span class="num">2</span><span>Nothing records them, so replay cannot reproduce them</span></li>
      <li><span class="num">3</span><span>The first rows are free; the last row is where mistakes live</span></li>
    </ul></div>''',
        "speak": "Anything else is not replay safe. The computer's own clock, random numbers, other threads, files, and plain network tables reads. Nothing records them, so replay cannot reproduce them. The first rows are free. The last row is where mistakes live.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Rules 1 and 2</h2><ul>
      <li><span class="num">1</span><span>1. Hardware data goes through an I/O: any value from a device, even a vision coprocessor on NetworkTables, must be an inputs field passed to Logger.processInputs</span></li>
      <li><span class="num">2</span><span>2. Read time only from WPILib's time source: Timer.getTimestamp() and RobotController.getTime() are replayed</span></li>
    </ul></div>''',
        "speak": "Rule one: hardware data goes through an I O. Any value that comes from a device, including a vision coprocessor on network tables, must be a field in an inputs class and pass through process inputs. A value read any other way is invisible to the log. Rule two: read time only from W P I lib's time source, get timestamp and get time. Those are replayed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Not Replay-Safe Clocks</h2><ul>
      <li><span class="num">1</span><span>System.nanoTime() and System.currentTimeMillis(): AdvantageKit changes WPILib's time source only; Java's clocks are the computer's clock</span></li>
      <li><span class="num">2</span><span>Timer.getMonotonicTimestamp() and RobotController.getMonotonicTime(): the real clock on purpose, for use inside I/O implementations; not replayed</span></li>
    </ul></div>''',
        "speak": "These are not replay safe. System nano time and System current time millis, because advantage kit changes only W P I lib's time source, and Java's own clocks are the computer's clock. And the monotonic timestamp and monotonic time calls, which return the real clock on purpose, for use inside I O implementations. In replay they are not replayed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Commands v3 Is Already Safe</h2><ul>
      <li><span class="num">1</span><span>In the alpha 8 source, coroutine.wait(...) computes its deadline from RobotController.getTime()</span></li>
      <li><span class="num">2</span><span>So does the timeout in waitUntil(condition, timeout), and so does a Timer object</span></li>
      <li><span class="num">3</span><span>A command that waits 0.3 seconds waits 0.3 log seconds in replay</span></li>
      <li><span class="num">4</span><span>So the Chapter 44 elevator's homeCommand replays correctly, even when replay runs many times faster</span></li>
    </ul></div>''',
        "speak": "Commands version three is already on the safe side. In the alpha eight source, coroutine wait, and the timeout in wait until, compute their deadlines from get time, and a timer object reads get time too. A command that waits point three seconds waits point three log seconds in replay. That is why the chapter forty-four elevator's home command replays correctly, even when replay runs many times faster than the match.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Rules 3 and 4</h2><ul>
      <li><span class="num">1</span><span>3. No random numbers: replay cannot make a generator return what it returned at the match; use a value from an input</span></li>
      <li><span class="num">2</span><span>4. Keep the logic on one thread: replay cannot recreate thread scheduling, and Logger.recordOutput and Logger.processInputs are not thread-safe</span></li>
      <li><span class="num">3</span><span>If a thread is truly needed, it belongs inside an I/O implementation, which records results as inputs</span></li>
      <li><span class="num">4</span><span>Control loops run well at 50 Hz in the main thread</span></li>
    </ul></div>''',
        "speak": "Rule three: no random numbers. A replay cannot make a random generator return what it returned at the match. If the code needs variety, use a value that comes from an input. Rule four: keep the logic on one thread. Replay cannot recreate how threads were scheduled, and record output and process inputs are not thread safe. A thread, if truly needed, belongs inside an I O implementation. Control loops run well at fifty hertz in the main thread.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Rules 5 and 6</h2><ul>
      <li><span class="num">1</span><span>5. Dashboard and NetworkTables data are inputs: SmartDashboard.getNumber or a raw Tunables read in subsystem logic will not replay</span></li>
      <li><span class="num">2</span><span>Use LoggedNetwork classes for dashboard values (Lesson 47.2's TunableNumber does), or an I/O layer for a coprocessor</span></li>
      <li><span class="num">3</span><span>6. Files are inputs: data read from a file must be recorded as an input</span></li>
    </ul></div>''',
        "speak": "Rule five: dashboard and network tables data are inputs. A call such as smart dashboard get number, or a raw tunables read in subsystem logic, will not replay. Use advantage kit's logged network classes for dashboard values, as lesson forty-seven point two's tunable number does, or an I O layer for a coprocessor. Rule six: files are inputs. Data that is read from them must be recorded as an input.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Rules 7 and 8</h2><ul>
      <li><span class="num">1</span><span>7. Do not let unordered collections decide anything: looping over a HashMap or HashSet can give a different order on another run; use a List or LinkedHashMap, or sort first</span></li>
      <li><span class="num">2</span><span>8. No logic in the I/O: the real I/O is not built in replay and the replay I/O is empty, so a decision hiding in an I/O silently disappears</span></li>
      <li><span class="num">3</span><span>Lesson 43.4 gave a design reason; this is the second</span></li>
    </ul></div>''',
        "speak": "Rule seven: do not let unordered collections decide anything. Looping over a hash map or hash set can give a different order on another run, so identical code does things in a different sequence. Use a list or a linked hash map, or sort first. Rule eight: no logic in the I O. In replay the real I O is not built, and the replay I O is empty, so a decision hiding in an I O silently disappears.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Trap 1: Before Logger.start()</h2><ul>
      <li><span class="num">1</span><span>Before Logger.start(), nothing is recorded</span></li>
      <li><span class="num">2</span><span>Timestamps and Driver Station data read before the logger starts are not deterministic</span></li>
      <li><span class="num">3</span><span>That includes work done while a field initializer runs, because field initializers run before the constructor body</span></li>
    </ul></div>''',
        "speak": "Two traps with uninitialized inputs. First: before logger start, nothing is recorded. Timestamps and Driver Station data read before the logger has started are not deterministic and should not be used. That includes anything done while a field initializer runs, because field initializers run before the constructor body.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Field Initializer Versus Constructor</div>
    <pre class="code"><code>public class Robot extends LoggedOpModeRobot
{
    // DANGER: this initializer runs before the constructor body, so before Logger.start()
    final Elevator badElevator = new Elevator(new ElevatorIOSim(), kP, kG);

    // Better: declare the field, and build the subsystem in the constructor after Logger.start()
    final Elevator elevator;

    public Robot()
    {
        // ... metadata, data receivers, replay source
        Logger.start();

        // The logger is running now, so subsystems may read time and Driver Station data
        elevator = new Elevator(new ElevatorIOSim(), kP, kG);
    }
}</code></pre>''',
        "speak": "Here is the danger. The bad elevator field is built in an initializer, which runs before the constructor body, so before logger start. Better: declare the field, and build the subsystem in the constructor after logger start. The logger is running now, so subsystems may read time and Driver Station data.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Setup Order</h2><ul>
      <li><span class="num">1</span><span>Lesson 47.4 told you to create subsystems after Logger.start(); this is the reason</span></li>
      <li><span class="num">2</span><span>It is why Lesson 48.1 built the elevator in the constructor after the setup block</span></li>
      <li><span class="num">3</span><span>Button bindings should also be set up after Logger.start()</span></li>
    </ul></div>''',
        "speak": "Lesson forty-seven point four already told you to create subsystems after logger start. This is the reason, and it is why lesson forty-eight point one built the elevator in the constructor after the setup block. Button bindings should also be set up after logger start.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Trap 2: Defaults Until the First Update</h2><ul>
      <li><span class="num">1</span><span>Inputs are filled when the IO is read and processed, in a side job inside Scheduler.run() (Lesson 43.1)</span></li>
      <li><span class="num">2</span><span>So a constructor that reads inputs.positionMeters sees 0.0, in the real run and in replay alike</span></li>
      <li><span class="num">3</span><span>Keep inputs out of constructors</span></li>
      <li><span class="num">4</span><span>Chapter 44's Elevator constructor only stores the I/O, adds the side jobs and sets the default command</span></li>
    </ul></div>''',
        "speak": "Second trap: inputs have only their defaults until the first update. In a commands version three subsystem, the inputs are filled in a side job inside scheduler run, which has not happened yet while the constructor is running. A constructor that reads position meters sees zero, in the real run and in replay. Keep inputs out of constructors. The chapter forty-four elevator's constructor only stores the I O, adds the side jobs, and sets the default command.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A New Field Holds Its Default</h2><ul>
      <li><span class="num">1</span><span>Generated fromLog reads each field with its current value as the default</span></li>
      <li><span class="num">2</span><span>If the log has no such field, it keeps that default</span></li>
      <li><span class="num">3</span><span>Add a new field to the inputs class after a match, and replaying the old log gives it its default for the whole replay</span></li>
      <li><span class="num">4</span><span>The logic then runs on a value the real robot never had</span></li>
      <li><span class="num">5</span><span>Treat a log as belonging to the version of the inputs class that wrote it</span></li>
    </ul></div>''',
        "speak": "The same idea explains a replay only surprise. The generated from log method reads each field with its current value as the default, and keeps that default if the log has no such field. So if you add a new field to the inputs class after a match, replaying that old log gives the new field its default for the whole replay. The logic then runs on a value the robot never had. Treat a log as belonging to the version of the inputs class that wrote it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Tunables Trap</h2><ul>
      <li><span class="num">1</span><span>Lesson 44.3's elevator reads its gains from WPILib's Tunables, which come from NetworkTables</span></li>
      <li><span class="num">2</span><span>A gain changed from a dashboard is a hidden input: the code uses it and nothing records it</span></li>
      <li><span class="num">3</span><span>AdvantageKit's source records only its own LoggedNetwork classes</span></li>
      <li><span class="num">4</span><span>In replay nobody changes the gain, so the outputs differ wherever the changed gain mattered</span></li>
    </ul></div>''',
        "speak": "Lesson forty-four point three let the elevator read its gains from W P I lib's tunables. Those values come from network tables, so a gain changed from a dashboard is a hidden input. Someone changes it, the code uses it, and nothing records it. Advantage kit's source records only its own logged network classes. In replay, nobody changes the gain, so the replayed outputs differ from the match wherever the changed gain mattered.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How TunableNumber Closes the Gap</h2><ul>
      <li><span class="num">1</span><span>Lesson 47.2: with tuning mode on, TunableNumber holds a LoggedNetworkNumber</span></li>
      <li><span class="num">2</span><span>It reads NetworkTables once per loop, records the value under NetworkInputs and replays it</span></li>
      <li><span class="num">3</span><span>A LoggedNetworkNumber is a DoubleSupplier, so the elevator's constructor did not have to change</span></li>
    </ul></div>''',
        "speak": "Lesson forty-seven point two already closed this gap for the team's tunable number. With tuning mode on, it holds a logged network number, which reads network tables once per loop, records the value under network inputs, and replays it from the log. Because a logged network number is a double supplier, the elevator's constructor did not have to change.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Replay-Safe Gain</div>
    <pre class="code"><code>DoubleSupplier kP = new LoggedNetworkNumber("/Tuning/Elevator/kP", Constants.Elevator.KP_VOLTS_PER_METER);</code></pre>''',
        "speak": "Here is the kind of line that makes the gain replay safe. A double supplier named K P, built as a logged network number, with its path under tuning, elevator, K P, and the constant as its default.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Is Still Unsafe</h2><ul>
      <li><span class="num">1</span><span>With TunableNumber, a tuning session replays</span></li>
      <li><span class="num">2</span><span>With tuning mode off, the gain is a constant in your code, which replays perfectly</span></li>
      <li><span class="num">3</span><span>Still unsafe: a gain or setting read directly from Tunables.addDouble(...), SmartDashboard, or a plain NetworkTables call</span></li>
      <li><span class="num">4</span><span>Route those through TunableNumber or a LoggedNetwork class before you rely on a replay</span></li>
    </ul></div>''',
        "speak": "So with the course's tunable number, a tuning session replays. And with tuning mode off, the gain is a constant in your code, which replays perfectly. What is still unsafe is any gain or setting read directly from tunables add double, as in lesson forty-four point three's own example, or from smart dashboard, or a plain network tables call. Route those through tunable number or a logged network class before you rely on a replay.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Auditing the Elevator (1)</h2><ul>
      <li><span class="num">1</span><span>io.updateInputs and the inputs: yes; the IO fills them, processInputs records them, replay overwrites them from the log</span></li>
      <li><span class="num">2</span><span>kP and kG: depends; a constant or a TunableNumber is safe, a raw WPILib Tunables value is not</span></li>
      <li><span class="num">3</span><span>PIDController.calculate: yes; a fixed 0.02 s period and no clock</span></li>
      <li><span class="num">4</span><span>ElevatorFeedforward.calculate: yes; pure arithmetic</span></li>
    </ul></div>''',
        "speak": "Now the audit of lesson forty-four point five's elevator, checked against the rules. The I O's update inputs and the inputs: yes. The gains, K P and K G: it depends. A constant or a tunable number is safe, a raw tunables value is not. The P I D controller's calculate: yes, because it uses a fixed point oh two second period and no clock. And the feedforward's calculate: yes, because it is pure arithmetic.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Auditing the Elevator (2)</h2><ul>
      <li><span class="num">1</span><span>coroutine.wait in homeCommand: yes; uses RobotController.getTime()</span></li>
      <li><span class="num">2</span><span>io.setVoltage: yes, an output; the replay I/O ignores it</span></li>
      <li><span class="num">3</span><span>The state, goal and homing fields: yes; set by commands started by replayed Driver Station data and the elevator's own logic</span></li>
      <li><span class="num">4</span><span>The logging calls: yes, outputs that only read</span></li>
    </ul></div>''',
        "speak": "The wait in the home command: yes, it uses get time. Set voltage: yes, it is an output, which the replay I O ignores. The state, goal and homing fields: yes, set by commands started by replayed Driver Station data and by the elevator's own logic. The logging calls: yes, they only read. Only one line depends on setup, where the gains come from, and with tunable number even that is safe.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checking Is a Table, Not an Investigation</h2><ul>
      <li><span class="num">1</span><span>Only one line depends on how the robot is set up: where the gains come from</span></li>
      <li><span class="num">2</span><span>With TunableNumber, even that one is safe</span></li>
      <li><span class="num">3</span><span>Everything else is safe: a result of the I/O layer from Chapter 43</span></li>
      <li><span class="num">4</span><span>With every sensor behind an I/O, checking a subsystem for replay is a table, not an investigation</span></li>
    </ul></div>''',
        "speak": "With every sensor behind an I O, checking a subsystem for replay is a table like this one, not an investigation. That is a result of the I O layer from chapter forty-three.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Finding a Leak</h2><ul>
      <li><span class="num">1</span><span>If replayed outputs differ on unchanged code, a hidden input leaked in</span></li>
      <li><span class="num">2</span><span>That is a bug report about the code, not a failure of replay</span></li>
      <li><span class="num">3</span><span>1. Compare one output, such as Elevator/CommandedVolts, and find the first loop where they differ</span></li>
      <li><span class="num">4</span><span>2. Ask what the code read in that loop that is not in the recorded-data table</span></li>
      <li><span class="num">5</span><span>3. Add recordOutput lines for intermediate values, replay again, see where they first part</span></li>
      <li><span class="num">6</span><span>4. Fix the cause, usually by routing the value through an I/O or an input class, and replay until they match</span></li>
    </ul></div>''',
        "speak": "If the replayed outputs differ from the real ones when the code has not changed, a hidden input has leaked in. That is not a failure of replay, it is a valuable bug report about the code. Compare one output, such as commanded volts, and find the first loop where they differ. Ask what the code read in that loop that is not in the recorded table. Add record output lines, replay, and fix the cause. Repeat until the outputs match.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Replay Gotchas</h2><ul>
      <li><span class="num">1</span><span>Different code version: replay the same commit that made the log; record GitSHA and GitDirty</span></li>
      <li><span class="num">2</span><span>A log from another tool: only AdvantageKit logs replay</span></li>
      <li><span class="num">3</span><span>DriverStation.waitForDsConnection is not compatible with replay</span></li>
      <li><span class="num">4</span><span>A new input field: old logs give it its default</span></li>
      <li><span class="num">5</span><span>Replay can't change inputs: it shows what new code computes, not how the world reacts</span></li>
    </ul></div>''',
        "speak": "More gotchas. Different code version: to check determinism, replay the same commit that made the log, and record git S H A and git dirty as metadata. A log from another tool cannot be replayed. The Driver Station wait for D S connection call is not compatible with advantage kit's replay. A new input field gives old logs its default. And replay can't change inputs. It shows what new code computes, not how the world would react.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Trusting a replay you have not compared</span></li>
      <li><span class="num">2</span><span>Using Timer.getMonotonicTimestamp() or System.nanoTime() because it is more accurate: it is the real clock; use Timer.getTimestamp()</span></li>
      <li><span class="num">3</span><span>Reading a gain straight from Tunables: use TunableNumber or a LoggedNetwork class</span></li>
      <li><span class="num">4</span><span>Building a subsystem in a field initializer</span></li>
    </ul></div>''',
        "speak": "Common pitfalls. Trusting a replay you have not compared: one that runs without errors can still be wrong. Using the monotonic timestamp or nano time because it is more accurate. It is the real clock, which replay does not reproduce. Reading a gain straight from tunables. And building a subsystem in a field initializer, which runs before logger start.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Reading inputs in a constructor: they hold defaults until the first loop</span></li>
      <li><span class="num">2</span><span>A thread in the subsystem for performance: move it into an I/O implementation</span></li>
      <li><span class="num">3</span><span>Debugging a mismatch by changing the logic first: add output logging and find the leak first</span></li>
      <li><span class="num">4</span><span>Replaying an old log after adding input fields</span></li>
    </ul></div>''',
        "speak": "Reading inputs in a constructor, where they hold defaults until the first loop. A thread in the subsystem for performance, which belongs in an I O implementation. Debugging a mismatch by changing the logic first: add output logging and find the leak first, or you cannot tell which change did what. And replaying an old log after adding input fields.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways (1)</h2><ul>
      <li><span class="num">1</span><span>Replay needs deterministic code; AdvantageKit records time, Driver Station and controller data, and LoggedNetwork values; everything else comes in through an I/O's inputs</span></li>
      <li><span class="num">2</span><span>Use Timer.getTimestamp() or RobotController.getTime(); nanoTime, currentTimeMillis and the monotonic clocks are not replayed</span></li>
      <li><span class="num">3</span><span>No random numbers, no cross-thread logic, no plain NetworkTables or file reads, no unordered collections, no logic in the I/O</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Replay needs deterministic code. Advantage kit records time, Driver Station and controller data, and values read through its logged network classes. Everything else must come through an I O's inputs. Use get timestamp or get time, not nano time or the monotonic clocks. And no random numbers, no logic across threads, no plain network tables or file reads, no decisions from unordered collections, and no logic in the I O.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways (2)</h2><ul>
      <li><span class="num">1</span><span>Build subsystems in the constructor after Logger.start(); keep inputs out of constructors; a new inputs field holds its default in old logs</span></li>
      <li><span class="num">2</span><span>A gain read straight from WPILib's Tunables is a hidden input; the team's TunableNumber wraps LoggedNetworkNumber, so it replays</span></li>
      <li><span class="num">3</span><span>Test replay regularly; when outputs differ on unchanged code, find the first loop that differs, log more outputs and fix the cause</span></li>
    </ul></div>''',
        "speak": "Build subsystems in the constructor after logger start, and keep inputs out of constructors. A field added to the inputs class after a log was recorded holds its default when that log is replayed. A gain read straight from W P I lib's tunables is a hidden input, but the team's tunable number wraps a logged network number, so it replays. And test replay regularly.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: The Loop Counter</div>
    <pre class="code"><code>loops++;
if (loops % 50 == 0)
{
    System.out.println("loop " + loops + "  Timer " + Timer.getTimestamp() + "  nanoTime " + System.nanoTime() / 1.0e9);
}</code></pre>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Step one adds a counter field named loops to Robot, and these lines in robot periodic. Every fiftieth loop, it prints the loop count, the timer's timestamp, and the nano time in seconds. You will need the import for the W P I lib timer.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run in SIM mode, collect a few printed lines, and note the new log's path</span></li>
      <li><span class="num">2</span><span>Run in REPLAY mode, every extension unchecked, with that log path</span></li>
      <li><span class="num">3</span><span>The Timer numbers should be identical, loop for loop; the nanoTime numbers should be completely different</span></li>
      <li><span class="num">4</span><span>Do a paper audit of your own elevator: list every value it reads, which table row it belongs to, and whether it replays; show a mentor</span></li>
      <li><span class="num">5</span><span>Remove the printing lines, set SIM_MODE back and git restore</span></li>
    </ul></div>''',
        "speak": "Run in sim mode, and copy the first three printed lines. Then run in replay mode with every extension unchecked and the log's path. The timer numbers should be identical, loop for loop, because the time came from the log. The nano time numbers should be completely different, because nothing recorded them. Then do a paper audit of your own elevator, and show your list to a mentor. Do not commit these changes.",
    },
]
