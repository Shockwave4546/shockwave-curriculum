BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 48 &middot; Log Replay</div>
      <h1>The Promise of Replay</h1>
      <p class="scr-sub">Run the match again on a laptop, with the same inputs.</p>
    </div>''',
        "speak": "Chapter forty-seven made the elevator record every input it receives, every loop, into a log file. This chapter is about what that buys you. After a match, you can run your robot code on a laptop, feed it the logged inputs, and watch it make the same decisions it made on the field. This lesson covers the promise, and the three modes that make it possible.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The promise of replay</span></li>
      <li><span class="num">2</span><span>The three modes: real, simulation and replay</span></li>
      <li><span class="num">3</span><span>Choosing the mode, and the I/O for each mode</span></li>
      <li><span class="num">4</span><span>The replay I/O, which does nothing on purpose</span></li>
      <li><span class="num">5</span><span>Simulation or replay: which one to use</span></li>
    </ul></div>''',
        "speak": "Here is the plan. The promise of replay. The three modes, real, simulation and replay. How the code chooses the mode, and the I O for each one. The replay I O, which does nothing on purpose. And when to use simulation instead of replay.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Text Only, Checked Against Source</h2><ul>
      <li><span class="num">1</span><span>Advantage kit is text only in this course</span></li>
      <li><span class="num">2</span><span>Its library needs W P I lib's native files, so the code checker cannot run it</span></li>
      <li><span class="num">3</span><span>Checked against the source, the 2027 version</span></li>
      <li><span class="num">4</span><span>The worked examples use plain-Java stand-ins for the logging classes</span></li>
    </ul></div>''',
        "speak": "Advantage kit is text only in this course. Its library needs W P I lib's native files, so the course's code checker cannot run it. Everything here is checked against the advantage kit source, and each lesson ends with a try it yourself for your own laptop. The worked examples use small plain Java stand-ins, so the idea itself can run.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Promise</h2><ul>
      <li><span class="num">1</span><span>Add logging after the fact: rerun the logged inputs with a new recordOutput line</span></li>
      <li><span class="num">2</span><span>Try code changes on real data: see what a new version would have decided</span></li>
      <li><span class="num">3</span><span>Never fail to reproduce: a bug from one match is now a file you can run again and again</span></li>
    </ul></div>''',
        "speak": "Most logging tools save a few chosen numbers. Advantage kit saves everything that flows in. That gives you three things. You can add logging after the fact, by running the old inputs through code with a new record output line. You can try code changes on real data. And a bug that happened once, in a match, becomes a file you can run as many times as you like.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Pure Function of Its Inputs</h2><ul>
      <li><span class="num">1</span><span>If the code is a pure function of its inputs, the same inputs give the same outputs</span></li>
      <li><span class="num">2</span><span>So replaying the inputs through the same code must give the same outputs</span></li>
      <li><span class="num">3</span><span>That is the promise of replay</span></li>
      <li><span class="num">4</span><span>It is a promise about the code, not about AdvantageKit</span></li>
      <li><span class="num">5</span><span>AdvantageKit records and feeds back the inputs; your job is to let nothing else in (Lesson 48.3)</span></li>
    </ul></div>''',
        "speak": "All three rest on one idea. If the robot code is a pure function of its inputs, the same inputs always give the same outputs, so replaying them through the same code must too. That is the promise of replay. It is a promise about your code, not about advantage kit. Advantage kit records the inputs and feeds them back. Your job, in lesson forty-eight point three, is to make sure nothing else flows in.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Honest Limits</h2><ul>
      <li><span class="num">1</span><span>Replay shows what the code computes from the logged inputs</span></li>
      <li><span class="num">2</span><span>It does not simulate the robot's reaction, because the inputs are fixed</span></li>
      <li><span class="num">3</span><span>It only works for code that is deterministic</span></li>
      <li><span class="num">4</span><span>Lesson 48.4 comes back to both</span></li>
    </ul></div>''',
        "speak": "There are two honest limits. Replay shows what the code computes from the logged inputs, but it does not simulate how the robot would react, because the inputs are fixed. And it only works for deterministic code. The be deterministic rule in lesson forty-three point four's golden rules is exactly the condition under which the promise holds. Lesson forty-eight point four comes back to both limits.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Real and Simulation</h2><ul>
      <li><span class="num">1</span><span>Real: runs on the robot; inputs come from the hardware, read by the real I/O (ElevatorIOSparkMax)</span></li>
      <li><span class="num">2</span><span>Simulation: runs on a laptop; inputs come from a physics model in the simulation I/O (ElevatorIOSim)</span></li>
      <li><span class="num">3</span><span>Both write the inputs into the log, and the robot or the model reacts to outputs</span></li>
      <li><span class="num">4</span><span>Real runs at 20 ms per loop; simulation runs in real time</span></li>
    </ul></div>''',
        "speak": "The three modes differ in where inputs come from and where outputs go. In real mode the code runs on the robot, the inputs come from the hardware through the real I O, and it writes a log. In simulation, the code runs on a laptop and the inputs come from a physics model in the simulation I O. In both, the robot or the model reacts to the outputs, in real time.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Replay</h2><ul>
      <li><span class="num">1</span><span>Runs on a laptop</span></li>
      <li><span class="num">2</span><span>Inputs come from the log file</span></li>
      <li><span class="num">3</span><span>The I/O class is a do-nothing replay I/O</span></li>
      <li><span class="num">4</span><span>processInputs overwrites the inputs with the logged ones</span></li>
      <li><span class="num">5</span><span>Log receivers write a new log with the replayed outputs</span></li>
      <li><span class="num">6</span><span>The robot does not react: the inputs come from the old match</span></li>
      <li><span class="num">7</span><span>As fast as the computer can go</span></li>
    </ul></div>''',
        "speak": "Replay also runs on a laptop, but the inputs come from the log file. The I O class is a do nothing replay I O. A new log is written, holding the replayed outputs. The robot does not react to outputs, because the inputs come from the old match. And it runs as fast as the computer can go, instead of twenty milliseconds per loop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Switch: processInputs</h2><ul>
      <li><span class="num">1</span><span>Lesson 47.2: the IO fills the inputs, then Logger.processInputs records them</span></li>
      <li><span class="num">2</span><span>In replay the first step does nothing</span></li>
      <li><span class="num">3</span><span>The second step turns around: it copies the logged values back into the inputs object</span></li>
      <li><span class="num">4</span><span>The generated fromLog method does the copying</span></li>
      <li><span class="num">5</span><span>Everything after that line reads the same numbers it read at the match</span></li>
    </ul></div>''',
        "speak": "The whole mechanism is one row of the table, what process inputs does. In real and simulation, the I O fills the inputs object and process inputs records it. In replay, the first step does nothing, and the second turns around. It copies the logged values back into the inputs object, using the generated from log method. Everything after that line reads the same numbers it read at the match.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Logic Above the I/O Does Not Change</h2><ul>
      <li><span class="num">1</span><span>It cannot tell whether inputs came from a SPARK MAX, a simulated carriage or a file</span></li>
      <li><span class="num">2</span><span>This is why Chapter 43 separated the I/O from the logic</span></li>
      <li><span class="num">3</span><span>The course built that structure before introducing AdvantageKit</span></li>
    </ul></div>''',
        "speak": "The logic above the I O does not change at all. It cannot tell whether its inputs came from a spark max, a simulated carriage, or a file. That is the reason chapter forty-three separated the I O from the logic, and why the course built that structure before introducing advantage kit.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Choosing the Mode</div>
    <pre class="code"><code>import org.wpilib.framework.RobotBase;

public final class Constants
{
    private Constants()
    {
    }

    public enum Mode
    {
        REAL, SIM, REPLAY
    }

    // The one value to edit on a laptop: SIM for a physics simulation, REPLAY for a log
    public static final Mode SIM_MODE = Mode.SIM;

    // On the robot this is always REAL, whatever SIM_MODE says
    public static final Mode CURRENT_MODE = RobotBase.isReal() ? Mode.REAL : SIM_MODE;
}</code></pre>''',
        "speak": "Lesson forty-three point four chose between two implementations with is real. Replay needs a third choice. Advantage kit's templates keep the mode in a small constants class. A mode enum has three values, real, sim and replay. Sim mode is the one value to edit on a laptop, sim for a physics simulation, replay for a log. Current mode is real on the robot, otherwise it is sim mode.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Safety</h2><ul>
      <li><span class="num">1</span><span>On a real robot, RobotBase.isReal() is true, so CURRENT_MODE is REAL</span></li>
      <li><span class="num">2</span><span>SIM_MODE is never consulted on the robot</span></li>
      <li><span class="num">3</span><span>Logger.setReplaySource only does anything in simulation (AdvantageKit's source)</span></li>
      <li><span class="num">4</span><span>So even a wrong mode could not make a robot replay a log</span></li>
      <li><span class="num">5</span><span>Replay is a laptop-only activity; the robot is always in real mode</span></li>
    </ul></div>''',
        "speak": "The last line is the safety. On a real robot, is real is true, so current mode is real and the sim mode line is never consulted. Advantage kit adds a second lock: set replay source only does anything when the program is running in simulation. So even a wrong mode could not make a robot replay a log. Replay is a laptop only activity.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Choosing the I/O for Each Mode</div>
    <pre class="code"><code>public class Robot extends LoggedOpModeRobot
{
    final Elevator elevator;

    public Robot()
    {
        // ... Lesson 47.4: metadata, data receivers and the replay source (Lesson 48.2),
        // then Logger.start()

        switch (Constants.CURRENT_MODE)
        {
            case REAL:
                elevator = new Elevator(new ElevatorIOSparkMax(), kP, kG);
                break;
            case SIM:
                elevator = new Elevator(new ElevatorIOSim(), kP, kG);
                break;
            default:
                elevator = new Elevator(new ElevatorIOReplay(), kP, kG);
                break;
        }
    }
}</code></pre>''',
        "speak": "The mode is read in one place, Robot, which already decides which I O to build. The only change is a third case. Real builds the spark max I O, sim builds the simulation I O, and the default case, replay, builds the replay I O. The elevator's own code is unchanged. Robot extends logged op mode robot, advantage kit's version of W P I lib's op mode robot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Notes on the Robot Class</h2><ul>
      <li><span class="num">1</span><span>kP and kG are the TunableNumbers that Lesson 47.4's Robot creates just above (a TunableNumber is a DoubleSupplier)</span></li>
      <li><span class="num">2</span><span>The REPLAY case never constructs ElevatorIOSparkMax</span></li>
      <li><span class="num">3</span><span>Constructing the real I/O would call REVLib's native code, which does not exist on a laptop</span></li>
      <li><span class="num">4</span><span>Subsystems are built after Logger.start(); Lesson 48.3 explains why</span></li>
    </ul></div>''',
        "speak": "K P and K G are the tunable numbers that lesson forty-seven point four's Robot creates just above this choice. Notice that the replay case never constructs the spark max I O. Constructing the real I O would call rev lib's native code, which does not exist on a laptop. The hardware I O is never built in replay. And subsystems are built after logger start. Lesson forty-eight point three explains why.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Replay I/O, in Full</div>
    <pre class="code"><code>public class ElevatorIOReplay implements ElevatorIO
{
    @Override
    public void updateInputs(ElevatorIOInputs inputs)
    {
        // Nothing to do: Logger.processInputs fills the inputs from the log
    }

    @Override
    public void setVoltage(double volts)
    {
        // Nothing to do: there is no motor
    }

    @Override
    public void zeroPosition()
    {
        // Nothing to do: there is no encoder
    }
}</code></pre>''',
        "speak": "Here is the third implementation, in full. Update inputs does nothing, because process inputs fills the inputs from the log. Set voltage does nothing, because there is no motor. Zero position does nothing, because there is no encoder. Every method has a comment saying what fills in for it, or why it is empty.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Empty, and Not Zeroed?</h2><ul>
      <li><span class="num">1</span><span>processInputs is about to overwrite the fields with the logged values</span></li>
      <li><span class="num">2</span><span>The generated fromLog uses the current field value as the default when the log lacks a field (Lesson 48.3)</span></li>
      <li><span class="num">3</span><span>An I/O that writes something first can change the result</span></li>
      <li><span class="num">4</span><span>An empty I/O leaves the inputs exactly as the inputs class defined them</span></li>
    </ul></div>''',
        "speak": "Why empty, and why not reset the inputs to zero to be safe? Because process inputs is about to overwrite the fields with the logged values, and an I O that writes something first only creates a chance of a mistake. The generated from log method also uses whatever is in the field as the default when the log lacks that field. So an I O that writes something can even change the result.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Note on Style</h2><ul>
      <li><span class="num">1</span><span>AdvantageKit's templates give interface methods empty default bodies and build the do-nothing I/O as new ElevatorIO() {}</span></li>
      <li><span class="num">2</span><span>That is the shortcut Lesson 43.4 warned about</span></li>
      <li><span class="num">3</span><span>This course keeps the interface methods abstract and writes a named replay class</span></li>
      <li><span class="num">4</span><span>The compiler still tells you when a new I/O method needs a replay version</span></li>
    </ul></div>''',
        "speak": "A note on style. Advantage kit's own templates give every interface method an empty default body, and build the do nothing I O with an anonymous class. That is the shortcut lesson forty-three point four warned about, a method added to the interface and silently ignored. This course keeps the methods abstract and writes a named replay class, so the compiler still tells you when a new I O method needs a replay version.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Simulation or Replay?</h2><ul>
      <li><span class="num">1</span><span>New code, does it behave sensibly? Simulation: the model responds to your voltages</span></li>
      <li><span class="num">2</span><span>Something odd at the match, what did the code see and decide? Replay: the exact inputs</span></li>
      <li><span class="num">3</span><span>A value you forgot to log? Replay</span></li>
      <li><span class="num">4</span><span>A changed gain, does the elevator reach its goal? Simulation or the robot: the position must respond</span></li>
    </ul></div>''',
        "speak": "The simulator can run in either laptop mode, and they answer different questions. Wrote new code and want to know whether it behaves sensibly? Use simulation, because the model responds to your voltages. Something odd happened at the match? Use replay, which has the exact inputs. Forgot to log a value? Replay. Changed a gain and want to know whether the elevator reaches its goal? Simulation or the robot, because the position has to respond.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Checking RobotBase.isReal() or the mode inside a subsystem: the mode is chosen once, in Robot</span></li>
      <li><span class="num">2</span><span>Building the real I/O in replay: it needs the robot's native files</span></li>
      <li><span class="num">3</span><span>Giving the replay I/O helpful behavior: resetting inputs or faking readings changes what the subsystem sees</span></li>
      <li><span class="num">4</span><span>Treating replay as a simulation</span></li>
    </ul></div>''',
        "speak": "Common pitfalls. Checking the mode inside a subsystem: the mode is chosen once, in Robot, and a subsystem that asks can behave differently in replay than at the match. Building the real I O in replay, which needs the robot's native files. Giving the replay I O helpful behavior, which changes what the subsystem sees. And treating replay as a simulation: the position you see is the position in the log.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Expecting replay on the robot: the mode is always REAL</span></li>
      <li><span class="num">2</span><span>Committing SIM_MODE = Mode.REPLAY: it is a local setting; change it back before you commit</span></li>
      <li><span class="num">3</span><span>Mixing up the two uses of log: the real run writes a log, and replay reads one and writes a second log of replayed outputs</span></li>
    </ul></div>''',
        "speak": "Three more. Expecting replay on the robot: there, the mode is always real. Committing sim mode set to replay. It is a local setting for one debugging session, and a teammate who pulls it will find their simulation asking for a log file, so change it back before you commit. And mixing up the two uses of log. Replay reads one log and writes a second, holding the replayed outputs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways (1)</h2><ul>
      <li><span class="num">1</span><span>Because every input was logged, the same code on the same inputs gives the same outputs; this depends on deterministic code</span></li>
      <li><span class="num">2</span><span>Real: hardware I/O, writes a log. Simulation: a physics I/O, the model reacts. Replay: an empty I/O, inputs from the log</span></li>
      <li><span class="num">3</span><span>Logger.processInputs is the switch: record in real and simulation, copy back with fromLog in replay</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Because every input was logged, the same code on the same inputs gives the same outputs, so you can add logging after the fact and test changes on real data, if the code is deterministic. The three modes are real, with hardware I O, simulation, with a physics I O, and replay, with an empty I O. And process inputs is the switch, recording in real and simulation, copying back in replay.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways (2)</h2><ul>
      <li><span class="num">1</span><span>CURRENT_MODE is REAL on the robot; on a laptop it is SIM_MODE</span></li>
      <li><span class="num">2</span><span>Robot picks the I/O for the mode in one place; the subsystem's code is unchanged</span></li>
      <li><span class="num">3</span><span>Use simulation to see how new code behaves; use replay to learn what the code saw and decided at a past match</span></li>
    </ul></div>''',
        "speak": "Current mode is real on the robot, and on a laptop it is sim mode, which you set to sim or replay. Robot picks the I O for the mode in one place. In replay it builds the do nothing replay I O, and never the hardware one. The subsystem's own code is unchanged. Use simulation to see how new code behaves, and replay to find out what the code saw and decided at a past match.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add the Mode enum, SIM_MODE and CURRENT_MODE to Constants</span></li>
      <li><span class="num">2</span><span>Create ElevatorIOReplay.java</span></li>
      <li><span class="num">3</span><span>Replace the IO choice in Robot with the switch; print the mode first</span></li>
      <li><span class="num">4</span><span>Simulate: you should see Mode: SIM and unchanged behavior</span></li>
      <li><span class="num">5</span><span>Try SIM_MODE = REPLAY: inputs stay at defaults, which Lesson 48.2 solves</span></li>
      <li><span class="num">6</span><span>Put everything back with git restore</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Add the mode enum and the two constants, create the replay I O, and put the switch in Robot with a line that prints the mode. Run the simulation and you should see mode sim, with nothing changed. Then try replay mode. The inputs stay at their defaults, which is what the replay source in lesson forty-eight point two solves. Do not commit these changes.",
    },
]
