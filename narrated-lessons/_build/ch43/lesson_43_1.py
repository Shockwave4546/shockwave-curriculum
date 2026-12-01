BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 43 &middot; Subsystems I</div>
      <h1>From Pattern to Subsystem</h1>
      <p class="scr-sub">The map: which pieces exist, who knows about what, and how data moves in one loop.</p>
    </div>''',
        "speak": "Chapter twenty taught the idea of the I O layer: keep a subsystem's hardware access in its own interface, supply one implementation for the real robot and one for simulation, choose between them once at startup, and pass the data through a shared inputs object. This chapter builds a whole subsystem that way. Lesson forty-three point one draws the map: which pieces exist, who knows about what, and how the data moves in one twenty millisecond loop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The five pieces</span></li>
      <li><span class="num">2</span><span>What this chapter builds</span></li>
      <li><span class="num">3</span><span>How data moves in one loop</span></li>
      <li><span class="num">4</span><span>Where the vendor library fits</span></li>
    </ul></div>''',
        "speak": "Here is the plan. The five pieces of an I O layer subsystem. What this chapter builds. How data moves in one loop. And where the vendor library fits.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Pieces</h2><ul>
      <li><span class="num">1</span><span>The subsystem (Elevator): behavior, limits, goals, commands. No vendor library</span></li>
      <li><span class="num">2</span><span>The inputs class (ElevatorInputs): a plain holder of numbers</span></li>
      <li><span class="num">3</span><span>The IO interface (ElevatorIO): what hardware reports and accepts, in standard units</span></li>
      <li><span class="num">4</span><span>The real implementation (ElevatorIOSparkMax): the REV SPARK MAX and its library</span></li>
      <li><span class="num">5</span><span>The simulation implementation (ElevatorIOSim): a few lines of physics</span></li>
    </ul></div>''',
        "speak": "One mechanism becomes five small files. The subsystem, Elevator, knows the mechanism's behavior: limits, goals and commands, and must not know any vendor library. The inputs class is a plain holder of numbers. The I O interface says what the hardware reports and accepts, in standard units, and not how. The real implementation knows the rev spark max and its library, but not what the elevator is for. And the simulation implementation is a few lines of physics, with no rev lib.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Only the Interface Connects Them</h2><ul>
      <li><span class="num">1</span><span>The subsystem holds an ElevatorIO and an ElevatorInputs</span></li>
      <li><span class="num">2</span><span>Neither implementation knows the subsystem exists</span></li>
      <li><span class="num">3</span><span>Quick test: Elevator.java has no import starting with com.revrobotics</span></li>
      <li><span class="num">4</span><span>In Commands v3, a subsystem is a Mechanism: Elevator implements Mechanism</span></li>
    </ul></div>''',
        "speak": "The pieces talk only through the interface. The subsystem holds an elevator I O and an elevator inputs, and neither implementation knows the subsystem exists. A quick test: the imports. Elevator dot java should contain no import that starts with com dot rev robotics. Only the real implementation does. Chapter twenty said subsystem, and so does this chapter, but in Commands version three the class is a mechanism, so Elevator will say implements mechanism.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What This Chapter Builds</h2><ul>
      <li><span class="num">1</span><span>An invented elevator: a NEO behind a gearbox turning a drum</span></li>
      <li><span class="num">2</span><span>Its numbers are made up; Shockwave mechanisms follow the same shape</span></li>
      <li><span class="num">3</span><span>The real REV implementation is text only: needs native files</span></li>
      <li><span class="num">4</span><span>Simulation, fake IO and subsystem logic run on a laptop</span></li>
      <li><span class="num">5</span><span>AdvantageKit comes in Chapter 47, on top of this shape</span></li>
    </ul></div>''',
        "speak": "All four lessons build one invented mechanism, a simple elevator: a knee-oh motor behind a gearbox, turning a drum that pulls a carriage up and down a rail. Its numbers are made up, but real mechanisms follow the same shape. The real rev implementation is text only, because rev lib needs native files that exist only on the robot controller. Everything else is plain Java you can run on your laptop. Advantage Kit comes in chapter forty-seven, on top of exactly this.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Four Lessons</h2><ul>
      <li><span class="num">1</span><span>43.1: the map, and the skeleton of the subsystem</span></li>
      <li><span class="num">2</span><span>43.2: ElevatorInputs, ElevatorIO and ElevatorIOSparkMax</span></li>
      <li><span class="num">3</span><span>43.3: ElevatorIOSim, a fake IO for tests, and a second vendor implementation</span></li>
      <li><span class="num">4</span><span>43.4: the finished Elevator, adding a subsystem, choosing an IO, golden rules</span></li>
    </ul></div>''',
        "speak": "In order. This lesson, the map and the skeleton. Forty-three point two, the inputs, the interface and the real spark max implementation. Forty-three point three, the simulation, a fake I O for tests, and a second vendor implementation. And forty-three point four, the finished elevator with commands and safety logic, the steps for adding a subsystem, and the golden rules.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How Data Moves in One Loop</h2><ul>
      <li><span class="num">1</span><span>Commands v3 mechanisms have no periodic() method</span></li>
      <li><span class="num">2</span><span>The scheduler runs side jobs from addPeriodic first, then triggers, then commands</span></li>
      <li><span class="num">3</span><span>1. A side job refreshes the inputs: io.updateInputs(inputs)</span></li>
      <li><span class="num">4</span><span>2. Commands read inputs, decide, and call the subsystem's private voltage method</span></li>
      <li><span class="num">5</span><span>3. The IO passes that voltage to the real or simulated motor</span></li>
    </ul></div>''',
        "speak": "Lesson twenty-five point three explained that Commands version three mechanisms have no periodic method. The scheduler's run does the work each loop in a fixed order: side jobs registered with add periodic first, then triggers, then each command. The I O layer fits that order. One: a side job asks the I O to refresh the inputs. Two: commands read the inputs, decide, and call the subsystem's private method that sends a voltage. Three: the I O passes that voltage to the hardware.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Skeleton</div>
    <pre class="code"><code>public class Elevator implements Mechanism
{
    private final ElevatorIO io;
    private final ElevatorInputs inputs = new ElevatorInputs();

    public Elevator(ElevatorIO io)
    {
        this.io = io;

        // Once per loop, before any command runs, refresh the snapshot
        Scheduler.getDefault().addPeriodic(() -&gt; io.updateInputs(inputs));
    }

    public double getPositionMeters()
    {
        return inputs.positionMeters;
    }
}</code></pre>''',
        "speak": "The refresh side job is data, not control, so it follows lesson twenty-five point three's rule: add periodic is for reading, never for moving a motor. Here is the skeleton. The constructor stores the I O and registers one side job that refreshes the inputs. Look at get position meters. It reads the cached inputs, and never asks the hardware again.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Cached Inputs?</h2><ul>
      <li><span class="num">1</span><span>Every command and trigger in one loop sees the same numbers</span></li>
      <li><span class="num">2</span><span>The subsystem is repeatable: same inputs, same decisions</span></li>
      <li><span class="num">3</span><span>That lets a test (Chapter 32) or a replay (Chapter 47) reproduce a bug</span></li>
    </ul></div>''',
        "speak": "Because getters read cached inputs, every command and trigger in the same loop sees the same numbers, even if the real encoder moved a tiny amount in the microseconds between two reads. That consistency is what makes the subsystem repeatable: given the same inputs, it makes the same decisions, and that is what lets a test from chapter thirty-two, or a replay from chapter forty-seven, reproduce a bug.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where the Vendor Library Fits</h2><ul>
      <li><span class="num">1</span><span>REVLib appears in exactly one class: ElevatorIOSparkMax</span></li>
      <li><span class="num">2</span><span>Motor object, config objects, native units and signal types stay inside it</span></li>
      <li><span class="num">3</span><span>The IO translates to standard units: meters, meters per second, volts, amps</span></li>
      <li><span class="num">4</span><span>A new motor controller changes only that one class (Lesson 43.3)</span></li>
    </ul></div>''',
        "speak": "Rev lib appears in exactly one class, elevator I O spark max. The motor controller object, the configuration objects, the vendor's native units, rotations and R P M, and the vendor's signal types all stay inside it. The I O translates between the vendor's world and the standard units the interface promises: meters, meters per second, volts and amps. Chapter forty-two covers configuring rev lib, and if a team later changes motor controllers, only that one class changes.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Treating the IO layer as a wrapper for subsystem logic</li>
      <li><span class="check">!</span>Importing a vendor class in the subsystem</li>
      <li><span class="check">!</span>Reading hardware directly from the subsystem getters</li>
      <li><span class="check">!</span>Calling updateInputs from more than one place</li>
      <li><span class="check">!</span>Moving a motor from the addPeriodic side job</li>
    </ul></div>''',
        "speak": "Five pitfalls. Treating the I O layer as a wrapper for the subsystem's logic: decisions belong in the subsystem, where a fake I O can test them. Importing a vendor class in the subsystem. Reading hardware directly from the getters, instead of the cached inputs. Calling update inputs from more than one place, which splits the loop into two snapshots. And moving a motor from the add periodic side job, which has no requirements and would fight the command that owns the elevator.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Five small pieces: subsystem, inputs class, IO interface, real implementation, simulation implementation</li>
      <li><span class="check">&#10003;</span>Vendor code lives only in the real implementation: no com.revrobotics import in Elevator.java</li>
      <li><span class="check">&#10003;</span>No periodic(): an addPeriodic side job refreshes inputs once per loop; commands read the cached inputs</li>
      <li><span class="check">&#10003;</span>The interface speaks standard units; the implementation converts</li>
      <li><span class="check">&#10003;</span>Plain Java classes now; AdvantageKit in Chapter 47. The real REV class is text only</li>
    </ul></div>''',
        "speak": "To recap. A subsystem built on the I O layer is five small pieces, and the subsystem only talks to the interface. Vendor code lives only in the real implementation. In Commands version three there is no periodic: a side job refreshes the inputs once per loop, and commands read the cached inputs. The interface speaks standard units, and the implementation converts. This chapter uses plain Java, and Advantage Kit comes in chapter forty-seven.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself: Four Files</h2><ul>
      <li><span class="num">1</span><span>In your project, next to Robot.java, add four files with the same package line</span></li>
      <li><span class="num">2</span><span>ElevatorInputs: one field, positionMeters</span></li>
      <li><span class="num">3</span><span>ElevatorIO: one method, updateInputs</span></li>
      <li><span class="num">4</span><span>ElevatorIOStub: pretends to be hardware, rising 1 cm each call</span></li>
      <li><span class="num">5</span><span>Elevator: the skeleton, with Mechanism and Scheduler imports</span></li>
      <li><span class="num">6</span><span>Do not commit these changes</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist for simulation in your own robot project. Do not commit these changes. Create four files next to Robot dot java, each with the same package line: the inputs class, the I O interface, a stub that pretends to be hardware, and the elevator skeleton, with imports for mechanism and scheduler. Here are the first three.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It: Inputs and IO</div>
    <pre class="code"><code>public class ElevatorInputs
{
    public double positionMeters = 0.0;
}</code></pre>
    <pre class="code"><code>public interface ElevatorIO
{
    void updateInputs(ElevatorInputs inputs);
}</code></pre>''',
        "speak": "The inputs class holds one number, the position in meters. The interface is the contract, with one method, update inputs.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It: The Stub</div>
    <pre class="code"><code>public class ElevatorIOStub implements ElevatorIO
{
    private int calls = 0;

    @Override
    public void updateInputs(ElevatorInputs inputs)
    {
        calls++;
        inputs.positionMeters = calls * 0.01;
    }
}</code></pre>''',
        "speak": "The stub pretends to be hardware. Each time it is asked, the elevator has risen one centimeter.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It: Wire It Into Robot</div>
    <pre class="code"><code>Elevator elevator = new Elevator(new ElevatorIOStub());
Scheduler.getDefault().addPeriodic(() -&gt; {
    loops++;
    if (loops % 50 == 0)
    {
        System.out.println("position " + String.format("%.2f", elevator.getPositionMeters()));
    }
});</code></pre>''',
        "speak": "Then in Robot dot java add a loops field, and these lines at the end of the constructor. They make an elevator with the stub, and register a side job that prints the position once every fifty loops.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself: Run It</h2><ul>
      <li><span class="num">1</span><span>Check robotPeriodic() runs Scheduler.getDefault().run() (Lesson 25.7)</span></li>
      <li><span class="num">2</span><span>Simulate Robot Code: position 0.50, then 1.00, then 1.50 about once a second</span></li>
      <li><span class="num">3</span><span>In Elevator.java, make getPositionMeters() call io.updateInputs(inputs) first; run again: 0.51, 1.02, 1.53</span></li>
      <li><span class="num">4</span><span>That is the read-hardware-from-the-getter mistake</span></li>
      <li><span class="num">5</span><span>Undo with git restore (Lesson 30.4)</span></li>
    </ul></div>''',
        "speak": "Check that robot periodic runs the scheduler. Run Simulate Robot Code. About once a second you should see position point five zero, then one point zero zero, then one point five zero. Next change the getter to call update inputs before it returns, and run again. You now see point five one, one point oh two, one point five three, no longer round numbers, because every read also asks the stub for a new value. That is the mistake of reading hardware from the getter. Then undo with git restore.",
    },
]
