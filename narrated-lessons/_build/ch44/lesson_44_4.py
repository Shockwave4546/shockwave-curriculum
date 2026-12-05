BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 44 &middot; Subsystems II: Advanced</div>
      <h1>Wired for Simulation, Telemetry and the Design Workflow</h1>
      <p class="scr-sub">A richer simulation, numbers the subsystem reports, and the order to design a subsystem.</p>
    </div>''',
        "speak": "A closed-loop subsystem is hard to judge by watching it. Is it slow because the gain is small, or because the voltage is being limited? This lesson adds the two things that answer those questions: a more realistic simulation, and telemetry, numbers the subsystem sends out. It ends by putting every step of this chapter in the order you follow to design a new subsystem. The code is text only here, and you run it in the try it yourself section.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Two kinds of simulation implementation</span></li>
      <li><span class="num">2</span><span>Telemetry: what the subsystem reports</span></li>
      <li><span class="num">3</span><span>Logging a controller and a mechanism picture</span></li>
      <li><span class="num">4</span><span>The design workflow, in order</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Two kinds of simulation implementation. Telemetry, which is what the subsystem reports. Logging a controller and a picture of the mechanism. And the design workflow, in order.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Kinds of Simulation Implementation</h2><ul>
      <li><span class="num">1</span><span>Plain physics (Lessons 43.3 and 44.1): quick to write, runs anywhere, is what the exercises use, but its numbers are guesses</span></li>
      <li><span class="num">2</span><span>WPILib physics simulators model a motor, a gearbox and a load from real constants; for an elevator that is ElevatorSim in org.wpilib.simulation</span></li>
      <li><span class="num">3</span><span>Both implement the same ElevatorIO, so the subsystem does not notice</span></li>
    </ul></div>''',
        "speak": "Lesson forty-three point three wrote the simulation from a few lines of plain physics, and lesson forty-four point one gave it gravity. That is quick to write, runs anywhere, and is easy to understand, but its numbers are guesses. W P I lib also provides physics simulators that model a motor, a gearbox and a load from real constants. For an elevator, the class is elevator sim. An I O that uses it still implements the same elevator I O.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">ElevatorIOWpilibSim: Setup</div>
    <pre class="code"><code>import org.wpilib.math.system.DCMotor;
import org.wpilib.simulation.ElevatorSim;

public class ElevatorIOWpilibSim implements ElevatorIO
{
    private static final double LOOP_SECONDS = 0.02;

    // Example values for this chapter's elevator, not your team's real ones.
    // The gear ratio and drum radius match ElevatorIOSparkMax.
    private final ElevatorSim sim = new ElevatorSim(
        DCMotor.getNEO(1), 10.0, 4.0, 0.02, 0.0, 1.2, true, 0.0);

    private double appliedVolts = 0.0;
</code></pre>''',
        "speak": "Here is the I O that uses it. The elevator sim constructor takes the motor, one knee-oh. The gearing, ten meaning a ten to one reduction. The carriage mass, four kilograms. The drum radius, two centimeters. The lowest and highest height. Whether to simulate gravity. And the starting height. The values are examples, and the gear ratio and drum radius match the spark max I O.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">ElevatorIOWpilibSim: Methods</div>
    <pre class="code"><code>    @Override
    public void updateInputs(ElevatorInputs inputs)
    {
        sim.setInputVoltage(appliedVolts);
        sim.update(LOOP_SECONDS);

        inputs.connected = true;
        inputs.positionMeters = sim.getPosition();
        inputs.velocityMetersPerSecond = sim.getVelocity();
        inputs.appliedVolts = appliedVolts;
        inputs.currentAmps = sim.getCurrentDraw();
    }

    @Override
    public void setVoltage(double volts)
    {
        appliedVolts = volts;
    }

    @Override
    public void zeroPosition()
    {
        sim.setState(0.0, 0.0);
    }
}</code></pre>''',
        "speak": "Update inputs sets the input voltage and updates the model by one loop, exactly the shape of the plain simulation. It fills the inputs from the simulated position, velocity and current draw. Set voltage just remembers the voltage. Zero position resets the simulated state to zero. The subsystem does not notice any difference.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Numbers That a Simulation Hides</h2><ul>
      <li><span class="num">1</span><span>If the real IO says GEAR_RATIO = 10.0 and the simulation says 9.0, the simulated elevator is wrong in a way no log flags</span></li>
      <li><span class="num">2</span><span>Gains tuned in simulation would be wrong on the robot</span></li>
      <li><span class="num">3</span><span>Keep the numbers the real IO and the simulation share in one place (Lesson 45.3)</span></li>
      <li><span class="num">4</span><span>With realistic physics, kG works out to roughly 0.36 V, not 0.5: that is what tunable gains are for</span></li>
    </ul></div>''',
        "speak": "The numbers inside it are the sort of mistake a simulation hides. If the real I O says a gear ratio of ten and the simulation says nine, the simulated elevator is wrong in a way no log will flag, and gains tuned in simulation will be wrong on the robot. Keep shared numbers in one place. With realistic physics, K G works out to roughly point three six volts, not point five, which is what the tunable gains are for.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Telemetry: Where Does the Subsystem Call It?</h2><ul>
      <li><span class="num">1</span><span>Lesson 36.3: Telemetry.log(name, value) sends output under /Telemetry on NetworkTables, and only changes are sent</span></li>
      <li><span class="num">2</span><span>The scheduler documentation names logging as a good use of a side job, because logging only reads</span></li>
      <li><span class="num">3</span><span>A second side job, registered after the one that refreshes the inputs</span></li>
    </ul></div>''',
        "speak": "Lesson thirty-six point three introduced telemetry log. Output goes under the telemetry table on network tables, and only changes are sent. Where does the subsystem call it? The scheduler's documentation names logging as a good use of a side job, because logging only reads. So a second side job, registered after the one that refreshes the inputs, reports the elevator.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Two Side Jobs, in Order</div>
    <pre class="code"><code>Scheduler.getDefault().addPeriodic(() -&gt; io.updateInputs(inputs));
Scheduler.getDefault().addPeriodic(this::logTelemetry);</code></pre>''',
        "speak": "Here are the two side jobs. Side jobs run in the order they were added, so the refresh comes first and the telemetry second. That way the log shows this loop's inputs.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The logTelemetry Method</div>
    <pre class="code"><code>private void logTelemetry()
{
    Telemetry.log("Elevator/connected", inputs.connected);
    Telemetry.log("Elevator/positionMeters", inputs.positionMeters);
    Telemetry.log("Elevator/goalMeters", goalMeters);
    Telemetry.log("Elevator/atGoal", atGoal());
    Telemetry.log("Elevator/state", getState());
    Telemetry.log("Elevator/commandedVolts", commandedVolts);
    Telemetry.log("Elevator/appliedVolts", inputs.appliedVolts);
    Telemetry.log("Elevator/currentAmps", inputs.currentAmps);
}</code></pre>''',
        "speak": "The log telemetry method reports eight values: connected, position in meters, goal in meters, at goal, the state, commanded volts, applied volts and current in amps. Commanded volts is a new field. Add one line to the private send method, just before the I O call, so the log shows what the subsystem asked for, and applied volts shows what the motor controller actually did.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What to Notice in the List</h2><ul>
      <li><span class="num">1</span><span>Names read like a path with the unit last: Elevator/positionMeters can only mean meters; a shared prefix lets a dashboard group them (Lesson 36.4)</span></li>
      <li><span class="num">2</span><span>Goal and measurement are logged together: graphed on one axis they show overshoot, lag and sag</span></li>
      <li><span class="num">3</span><span>The state is an enum and arrives as text, through its toString</span></li>
      <li><span class="num">4</span><span>Nothing is changed by logging: the method only reads</span></li>
      <li><span class="num">5</span><span>It reports the loop's starting point: commandedVolts is the previous loop's voltage</span></li>
    </ul></div>''',
        "speak": "What to notice. Names read like a path with the unit last, and share a prefix so a dashboard groups them. Goal and measurement are logged together, so a graph shows overshoot, lag and sag at a glance. The state is an enum, and arrives as text. Nothing is changed by logging. And it reports the loop's starting point: the side job runs before this loop's commands, so commanded volts is the previous loop's voltage. When commanded and applied volts differ, there is a limit or a fault to find.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Logging the Controller Whole</div>
    <pre class="code"><code>Telemetry.log("Elevator/pid", feedback);</code></pre>''',
        "speak": "The P I D controller can also be logged whole. It reports its gains, setpoint, measurement and error, so a graph of the controller shows what it saw.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Picture of the Mechanism: Setup</div>
    <pre class="code"><code>private final Mechanism2d mechanism = new Mechanism2d(1.0, 1.5);
private final MechanismLigament2d carriage =
    mechanism.getRoot("Elevator", 0.5, 0.0).append(new MechanismLigament2d("Carriage", 0.0, 90.0));</code></pre>''',
        "speak": "For a picture of the mechanism, W P I lib's mechanism two D, which still exists in W P I lib twenty twenty-seven, can be logged the same way. It draws a line whose length you update with the elevator's height. Here is its setup: a mechanism, and one ligament called the carriage, rooted in the middle at the bottom.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Picture of the Mechanism: Updating It</div>
    <pre class="code"><code>carriage.setLength(inputs.positionMeters);
Telemetry.log("Elevator/mechanism", mechanism);</code></pre>''',
        "speak": "In the telemetry method, set the carriage's length to the elevator's position, then log the mechanism. You can read all of these in the simulation's network tables window. Chapter forty-nine covers Advantage Scope, which can graph them and draw the mechanism.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Design Workflow, Part 1</h2><ul>
      <li><span class="num">1</span><span>1: the list of what the hardware says and accepts, in standard units; check by reading it against the design</span></li>
      <li><span class="num">2</span><span>2: the inputs class and the IO interface; the compiler checks</span></li>
      <li><span class="num">3</span><span>3: the simulation IO, with gravity or load; run the robot program on a laptop</span></li>
      <li><span class="num">4</span><span>4: the subsystem's facts: goal, private voltage method with limits, atGoal, getState; check with a fake IO (Lesson 43.3)</span></li>
      <li><span class="num">5</span><span>5: the control, runControl, controllers, gains as DoubleSuppliers; check in simulation and with a fake IO that the limits still apply</span></li>
    </ul></div>''',
        "speak": "Lesson forty-three point four gave steps for adding a subsystem. Now the list is complete. Step one, the list of what the hardware says and accepts, in standard units. Step two, the inputs class and the I O interface. Step three, the simulation I O, with gravity or load. Step four, the subsystem's facts: goal, the private voltage method with its limits, at goal and get state, checked with a fake I O. Step five, the control, with gains as double suppliers, checked in simulation.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Design Workflow, Part 2</h2><ul>
      <li><span class="num">1</span><span>6: the commands, with a default command that holds; run them in simulation</span></li>
      <li><span class="num">2</span><span>7: the Telemetry side job and tunable gains with a TUNING_MODE switch; watch telemetry, change a gain</span></li>
      <li><span class="num">3</span><span>8: the real IO, last: the first step that needs hardware</span></li>
      <li><span class="num">4</span><span>9: bring-up on the robot (Lesson 41.6): direction, IDs and encoders first, then the closed loop, with tuning on</span></li>
    </ul></div>''',
        "speak": "Step six, the commands, with a default command that holds. Step seven, the telemetry side job and tunable gains, with a tuning mode switch. Step eight, the real I O, last. It is the first step that needs the hardware. Step nine, bring-up on the robot, as in lesson forty-one point six: direction, I Ds and encoders first, then the closed loop, with tuning on.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why the Telemetry Comes Before the Real IO</h2><ul>
      <li><span class="num">1</span><span>Steps 1 to 7 need no hardware at all</span></li>
      <li><span class="num">2</span><span>By step 8 the logic is checked, and the reports and tuning knobs already exist</span></li>
      <li><span class="num">3</span><span>When the real elevator misbehaves, the telemetry tells you which assumption was wrong</span></li>
    </ul></div>''',
        "speak": "Steps one to seven need no hardware at all. By step eight you have a subsystem whose logic is already checked, and whose reports and tuning knobs already exist. When the real elevator misbehaves, the telemetry tells you which assumption was wrong. That is why the telemetry is built before the real I O, not after.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Registering the telemetry side job before the inputs refresh: the log shows the previous loop's inputs</span></li>
      <li><span class="num">2</span><span>Logging with the same name in two places: the calls overwrite each other</span></li>
      <li><span class="num">3</span><span>Telemetry that changes state: the robot behaves differently when logging is on</span></li>
      <li><span class="num">4</span><span>A simulation and a real IO with different numbers</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Registering the telemetry side job before the inputs refresh, so the log shows the previous loop's inputs. Logging with the same name in two places, where the calls overwrite each other. Telemetry that changes state, so the robot behaves differently when logging is on. And a simulation and a real I O with different numbers, which nothing reports. Share the constants.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Tuning gains in simulation and trusting them on the robot: use simulation for logic and structure</span></li>
      <li><span class="num">2</span><span>Logging only the measurement: add the goal and the commanded voltage</span></li>
      <li><span class="num">3</span><span>Writing the real IO first: nothing can run, and the telemetry and gains to debug it do not exist yet</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Tuning gains in simulation and trusting them on the robot: a simulation has the numbers you gave it, not the real mass, friction or wiring. Logging only the measurement, without the goal and the commanded voltage beside it. And writing the real I O first, when nothing can run, and the telemetry and gains you would use to debug it do not exist yet.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A simulation IO can be plain physics or ElevatorSim; both implement the same ElevatorIO</span></li>
      <li><span class="num">2</span><span>Keep shared constants such as the gear ratio in one place, and do not trust simulated gains on the robot</span></li>
      <li><span class="num">3</span><span>Report from a side job registered after the inputs refresh; it only reads</span></li>
      <li><span class="num">4</span><span>Telemetry.log sends enums as text, understands PIDController and Mechanism2d, and sends only changes</span></li>
      <li><span class="num">5</span><span>Design order: hardware data, inputs and IO, simulation, facts and limits, control, commands, telemetry and tunables, real IO last, then bring-up</span></li>
    </ul></div>''',
        "speak": "Key takeaways. A simulation I O can be plain physics or elevator sim, and either implements the same interface. Keep shared constants in one place, and do not trust simulated gains on the robot. Report from a read-only side job registered after the inputs refresh. Telemetry log sends enums as text, understands the P I D controller and the mechanism picture, and sends only changes. And the design order, with the real I O last.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add the commandedVolts field, the line in send, logTelemetry and the second addPeriodic line</span></li>
      <li><span class="num">2</span><span>Simulate, click Teleoperated, find Telemetry, Elevator: positionMeters rises toward goalMeters, state goes MOVING to HOLDING</span></li>
      <li><span class="num">3</span><span>Compare commandedVolts with appliedVolts: they match in the plain simulation</span></li>
      <li><span class="num">4</span><span>Log the PID controller and look at its gains and error</span></li>
      <li><span class="num">5</span><span>Create ElevatorIOWpilibSim and use it in Robot; change kG in Tunables, near 0.36 should hold</span></li>
      <li><span class="num">6</span><span>Undo your changes with git restore</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist for your laptop. Add the commanded volts field and the telemetry method, then simulate and watch the elevator's values in the network tables window. Compare commanded and applied volts. Log the P I D controller. Then create the physics simulation I O and use it. It may sag or be slow, so change K G in the tunables, and watch a value near point three six hold the carriage. Undo your changes after.",
    },
]
