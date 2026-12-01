BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 43 &middot; Subsystems I</div>
      <h1>Adding a New Subsystem and Choosing the Right IO</h1>
      <p class="scr-sub">The finished subsystem, the step-by-step recipe and the golden rules.</p>
    </div>''',
        "speak": "You now have every piece of the elevator except the subsystem's own behavior and the line that chooses an implementation. Lesson forty-three point four writes both, lists the steps to follow whenever the team adds a new mechanism, and closes with the rules that keep the I O layer working as the robot grows.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The finished subsystem</span></li>
      <li><span class="num">2</span><span>Choosing the implementation</span></li>
      <li><span class="num">3</span><span>Adding a new subsystem, step by step</span></li>
      <li><span class="num">4</span><span>The IO-layer golden rules</span></li>
    </ul></div>''',
        "speak": "Here is the plan. The finished subsystem. Choosing the implementation in Robot. The eight steps for adding a new subsystem. And the I O layer golden rules.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Finished Subsystem: Setup</div>
    <pre class="code"><code>public class Elevator implements Mechanism
{
    private static final double MIN_METERS = 0.0;
    private static final double MAX_METERS = 1.2;
    private static final double TOLERANCE_METERS = 0.02;
    private static final double KP_VOLTS_PER_METER = 24.0;
    private static final double MAX_VOLTS = 12.0;

    private final ElevatorIO io;
    private final ElevatorInputs inputs = new ElevatorInputs();

    public Elevator(ElevatorIO io)
    {
        this.io = io;
        Scheduler.getDefault().addPeriodic(() -&gt; io.updateInputs(inputs));
        setDefaultCommand(stopCommand());
    }

    public double getPositionMeters()
    {
        return inputs.positionMeters;
    }

    // The only place the subsystem sends a voltage to the IO, so every limit lives here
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
    }</code></pre>''',
        "speak": "Here is the complete elevator. Notice what it knows: meters, volts and limits. It does not know that a spark max exists. The constants set the travel, tolerance, a simple gain and a twelve volt maximum. The constructor registers the refresh side job and sets the default command to stop. Get position reads the cached inputs. And one private set voltage method is the only place the subsystem sends a voltage to the I O, so every limit lives there.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Finished Subsystem: Commands</div>
    <pre class="code"><code>
    public Command stopCommand()
    {
        return runRepeatedly(() -&gt; setVoltage(0.0))
            .withPriority(Command.LOWEST_PRIORITY)
            .named("Stop Elevator");
    }

    public Command moveToCommand(double goalMeters)
    {
        double goal = Math.max(MIN_METERS, Math.min(MAX_METERS, goalMeters));

        return run(coroutine -&gt; {
            while (Math.abs(goal - inputs.positionMeters) &gt; TOLERANCE_METERS)
            {
                setVoltage(KP_VOLTS_PER_METER * (goal - inputs.positionMeters));
                coroutine.yield();
            }
            setVoltage(0.0);
        }).whenCanceled(() -&gt; setVoltage(0.0)).named("Move Elevator To " + goal + " m");
    }

    public Command zeroCommand()
    {
        return run(coroutine -&gt; io.zeroPosition()).named("Zero Elevator");
    }
}</code></pre>''',
        "speak": "Now the commands. Stop command runs set voltage zero repeatedly, at lowest priority. Move to command limits the goal to the travel, then loops: while the position is outside the tolerance, send a voltage proportional to the distance left and yield. When it arrives, or is canceled, it sends zero volts. And zero command is a one shot that calls zero position on the I O.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Details Worth a Second Look</h2><ul>
      <li><span class="num">1</span><span>Hardware stays private: io and setVoltage are private; the rest of the robot asks for commands</span></li>
      <li><span class="num">2</span><span>One private door to the IO: limit to 12 V, zero when not connected, no push past top or bottom</span></li>
      <li><span class="num">3</span><span>Commands read inputs: the cached snapshot, fresh because the side job ran first</span></li>
      <li><span class="num">4</span><span>The default command stops the elevator (Lesson 25.3)</span></li>
    </ul></div>''',
        "speak": "Some details are worth a second look. Hardware stays private, so the rest of the robot can only ask for commands. There is one private door to the I O, so the safety rules are written once and a new command cannot forget them: limit to twelve volts, zero when not connected, and no pushing past the top or bottom. Commands read the cached inputs, which are fresh because the side job ran first. And the default command stops the elevator.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Details</h2><ul>
      <li><span class="num">1</span><span>A real elevator also needs to hold against gravity; this version relies on brake mode and a simulation with no gravity</span></li>
      <li><span class="num">2</span><span>zeroCommand is a one-shot (Lesson 37.1); it still requires the elevator, so scheduling it replaces a running move</span></li>
      <li><span class="num">3</span><span>The control is the simplest possible: voltage proportional to distance left</span></li>
      <li><span class="num">4</span><span>Later chapters improve it without changing the structure</span></li>
    </ul></div>''',
        "speak": "A real elevator also needs a way to hold against gravity. This simple version works only because of brake mode and a simulated elevator with no gravity. Holding is a control problem that later chapters solve, and the structure would not change. Zero command is a one shot, fine for an instant job, but it still requires the elevator, so scheduling it replaces a running move. And the control is the simplest possible: a voltage proportional to the distance left.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Choosing the Implementation</div>
    <pre class="code"><code>public class Robot extends OpModeRobot
{
    final Elevator elevator;

    public Robot()
    {
        if (RobotBase.isReal())
        {
            elevator = new Elevator(new ElevatorIOSparkMax());
        }
        else
        {
            elevator = new Elevator(new ElevatorIOSim());
        }
    }

    @Override
    public void robotPeriodic()
    {
        Scheduler.getDefault().run();
    }
}</code></pre>''',
        "speak": "Which I O the subsystem receives is decided in one place: where Robot creates it, once, at startup. Robot base is real is true only on the robot. On the robot, the spark max class is constructed. On a laptop in simulation, the else branch runs, and the rev class is never even constructed, so no vendor code runs where it cannot work. Robot periodic runs the scheduler.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Robot Is the One Place</h2><ul>
      <li><span class="num">1</span><span>A test chooses a third implementation: new Elevator(new FakeElevatorIO()), with no Robot involved</span></li>
      <li><span class="num">2</span><span>Robot is the only class that mentions all three implementations</span></li>
      <li><span class="num">3</span><span>That is why a swap (Lesson 43.3) is a one-line edit</span></li>
    </ul></div>''',
        "speak": "A test chooses a third implementation, a new elevator with a fake elevator I O, with no Robot involved at all. Notice that Robot is the only class that mentions all three implementations. It is the one place where the choice is made, which is why a vendor swap is a one line edit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Adding a New Subsystem: Steps 1 to 4</h2><ul>
      <li><span class="num">1</span><span>1. List what the hardware tells you and what you can tell it; standard units</span></li>
      <li><span class="num">2</span><span>2. Write the inputs class: one public field per reading, a unit in each name, and connected</span></li>
      <li><span class="num">3</span><span>3. Write the IO interface: updateInputs plus one method per output</span></li>
      <li><span class="num">4</span><span>4. Write the simulation IO next, before the real one</span></li>
    </ul></div>''',
        "speak": "When the team adds a mechanism, say a climber or a shooter, follow the same order. One: list what the hardware tells you and what you can tell it, and choose standard units for every number. Two: write the inputs class, one public field per reading, a unit in each name, and connected. Three: write the I O interface, update inputs plus one method per output. Four: write the simulation next, before the real one, so you can build and run the logic while the mechanism is still being built.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Adding a New Subsystem: Steps 5 to 8</h2><ul>
      <li><span class="num">1</span><span>5. Write the subsystem: private hardware, one private door to the IO, public methods that return commands</span></li>
      <li><span class="num">2</span><span>6. Write a fake IO and check the logic: limits, not connected, goal reached</span></li>
      <li><span class="num">3</span><span>7. Write the real IO last, once wiring and CAN ID exist; use the Lesson 41.6 bring-up checklist</span></li>
      <li><span class="num">4</span><span>8. Wire it in Robot with the real or simulation implementation</span></li>
    </ul></div>''',
        "speak": "Five: write the subsystem, with private hardware access, one private door to the I O, and public methods that return commands. Six: write a fake I O and check the logic: the limits, the not connected case, the goal reached case. Seven: write the real I O last, once the wiring and can I D exist, and check it on the robot with lesson forty-one point six's bring up checklist: direction, I Ds and encoders first, closed loop later. Eight: wire it in Robot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why the Order Matters</h2><ul>
      <li><span class="num">1</span><span>Steps 1 to 6 need no robot</span></li>
      <li><span class="num">2</span><span>Hardware problems (Lesson 41) can only appear at step 7</span></li>
      <li><span class="num">3</span><span>By then the logic is tested, so a misbehaving elevator is a wiring or configuration problem, not a code problem</span></li>
    </ul></div>''',
        "speak": "The order matters. Steps one to six need no robot. Hardware problems from chapter forty-one can only appear at step seven, and by then the logic is already tested, so a misbehaving elevator is a wiring or configuration problem, not a code problem.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The IO-Layer Golden Rules: 1 to 4</h2><ul>
      <li><span class="num">1</span><span>Everything from hardware goes through the inputs (else values differ between real, sim and fake, and tests cannot see them)</span></li>
      <li><span class="num">2</span><span>No logic in the IO (else each implementation grows its own copy and they drift)</span></li>
      <li><span class="num">3</span><span>Standard units at the interface (else rotations-versus-meters mix-ups)</span></li>
      <li><span class="num">4</span><span>The subsystem depends only on the interface: no vendor import, no instanceof on the IO</span></li>
    </ul></div>''',
        "speak": "Seven golden rules. One: everything from hardware goes through the inputs, or a value read directly differs between real, sim and fake. Two: no logic in the I O, or each implementation grows its own copy. Three: standard units at the interface, or you get a rotations versus meters mix up. Four: the subsystem depends only on the interface, with no vendor import and no instance of checks, so a swap needs no edits in the logic.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The IO-Layer Golden Rules: 5 to 7</h2><ul>
      <li><span class="num">1</span><span>Be deterministic: no clock or random numbers; time comes from the loop (else flaky tests, replays that do not match)</span></li>
      <li><span class="num">2</span><span>Choose the implementation once, at construction, in Robot (else isReal checks scattered through the subsystem)</span></li>
      <li><span class="num">3</span><span>Keep the real IO as small and dumb as possible: it is the one class you cannot test without the robot</span></li>
    </ul></div>''',
        "speak": "Five: be deterministic. The subsystem and the simulation read no clock and no random numbers, so time comes from the loop. Otherwise the same inputs give different results, tests are flaky, and a replay cannot match the real match. Six: choose the implementation once, at construction, in Robot, or you get is real checks scattered through the subsystem. Seven: keep the real I O as small and dumb as possible, because it is the one class you cannot test without the robot.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Skipping the fake IO because the simulation can test it</li>
      <li><span class="check">!</span>Writing the real IO first</li>
      <li><span class="check">!</span>Checking RobotBase.isReal() inside the subsystem</li>
      <li><span class="check">!</span>Skipping a limit because the real IO will handle it</li>
      <li><span class="check">!</span>Adding an interface method and forgetting one implementation, then adding a do-nothing default</li>
      <li><span class="check">!</span>Letting a command send a voltage to the IO directly</li>
    </ul></div>''',
        "speak": "Six pitfalls. Skipping the fake I O because the simulation can test it: only a fake can test the top limit, a disconnected sensor or a current spike on demand. Writing the real I O first. Checking is real inside the subsystem. Skipping a limit because the real I O will handle it: put limits in the single private voltage method. Forgetting one implementation, then adding a do nothing default, which makes the omission silent. And letting a command send a voltage directly, skipping the safety rules.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>The finished subsystem keeps hardware private, sends every voltage through one private method that applies limits, and exposes only commands and safe getters</li>
      <li><span class="check">&#10003;</span>It reads only the cached inputs</li>
      <li><span class="check">&#10003;</span>Robot chooses the implementation once with RobotBase.isReal(); a test passes a fake</li>
      <li><span class="check">&#10003;</span>To add a subsystem: standard-unit data, inputs class, IO interface, simulation, subsystem, fake-IO check, real IO last, wiring in Robot</li>
      <li><span class="check">&#10003;</span>Golden rules: through the inputs; no logic in the IO; standard units; depend on the interface; deterministic; choose once; real IO small</li>
    </ul></div>''',
        "speak": "To recap. The finished subsystem keeps its hardware private, sends every voltage through one private method that applies the limits, and exposes only commands and safe getters. It reads only the cached inputs. Robot chooses the implementation once: the real spark max class on the robot, the simulation on a laptop, and a fake in tests. To add a subsystem, work through the eight steps, with the real I O last. And remember the golden rules.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Replace Elevator.java with the full class; add imports Command, Mechanism and Scheduler from org.wpilib.command3</span></li>
      <li><span class="num">2</span><span>In Robot.java: final Elevator elevator; and the two lines below; add the RobotModeTriggers import</span></li>
      <li><span class="num">3</span><span>Keep the printing side job from 43.1</span></li>
      <li><span class="num">4</span><span>A command that requires a mechanism cannot start while disabled (Lesson 25.1), so bind the move to teleop</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist, using your project from lessons forty-three point one to forty-three point three. Do not commit these changes. Replace Elevator dot java with the full class, adding the imports for command, mechanism and scheduler. In Robot dot java, make elevator a field, and replace the three lines from lesson forty-three point three with two lines. A command that requires a mechanism cannot start while disabled, so this binds the move to teleop starting. Add the robot mode triggers import.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It: Robot Lines</div>
    <pre class="code"><code>elevator = new Elevator(new ElevatorIOSim());
RobotModeTriggers.teleop().onTrue(elevator.moveToCommand(0.5));</code></pre>''',
        "speak": "These are the two lines: make the elevator with the simulation, and move it to point five meters when teleop begins.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself: Run It</h2><ul>
      <li><span class="num">1</span><span>Simulate; the output stays at position 0.00 while disabled. Click Teleoperated: it climbs to about 0.49 and stays</span></li>
      <li><span class="num">2</span><span>moveToCommand(5.0): the goal is limited, so the position stops near 1.18, just short of the 1.2 m top</span></li>
      <li><span class="num">3</span><span>Click Disabled while moving: the command stops, as on a real robot</span></li>
      <li><span class="num">4</span><span>Undo with git restore (Lesson 30.4)</span></li>
    </ul></div>''',
        "speak": "Run Simulate Robot Code. The robot starts disabled, so the position stays at zero. In the Simulation GUI's Robot State window, click Teleoperated. The position climbs to about point four nine and stays there, inside the tolerance, and the default stop command takes over. Change the goal to five meters and the goal is limited, so the position stops near one point one eight, just short of the top. While it moves, click Disabled, and the command stops, as on a real robot. Then undo your changes.",
    },
]
