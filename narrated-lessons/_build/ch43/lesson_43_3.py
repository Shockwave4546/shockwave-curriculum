BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 43 &middot; Subsystems I</div>
      <h1>The Simulation Implementation and Vendor Independence</h1>
      <p class="scr-sub">A simulated elevator, a fake IO for tests, and a vendor swap.</p>
    </div>''',
        "speak": "Lesson forty-three point two wrote the real implementation. The same interface also needs implementations that run without a robot. This lesson writes two: a simulation I O that behaves like a real elevator, so you can run the whole robot program on a laptop, and a fake I O that you control completely, so you can test the subsystem's decisions. It then shows the payoff of the whole pattern: changing the motor controller without touching the subsystem.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Why simulation needs its own implementation</span></li>
      <li><span class="num">2</span><span>The simulation IO</span></li>
      <li><span class="num">3</span><span>The fake IO for tests</span></li>
      <li><span class="num">4</span><span>Swapping vendors</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Why simulation needs its own implementation. The simulation I O, with a few lines of physics. The fake I O for tests. And swapping vendors without touching the subsystem.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Simulation Needs Its Own Implementation</h2><ul>
      <li><span class="num">1</span><span>In desktop simulation nothing real is connected: no SPARK, no CAN bus, no elevator</span></li>
      <li><span class="num">2</span><span>The subsystem still calls updateInputs and setVoltage and expects sensible answers</span></li>
      <li><span class="num">3</span><span>If the sim behaves like the mechanism, commands and autonomous routines can be developed before it is built</span></li>
    </ul></div>''',
        "speak": "When your program runs in desktop simulation, nothing real is connected: no spark, no can bus, no elevator. The subsystem still calls update inputs and set voltage and expects answers that make sense. A simulation I O supplies them: it accepts the voltage, calculates what a motor would do with it over one loop, and reports that as inputs. If it behaves like the real mechanism, the whole robot program can be developed and checked before the mechanism is even built.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Simulation IO: Setup</div>
    <pre class="code"><code>public class ElevatorIOSim implements ElevatorIO
{
    private static final double LOOP_SECONDS = 0.02;
    private static final double FREE_SPEED_METERS_PER_SECOND = 1.0;
    private static final double TIME_CONSTANT_SECONDS = 0.1;
    private static final double TRAVEL_METERS = 1.2;
    private static final double AMPS_PER_VOLT_DIFFERENCE = 3.0;

    private double positionMeters = 0.0;
    private double velocityMetersPerSecond = 0.0;
    private double appliedVolts = 0.0;

    @Override
    public void updateInputs(ElevatorInputs inputs)
    {
        double targetSpeed = appliedVolts / 12.0 * FREE_SPEED_METERS_PER_SECOND;
        velocityMetersPerSecond += (targetSpeed - velocityMetersPerSecond) * (LOOP_SECONDS / TIME_CONSTANT_SECONDS);
        positionMeters += velocityMetersPerSecond * LOOP_SECONDS;

        if (positionMeters &lt; 0.0)
        {
            positionMeters = 0.0;
            velocityMetersPerSecond = 0.0;
        }
        if (positionMeters &gt; TRAVEL_METERS)
        {
            positionMeters = TRAVEL_METERS;
            velocityMetersPerSecond = 0.0;
        }
</code></pre>''',
        "speak": "It needs very little physics. A motor with a load does not jump to a new speed: it speeds up toward the speed the voltage asks for. That lag is a first order response, one line of code, and the position is the sum of the speeds. First the constants: the loop is twenty milliseconds, the free speed, a time constant, the travel of one point two meters. Then update inputs computes the target speed, moves the velocity toward it, and adds to the position. Then the hard stops.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Simulation IO: Outputs</div>
    <pre class="code"><code>        double backEmfVolts = velocityMetersPerSecond / FREE_SPEED_METERS_PER_SECOND * 12.0;

        inputs.connected = true;
        inputs.positionMeters = positionMeters;
        inputs.velocityMetersPerSecond = velocityMetersPerSecond;
        inputs.appliedVolts = appliedVolts;
        inputs.currentAmps = Math.abs(appliedVolts - backEmfVolts) * AMPS_PER_VOLT_DIFFERENCE;
    }

    @Override
    public void setVoltage(double volts)
    {
        appliedVolts = volts;
    }

    @Override
    public void zeroPosition()
    {
        positionMeters = 0.0;
    }
}</code></pre>''',
        "speak": "Next the back voltage, which is how real motors behave: current is highest when the voltage is far from the motor's own. Then the inputs are filled in, with connected always true. Set voltage only remembers the voltage. Zero position resets the position. Notice that the motion all happens in update inputs, one loop at a time.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Simulation as a Recipe</h2><ul>
      <li><span class="num">1</span><span>setVoltage only remembers: motion happens in updateInputs, as a real motor keeps moving between calls</span></li>
      <li><span class="num">2</span><span>Each call advances exactly one loop (0.02 s) and never reads a clock: deterministic</span></li>
      <li><span class="num">3</span><span>Hard stops are part of the model: otherwise a bug sends the elevator to 500 meters</span></li>
      <li><span class="num">4</span><span>The numbers are made up: tune them until it feels like the real mechanism</span></li>
    </ul></div>''',
        "speak": "Read it as a recipe for any simulated mechanism. Set voltage only remembers. Each call advances exactly one loop, and never reads a clock, which keeps it deterministic: the same voltages always produce the same positions, which is what a test needs. The hard stops are part of the model. Without them, a bug that drives the elevator forever would send it to position five hundred meters. And the numbers are made up: tune them until the simulation feels like the real mechanism.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">WPILib Sim Classes</h2><ul>
      <li><span class="num">1</span><span>WPILib ships DCMotorSim and ElevatorSim in org.wpilib.simulation</span></li>
      <li><span class="num">2</span><span>You call their update(0.02) from updateInputs and read position and velocity</span></li>
      <li><span class="num">3</span><span>Better in a real project</span></li>
      <li><span class="num">4</span><span>They need a math library the course code checker does not have, so this chapter writes its own physics</span></li>
    </ul></div>''',
        "speak": "W P I lib also ships D C motor sim and elevator sim, in org dot wpilib dot simulation, which model a real motor from its published constants. You would call their update method from update inputs and read their position and velocity. They are the better choice in a real project, but they need a math library that the course's code checker does not have, so this chapter writes its own few lines of physics. The idea is the same.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Fake IO for Tests</div>
    <pre class="code"><code>public class FakeElevatorIO implements ElevatorIO
{
    public final ElevatorInputs scripted = new ElevatorInputs();
    public double lastVoltage = 0.0;
    public int zeroCount = 0;

    public FakeElevatorIO()
    {
        scripted.connected = true;
    }

    @Override
    public void updateInputs(ElevatorInputs inputs)
    {
        inputs.connected = scripted.connected;
        inputs.positionMeters = scripted.positionMeters;
        inputs.velocityMetersPerSecond = scripted.velocityMetersPerSecond;
        inputs.appliedVolts = scripted.appliedVolts;
        inputs.currentAmps = scripted.currentAmps;
    }

    @Override
    public void setVoltage(double volts)
    {
        lastVoltage = volts;
    }

    @Override
    public void zeroPosition()
    {
        zeroCount++;
    }
}</code></pre>''',
        "speak": "A simulation is realistic, which makes it a poor tool for tests: to put the elevator at its top limit, you would have to drive it there and wait. A fake I O has no behavior of its own. The test writes the scripted inputs, and the fake copies them out and records what the subsystem sent: the last voltage, and how many times zero position was called. The constructor sets connected to true.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Using a Fake IO</h2><ul>
      <li><span class="num">1</span><span>A test sets scripted.positionMeters = 1.2, lets the subsystem run one loop, then checks lastVoltage</span></li>
      <li><span class="num">2</span><span>The technique from Lesson 32.4</span></li>
      <li><span class="num">3</span><span>It can create situations no simulation would: connected = false, a current spike</span></li>
      <li><span class="num">4</span><span>See how the subsystem reacts to a failure without breaking a real elevator</span></li>
    </ul></div>''',
        "speak": "A test sets scripted position meters to one point two, lets the subsystem run one loop, and then checks the last voltage. This is the technique from lesson thirty-two point four. A fake can also create situations no simulation would, such as connected false or a current spike, so you can see how the subsystem reacts to a failure without breaking a real elevator.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Real, Simulation and Fake</h2><ul>
      <li><span class="num">1</span><span>Real IO: the hardware produces the inputs; used on the robot; needs a vendor library; realistic</span></li>
      <li><span class="num">2</span><span>Simulation IO: a small physics model; used running the program on a laptop; no vendor library; roughly realistic</span></li>
      <li><span class="num">3</span><span>Fake IO: the test writes the inputs line by line; used to test decisions; no vendor library; not realistic, on purpose</span></li>
    </ul></div>''',
        "speak": "Compare the three. The real I O gets its inputs from the hardware, is used on the robot, needs a vendor library, and is realistic over time. The simulation I O gets inputs from a small physics model, is used when running the robot program on a laptop, needs no vendor library, and is roughly realistic. The fake I O gets its inputs from the test, line by line, is used to test the subsystem's decisions, needs no vendor library, and is not realistic at all, on purpose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Swapping Vendors</h2><ul>
      <li><span class="num">1</span><span>Suppose the elevator moves to a NEO Vortex on a SPARK Flex</span></li>
      <li><span class="num">2</span><span>The new controller needs a new implementation, and only that</span></li>
      <li><span class="num">3</span><span>ElevatorIOSparkFlex: three words differ from the SPARK MAX version</span></li>
      <li><span class="num">4</span><span>Both controllers share REV's SparkBase class</span></li>
    </ul></div>''',
        "speak": "Suppose the team moves the elevator to a knee-oh Vortex, which rev pairs with the spark flex instead of the spark max. The new controller needs a new implementation, and only that. Here it is.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">ElevatorIOSparkFlex: Setup</div>
    <pre class="code"><code>import com.revrobotics.PersistMode;
import com.revrobotics.RelativeEncoder;
import com.revrobotics.ResetMode;
import com.revrobotics.spark.SparkFlex;
import com.revrobotics.spark.SparkLowLevel.MotorType;
import com.revrobotics.spark.config.SparkBaseConfig.IdleMode;
import com.revrobotics.spark.config.SparkFlexConfig;
import com.revrobotics.util.Signal;
import org.wpilib.hardware.bus.CANPort;

public class ElevatorIOSparkFlex implements ElevatorIO
{
    // Example values for this lesson's elevator, not your team's real ones
    private static final CANPort CAN_PORT = CANPort.CAN_S0;
    private static final int CAN_ID = 10;
    private static final double GEAR_RATIO = 10.0;
    private static final double DRUM_RADIUS_METERS = 0.02;
    private static final double METERS_PER_MOTOR_ROTATION =
        2.0 * Math.PI * DRUM_RADIUS_METERS / GEAR_RATIO;

    private final SparkFlex motor = new SparkFlex(CAN_PORT, CAN_ID, MotorType.kBrushless);
    private final RelativeEncoder encoder = motor.getEncoder();

    public ElevatorIOSparkFlex()
    {
        SparkFlexConfig config = new SparkFlexConfig();
        config.idleMode(IdleMode.kBrake).smartCurrentLimit(60);
        motor.configure(config, ResetMode.kResetSafeParameters, PersistMode.kPersistParameters);
    }
</code></pre>''',
        "speak": "The Flex version starts with the same imports, constants and fields, using spark flex for the motor. The constructor uses a spark flex config, with a sixty amp limit instead of forty.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">ElevatorIOSparkFlex: Methods</div>
    <pre class="code"><code>    @Override
    public void updateInputs(ElevatorInputs inputs)
    {
        Signal&lt;Double&gt; position = encoder.getPosition();
        Signal&lt;Double&gt; velocity = encoder.getVelocity();

        inputs.connected = position.isValid() &amp;&amp; velocity.isValid();
        inputs.positionMeters = position.get() * METERS_PER_MOTOR_ROTATION;
        inputs.velocityMetersPerSecond = velocity.get() * METERS_PER_MOTOR_ROTATION / 60.0;
        inputs.appliedVolts = motor.getAppliedOutput().get() * motor.getBusVoltage().get();
        inputs.currentAmps = motor.getOutputCurrent().get();
    }

    @Override
    public void setVoltage(double volts)
    {
        motor.setVoltage(volts);
    }

    @Override
    public void zeroPosition()
    {
        encoder.setPosition(0.0);
    }
}</code></pre>''',
        "speak": "Compare it with the spark max class from lesson forty-three point two. The differences are three words, spark flex for spark max, spark flex config for spark max config, and the current limit number. The rest is identical, because both controllers share rev's spark base class.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Did Not Change</h2><ul>
      <li><span class="num">1</span><span>Elevator.java, ElevatorIO.java, ElevatorInputs.java</span></li>
      <li><span class="num">2</span><span>ElevatorIOSim.java, every test using FakeElevatorIO, every command</span></li>
      <li><span class="num">3</span><span>The only other edit: one line in Robot that says which implementation to construct (Lesson 43.4)</span></li>
    </ul></div>''',
        "speak": "Now think about what did not change. Elevator dot java. Elevator I O dot java. Elevator inputs dot java. The simulation. Every test that uses the fake. And every command. The only other edit is the one line in Robot that says which implementation to construct, which lesson forty-three point four shows.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Known Place for the Work</h2><ul>
      <li><span class="num">1</span><span>Another vendor (CTRE TalonFX, say): a new class that implements ElevatorIO and translates units and signals</span></li>
      <li><span class="num">2</span><span>A GyroIO for your robot would work the same way for the Pigeon 2 (Lesson 42.4)</span></li>
      <li><span class="num">3</span><span>Not "no work when hardware changes": a known place for the work, and a compiler that checks it</span></li>
      <li><span class="num">4</span><span>Add a method to the interface and every implementation that forgot it stops compiling</span></li>
    </ul></div>''',
        "speak": "Other teams that use a different company's motor controllers follow the same recipe: a new class that implements the interface and translates that vendor's units and signal types. A gyro I O for your robot would work the same way for the pigeon two. What the I O layer gives you is not no work when hardware changes. It gives you a known place for the work, and a compiler that checks it. Add a method to the interface, and every implementation that forgot it stops compiling.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>A simulation with no hard stops</li>
      <li><span class="check">!</span>A simulation that reads the clock</li>
      <li><span class="check">!</span>A fake IO that forgets connected = true</li>
      <li><span class="check">!</span>Copying logic into each implementation</li>
      <li><span class="check">!</span>Believing a passing simulation proves the real robot works</li>
      <li><span class="check">!</span>Letting a vendor type leak out of the IO</li>
    </ul></div>''',
        "speak": "Six pitfalls. A simulation with no hard stops. A simulation that reads the clock, so results change with how fast your laptop is. A fake I O that forgets connected true, which makes every test look broken. Copying logic into each implementation, so the two drift apart. Believing a passing simulation proves the real robot works: it checks your logic, not your wiring, current limits or gear ratio. And letting a vendor type leak out of the I O.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>A simulation IO implements the same interface: setVoltage remembers, updateInputs advances one fixed loop period</li>
      <li><span class="check">&#10003;</span>Give it hard stops and a fixed time step: realistic enough for logic bugs, deterministic enough for tests</li>
      <li><span class="check">&#10003;</span>A fake IO is controlled by the test, and can create failures on demand</li>
      <li><span class="check">&#10003;</span>Real, simulation and fake implementations are interchangeable</li>
      <li><span class="check">&#10003;</span>Switching controllers means one new implementation; the compiler checks every implementation still matches</li>
      <li><span class="check">&#10003;</span>Vendor quirks stay inside the one class that talks to that vendor</li>
    </ul></div>''',
        "speak": "To recap. A simulation I O implements the same interface with a few lines of physics. Give it hard stops and a fixed time step. A fake I O is controlled by the test, and can create failures on demand. Real, simulation and fake implementations are interchangeable, because the subsystem only uses the interface. Switching motor controllers means writing one new implementation, and the compiler checks that every implementation still matches. Vendor quirks stay inside the one class that talks to that vendor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself: Add the Simulation</h2><ul>
      <li><span class="num">1</span><span>Add ElevatorIOSim.java with the same package line; use the full interface and inputs from 43.2</span></li>
      <li><span class="num">2</span><span>In Robot.java, replace the stub line with three lines</span></li>
      <li><span class="num">3</span><span>The setVoltage line drives the IO directly, which real code never does: you are only poking the simulation</span></li>
      <li><span class="num">4</span><span>Do not commit these changes</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist, using your project from the earlier lessons. Add the simulation class with the same package line as Robot dot java, and make sure the interface and inputs are the full versions from lesson forty-three point two. Then in Robot dot java, replace the stub line with three lines. The set voltage line drives the I O directly, which real code never does. You are only poking the simulation to watch it. Do not commit these changes.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It: Drive the Simulation</div>
    <pre class="code"><code>ElevatorIOSim io = new ElevatorIOSim();
io.setVoltage(6.0);
Elevator elevator = new Elevator(io);</code></pre>''',
        "speak": "Create the simulation, set it to six volts, and pass it to the elevator.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself: Run It</h2><ul>
      <li><span class="num">1</span><span>6 V: position 0.46, then 0.96, then 1.20, and 1.20 from then on (the top stop at 1.2 m)</span></li>
      <li><span class="num">2</span><span>-6 V: position 0.00 every second (the bottom stop)</span></li>
      <li><span class="num">3</span><span>Undo with git restore (Lesson 30.4)</span></li>
    </ul></div>''',
        "speak": "Run Simulate Robot Code. You should see position point four six, then point nine six, then one point two zero, and one point two zero from then on. At six volts the elevator settles near half a meter per second, and then the top stop holds it at the end of the one point two meter travel. Change to minus six volts and run again: you should see position zero point zero zero every second, the bottom stop. Then undo your changes with git restore.",
    },
]
