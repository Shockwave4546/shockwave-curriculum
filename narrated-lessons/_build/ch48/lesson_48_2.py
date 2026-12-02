BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 48 &middot; Log Replay</div>
      <h1>Wiring Up Replay</h1>
      <p class="scr-sub">Where the inputs come from, and where the replayed outputs go.</p>
    </div>''',
        "speak": "Lesson forty-eight point one chose the I O for the replay mode. This lesson fills in the rest of the replay case in Robot's setup block. Where the inputs come from, where the replayed outputs go, how to run a replay, and how to make it rerun by itself every time you save a file, which is called replay watch. As before, the advantage kit calls are text only.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>What replay needs</span></li>
      <li><span class="num">2</span><span>The replay block, line by line</span></li>
      <li><span class="num">3</span><span>What the replayed log contains</span></li>
      <li><span class="num">4</span><span>Running a replay</span></li>
      <li><span class="num">5</span><span>Replay watch</span></li>
    </ul></div>''',
        "speak": "Here is the plan. What replay needs. The replay block, line by line. What the replayed log contains. How to run a replay. And replay watch.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Replay Needs</h2><ul>
      <li><span class="num">1</span><span>A log file written by AdvantageKit (an ordinary WPILib log from another tool is not accepted)</span></li>
      <li><span class="num">2</span><span>A replay source that reads the file: WPILOGReader</span></li>
      <li><span class="num">3</span><span>A data receiver for the new outputs: the same WPILOGWriter, pointed at a new file</span></li>
      <li><span class="num">4</span><span>Optionally, no timing: run as fast as possible instead of waiting 20 ms per loop</span></li>
    </ul></div>''',
        "speak": "Replay needs three things in the logger's setup, plus one optional setting. A log file that advantage kit wrote. A replay source that reads it, which is the W P I log reader. A data receiver that records the new outputs, which is the same W P I log writer used on the robot, pointed at a new file. Optionally, no timing, to run as fast as possible.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Whole Setup Block</div>
    <pre class="code"><code>switch (Constants.CURRENT_MODE)
{
    case REAL:
        // Running on a real robot: log to a USB drive and publish to NetworkTables
        Logger.addDataReceiver(new WPILOGWriter());
        Logger.addDataReceiver(new NT4Publisher());
        break;

    case SIM:
        // Running a physics simulation: publish to NetworkTables
        Logger.addDataReceiver(new NT4Publisher());
        break;

    case REPLAY:
        // Replaying a log: set up the replay source
        setUseTiming(false);
        String logPath = LogFileUtil.findReplayLog();
        Logger.setReplaySource(new WPILOGReader(logPath));
        Logger.addDataReceiver(new WPILOGWriter(LogFileUtil.addPathSuffix(logPath, "_sim")));
        break;
}

Logger.start();</code></pre>''',
        "speak": "Here is the whole setup block from lesson forty-seven point four, with all three modes. Real logs to a U S B drive and publishes to network tables. Sim publishes to network tables. The replay case is the new part. It turns timing off, finds the log path, sets the replay source, and adds a writer for a new log whose name is the original with a suffix. Then logger start runs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Imports and Order</h2><ul>
      <li><span class="num">1</span><span>Imports: LogFileUtil, Logger, NT4Publisher, WPILOGReader and WPILOGWriter, plus LoggedOpModeRobot</span></li>
      <li><span class="num">2</span><span>Everything before Logger.start() is setup</span></li>
      <li><span class="num">3</span><span>After the logger starts, setReplaySource and addDataReceiver are ignored (AdvantageKit's source)</span></li>
    </ul></div>''',
        "speak": "The imports come from the advantage kit package, plus logged op mode robot, the base class from lesson forty-seven point four. Everything before logger start is setup. Once the logger has started, set replay source and add data receiver are ignored. Advantage kit's source checks that the logger is not running yet. So do all the setup first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">setUseTiming(false)</h2><ul>
      <li><span class="num">1</span><span>Normally LoggedOpModeRobot waits so that each loop takes 20 ms</span></li>
      <li><span class="num">2</span><span>With timing off, the next loop starts the instant the last one ends</span></li>
      <li><span class="num">3</span><span>Replay is no less accurate: the timestamp the code sees comes from the log (Lesson 48.3)</span></li>
      <li><span class="num">4</span><span>Documentation: about 50 times faster than real time for Team 6328's 2025 robot, so ten minutes becomes roughly twelve seconds</span></li>
      <li><span class="num">5</span><span>Your speed depends on your laptop and your code</span></li>
    </ul></div>''',
        "speak": "Normally the logged op mode robot waits so each loop takes twenty milliseconds. With timing off, the next loop starts the instant the last one ends. That does not make replay less accurate, because the timestamp the code sees comes from the log, not the computer's clock. The documentation measures about fifty times faster than real time for team six three two eight's twenty twenty-five robot, so ten minutes becomes about twelve seconds. Your own speed will vary.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">findReplayLog: Where It Looks</h2><ul>
      <li><span class="num">1</span><span>1. The AKIT_LOG_PATH environment variable, if set</span></li>
      <li><span class="num">2</span><span>2. The log currently open in AdvantageScope, if there is one (Chapter 49)</span></li>
      <li><span class="num">3</span><span>3. A question typed into the terminal: Enter path to file: (quotation marks are removed)</span></li>
      <li><span class="num">4</span><span>The first one that has an answer wins</span></li>
    </ul></div>''',
        "speak": "Find replay log returns the path of the file, checking three places in order. First, the environment variable A K I T log path, if it is set. Second, the log currently open in advantage scope. Third, a question in the terminal, enter path to file, where quotation marks around the path are removed. The first place with an answer wins. The first two print a line saying which source was used.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">WPILOGReader</h2><ul>
      <li><span class="num">1</span><span>Opens the file when the logger starts</span></li>
      <li><span class="num">2</span><span>Refuses it with an error if it is not a valid W P I log file</span></li>
      <li><span class="num">3</span><span>Also refuses a log not produced by AdvantageKit</span></li>
      <li><span class="num">4</span><span>A log from WPILib's own DataLog has no AdvantageKit marker, so it cannot be replayed</span></li>
    </ul></div>''',
        "speak": "The W P I log reader opens the file when the logger starts. It refuses it with an error if it is not a valid W P I log file, or if advantage kit did not produce it. A log from W P I lib's own data log has no advantage kit marker, so it cannot be replayed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Naming the New Log</h2><ul>
      <li><span class="num">1</span><span>q42.wpilog becomes q42_sim.wpilog: the suffix goes before the extension</span></li>
      <li><span class="num">2</span><span>q42_sim.wpilog becomes q42_sim_2.wpilog: the name already ends with the suffix, so a number is added</span></li>
      <li><span class="num">3</span><span>q42_sim_2.wpilog becomes q42_sim_3.wpilog: the number is increased</span></li>
      <li><span class="num">4</span><span>practice_1.wpilog becomes practice_1_sim.wpilog: a trailing _1 that does not follow the suffix is part of the name</span></li>
    </ul></div>''',
        "speak": "Add path suffix builds the new name from the original, so the two files never collide. Q forty-two becomes q forty-two underscore sim. A second pass on that adds a number, underscore two, and then three. And a trailing underscore one that does not follow the suffix is part of the name, so practice one becomes practice one underscore sim.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Writer Deletes Files</h2><ul>
      <li><span class="num">1</span><span>WPILOGWriter deletes a file that already has the name it was given before it starts writing</span></li>
      <li><span class="num">2</span><span>Replaying q42.wpilog twice rewrites q42_sim.wpilog: fine</span></li>
      <li><span class="num">3</span><span>Giving the writer the original path would delete your match log and write the replay in its place</span></li>
      <li><span class="num">4</span><span>Always use addPathSuffix</span></li>
    </ul></div>''',
        "speak": "This matters because the W P I log writer deletes a file that already has the name it was given, before it starts writing. Replaying q forty-two twice writes the underscore sim file twice, replacing the first replay, and that is fine. What would not be fine is giving the writer the path of the original. It would delete your match log and write the replay's output in its place. Use add path suffix.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What the Replayed Log Contains</h2><ul>
      <li><span class="num">1</span><span>Your input tables, such as Elevator/...: the original inputs, copied through unchanged</span></li>
      <li><span class="num">2</span><span>RealOutputs: the outputs the robot recorded at the match</span></li>
      <li><span class="num">3</span><span>ReplayOutputs: the outputs the code recorded during this replay</span></li>
      <li><span class="num">4</span><span>RealMetadata and ReplayMetadata: the metadata of the original run and of this replay</span></li>
    </ul></div>''',
        "speak": "The replayed log is the original log plus the new run, in separate tables. Your input tables hold the original inputs, copied through unchanged. Real outputs holds the outputs the robot recorded at the match. Replay outputs holds the outputs the code recorded during this replay. And real metadata and replay metadata hold the metadata of the original run, and of this replay.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Comparing Real and Replay</h2><ul>
      <li><span class="num">1</span><span>In replay, Logger.recordOutput("Elevator/CommandedVolts", volts) goes to ReplayOutputs/Elevator/CommandedVolts</span></li>
      <li><span class="num">2</span><span>At the match, the same call went to RealOutputs/Elevator/CommandedVolts</span></li>
      <li><span class="num">3</span><span>If the code is deterministic and unchanged, the two are identical</span></li>
      <li><span class="num">4</span><span>That comparison is the first thing to do with any replay (Lesson 48.4)</span></li>
    </ul></div>''',
        "speak": "In replay, a record output call for Elevator commanded volts goes to replay outputs. The same call at the match went to real outputs. If the code is deterministic and unchanged, the two are identical. That comparison is the first thing to do with any replay, and lesson forty-eight point four shows it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Running a Replay</h2><ul>
      <li><span class="num">1</span><span>1. In Constants, set SIM_MODE to Mode.REPLAY</span></li>
      <li><span class="num">2</span><span>2. Choose WPILib: Simulate Robot Code; uncheck all the extensions, including Sim GUI; press Ok</span></li>
      <li><span class="num">3</span><span>3. If there is no log path, give it the path to the .wpilog file in the terminal</span></li>
      <li><span class="num">4</span><span>4. It runs through the whole log as fast as it can, then exits by itself; the last line names the new _sim log</span></li>
    </ul></div>''',
        "speak": "To run a replay, on your laptop, with a saved log. One, in Constants, set sim mode to replay. Two, choose W P I lib: Simulate Robot Code in V S code, and uncheck all of the extensions, including the sim GUI, then press okay. Three, if the program has no log path, give it the path in the terminal. Four, it runs through the whole log, then exits by itself. The last line names the new log.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Extensions Must Be Off</h2><ul>
      <li><span class="num">1</span><span>In replay the log provides every input, including Driver Station data</span></li>
      <li><span class="num">2</span><span>So the GUI and the simulated Driver Station must not feed in anything else</span></li>
      <li><span class="num">3</span><span>If AdvantageKit finds any extension loaded at replay start, it reports an error and exits</span></li>
      <li><span class="num">4</span><span>Lesson 31.3: keep Sim GUI selected for simulation mode; for replay, uncheck it</span></li>
      <li><span class="num">5</span><span>Simulation with extensions off has no Driver Station to enable the robot</span></li>
    </ul></div>''',
        "speak": "The extensions must be off. In replay the log provides every input, including the Driver Station data, so the sim GUI and the simulated Driver Station must not feed in anything else. Advantage kit enforces this: if it finds an extension at replay start, it reports an error and exits. Lesson thirty-one point three said to keep sim GUI selected, which is right for simulation. For replay, uncheck it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Choosing the Mode from the Command Line</h2><ul>
      <li><span class="num">1</span><span>An optional build.gradle change lets you choose the mode without editing Constants</span></li>
      <li><span class="num">2</span><span>It also turns the GUI on in simulation and off in replay automatically</span></li>
      <li><span class="num">3</span><span>Constants reads the mode from a property: Mode.valueOf(System.getProperty("simMode", "SIM"))</span></li>
      <li><span class="num">4</span><span>Ask a mentor to make the change with you first (Lesson 31.2)</span></li>
    </ul></div>''',
        "speak": "There is an optional way to choose the mode from the command line. Advantage kit's documentation shows a small build dot Gradle change that lets you choose without editing constants, and that also turns the GUI on in simulation and off in replay automatically. Constants then reads the mode from a property. Ask a mentor to make the Gradle change with you before using it, as lesson thirty-one point two advised for terminal commands.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Three Ways to Run</div>
    <pre class="code"><code>./gradlew run                                      # Simulation, with the GUI enabled
./gradlew run -Dakit.log.path=/path/to/log.wpilog  # Replay a specific log file
./gradlew run -DsimMode=REPLAY                     # Replay the log open in AdvantageScope, or prompt for a path</code></pre>''',
        "speak": "With that change, you run from a terminal. Plain Gradle run is simulation, with the GUI enabled. Adding a log path property replays a specific log file. Setting the sim mode property to replay replays the log open in advantage scope, or prompts for a path. When a log path is given this way, replay needs no other input and exits when the log ends, which also allows it to run on a server.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Replay Watch</h2><ul>
      <li><span class="num">1</span><span>Replays the log once, then again every time you save a file under src</span></li>
      <li><span class="num">2</span><span>Each run updates the output log</span></li>
      <li><span class="num">3</span><span>AdvantageScope keeps your graphs and time range when new data arrives (Chapter 49)</span></li>
      <li><span class="num">4</span><span>Best on short logs and a computer with a fast single core</span></li>
    </ul></div>''',
        "speak": "Some jobs need many quick re-runs. Change a line, replay, look at the graph, change it again. Replay watch does the re-running for you. It replays the log once, then replays again every time you save a file under S R C, updating the output log each time. Advantage scope keeps your graphs and time range. The documentation advises short logs, and a computer with a fast single core.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Using Replay Watch</h2><ul>
      <li><span class="num">1</span><span>1. Set up replay as above, with setUseTiming(false) and the default writer open behavior</span></li>
      <li><span class="num">2</span><span>2. Make sure build.gradle has the replayWatch task</span></li>
      <li><span class="num">3</span><span>3. Give it the log: open it in AdvantageScope, or set AKIT_LOG_PATH</span></li>
      <li><span class="num">4</span><span>4. In the project folder, run ./gradlew replayWatch (macOS or Linux) or gradlew.bat replayWatch (Windows)</span></li>
      <li><span class="num">5</span><span>5. Edit and save: each run overwrites the previous replayed log and never touches the original</span></li>
    </ul></div>''',
        "speak": "To use it. One, set up replay as above, with timing off. The writer should use the default open behavior, which opens the new log in advantage scope. Two, make sure build dot Gradle has the replay watch task. Three, give it the log, by opening it in advantage scope or setting the environment variable. Four, run replay watch from a terminal. Five, edit and save: each run overwrites the previous replayed log, and never touches the original.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The replayWatch Task</div>
    <pre class="code"><code>task(replayWatch, type: JavaExec) {
    mainClass = "org.littletonrobotics.junction.ReplayWatch"
    classpath = sourceSets.main.runtimeClasspath
}</code></pre>''',
        "speak": "This is the task that advantage kit's installation page for existing projects adds to build dot Gradle. It is a Java exec task. It sets the main class to advantage kit's replay watch class, and uses the project's runtime class path.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Leaving the Sim GUI on during replay: AdvantageKit exits with an error</span></li>
      <li><span class="num">2</span><span>Replaying a log AdvantageKit did not write</span></li>
      <li><span class="num">3</span><span>Setting the replay source or a receiver after Logger.start(): both calls are ignored</span></li>
      <li><span class="num">4</span><span>Giving the writer the original log's path: it deletes the match log</span></li>
    </ul></div>''',
        "speak": "Common pitfalls. Leaving the sim GUI on during replay: advantage kit exits with an error. Replaying a log that advantage kit did not write. Setting the replay source or a receiver after logger start, when both calls are ignored. And giving the writer the original log's path, because it deletes an existing file of that name before writing. Always use add path suffix.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Forgetting setUseTiming(false): replay works, but at real speed</span></li>
      <li><span class="num">2</span><span>Replaying different code and expecting a perfect match; GitSHA and GitDirty tell you which version made a log</span></li>
      <li><span class="num">3</span><span>Rerunning replay and keeping the old _sim file: it is overwritten, so copy it first</span></li>
    </ul></div>''',
        "speak": "Three more. Forgetting timing off: replay still works, but at real speed, so ten minutes of match takes ten minutes. Replaying a different version of the code and expecting a perfect match. Changed code gives different outputs wherever the changed logic matters, and lesson forty-seven point four's git S H A and git dirty metadata tell you which version made a log. And rerunning replay and losing the old underscore sim file. Copy it first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways (1)</h2><ul>
      <li><span class="num">1</span><span>Replay needs an AdvantageKit log, a replay source (WPILOGReader), a data receiver (WPILOGWriter) and optionally setUseTiming(false); all before Logger.start()</span></li>
      <li><span class="num">2</span><span>findReplayLog checks AKIT_LOG_PATH, then the log open in AdvantageScope, then asks in the terminal</span></li>
      <li><span class="num">3</span><span>addPathSuffix names the new log; the writer deletes any existing file with that name, so never give it the original path</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Replay needs an advantage kit log, a replay source, a data receiver for the new outputs, and optionally timing off, all configured before logger start. Find replay log checks the environment variable, then the log open in advantage scope, then asks in the terminal. Add path suffix names the new log, and the writer deletes any existing file with that name, so never give it the original path.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways (2)</h2><ul>
      <li><span class="num">1</span><span>The replayed log keeps the original inputs and RealOutputs, and adds ReplayOutputs</span></li>
      <li><span class="num">2</span><span>Run replay with all simulation extensions unchecked; the program runs through the log and exits by itself</span></li>
      <li><span class="num">3</span><span>Replay watch replays every time you save a file under src, best on short logs</span></li>
    </ul></div>''',
        "speak": "The replayed log keeps the original inputs and real outputs, and adds replay outputs for what the code produced during replay. Run replay with all simulation extensions unchecked. The program runs through the log and exits by itself. And replay watch replays again every time you save a file under S R C, so you can iterate quickly, best on short logs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Replace the data receivers with the switch; keep your metadata before it and Logger.start() after</span></li>
      <li><span class="num">2</span><span>Make a log: add a WPILOGWriter in the SIM case, run the simulation, move the elevator and stop; note the log path</span></li>
      <li><span class="num">3</span><span>Switch to REPLAY, uncheck every extension, give it the path</span></li>
      <li><span class="num">4</span><span>Check for the _sim log; rerun and see it replaced while the original stays</span></li>
      <li><span class="num">5</span><span>Add Logger.recordOutput("Elevator/ErrorMeters", ...) and replay again</span></li>
      <li><span class="num">6</span><span>Put everything back with git restore</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Replace the data receivers with the switch from this lesson. First make a log: add a writer in the sim case, run the simulation, move the elevator, and note the log's path. Then switch to replay, uncheck every extension, and give it that path. You should get a second file ending in underscore sim. Then add an error meters output line and replay again. Do not commit these changes.",
    },
]
