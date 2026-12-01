BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 45 &middot; Team Utilities I</div>
      <h1>Constants Best Practices and a Consistent Architecture</h1>
      <p class="scr-sub">Sorting numbers, per-robot values, and one shape for every subsystem.</p>
    </div>''',
        "speak": 'Lesson forty-five point three gave every fixed number a home. This lesson answers the next question: is this number really a constant? Some numbers change while the robot runs, and some differ between two robots that run the same code. It then collects the habits that keep a constants class trustworthy, and ends with the idea that ties the chapter together: every subsystem on the team should have the same shape.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Constant, tunable or per-robot?</span></li>
      <li><span class="num">2</span><span>Per-robot values</span></li>
      <li><span class="num">3</span><span>Constants best practices, and a test for CAN IDs</span></li>
      <li><span class="num">4</span><span>One structure for every subsystem</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Sorting a number into constant, tunable or per-robot. Per-robot values. The best practices for constants, with a small test for can I D's. And one structure for every subsystem.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Constant, Tunable or Per-Robot?</h2><ul>
      <li><span class="num">1</span><span>Constant: a fact about the design or wiring. GEAR_RATIO, DRUM_RADIUS, MAX_METERS, the CAN IDs. Lives in Constants</span></li>
      <li><span class="num">2</span><span>Tunable: adjusted while the robot runs. The proportional gain. A TunableNumber whose default is a constant</span></li>
      <li><span class="num">3</span><span>Per-robot value: differs between two robots running the same code. An absolute encoder zero offset (Lesson 41.4). In Constants, chosen by robot type</span></li>
    </ul></div>''',
        "speak": "Three kinds of numbers look alike in code and behave very differently. A constant is a fact about the robot's design or wiring, like the gear ratio, the drum radius, the maximum travel and the can I D's. A tunable is a value you adjust while the robot runs, like the proportional gain, and its default is still a constant. A per-robot value differs between two physical robots running the same code, such as an absolute encoder's zero offset.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Questions Sort Any Number</h2><ul>
      <li><span class="num">1</span><span>Will we want to change it on a running robot, without redeploying? Then it is a tunable</span></li>
      <li><span class="num">2</span><span>Does it have a different value on the practice and competition robots? Then it is per-robot</span></li>
      <li><span class="num">3</span><span>Otherwise it is a constant</span></li>
    </ul></div>''',
        "speak": 'Three questions sort any number. Will we want to change it on a running robot without redeploying? Then it is a tunable, and its default is still a constant. Does it have a different value on the practice robot and the competition robot? Then it is per-robot. Otherwise it is a constant.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Most Numbers Are Constants</h2><ul>
      <li><span class="num">1</span><span>A tunable is the exception, not the default</span></li>
      <li><span class="num">2</span><span>Every tunable is a number someone can change at the wrong moment (Lesson 45.2)</span></li>
      <li><span class="num">3</span><span>When in doubt, make it a constant</span></li>
      <li><span class="num">4</span><span>Promote it to a tunable when you keep redeploying to try new values</span></li>
    </ul></div>''',
        "speak": 'Most numbers are constants. A tunable is the exception, because every tunable is a number that someone can change at the wrong moment. When in doubt, make it a constant, and promote it to a tunable when you find you are redeploying again and again to try new values.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Per-Robot Values: an enum and a switch</div>
    <pre class="code"><code>public final class Constants
{
    private Constants() {}

    public enum RobotType { COMPETITION, PRACTICE }

    // Change this one line before deploying to the other robot
    public static final RobotType ROBOT = RobotType.COMPETITION;

    public static final class Elevator
    {
        // Example values: measure the real offsets (Lesson 41.4)
        public static final double ABSOLUTE_OFFSET_ROTATIONS = switch (ROBOT)
        {
            case COMPETITION -&gt; 0.213;
            case PRACTICE -&gt; 0.871;
        };
    }
}</code></pre>''',
        "speak": "Many teams have a second robot: last season's, a practice robot or a prototype. A zero offset is the classic case, because each encoder was bolted on at a slightly different angle. The simplest safe design is an enum of robot types, and a switch expression that picks the value. Change one line before deploying to the other robot. Competition gets zero point two one three, and practice gets zero point eight seven one.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Compiler Covers Every Robot</h2><ul>
      <li><span class="num">1</span><span>A switch expression over an enum must cover every case</span></li>
      <li><span class="num">2</span><span>Add RobotType.PROTOTYPE, and the code stops compiling until someone supplies its offset</span></li>
      <li><span class="num">3</span><span>Nobody can forget one by accident</span></li>
      <li><span class="num">4</span><span>Run on the code checker: printed COMPETITION and 0.213</span></li>
    </ul></div>''',
        "speak": "This uses the switch expression you met with enums in chapter eleven. It has a safety feature: a switch expression over an enum must cover every case. If the team adds a prototype robot type, the code stops compiling until someone supplies the prototype's offset, so nobody can forget one by accident. The class was run on the course's code checker, and printed competition and zero point two one three.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Weakness: One Line</h2><ul>
      <li><span class="num">1</span><span>Deploy competition code to the practice robot, and the offsets are wrong</span></li>
      <li><span class="num">2</span><span>A mechanism may drive toward a zero that is somewhere else (Lesson 41.4)</span></li>
      <li><span class="num">3</span><span>Print the type once at start-up so the Driver Station log shows it</span></li>
      <li><span class="num">4</span><span>Put check ROBOT on the pre-deploy checklist</span></li>
      <li><span class="num">5</span><span>Automatic detection: which way Shockwave uses is a question for a mentor</span></li>
    </ul></div>''',
        "speak": 'The weakness is that one line. If you deploy competition code to the practice robot, the offsets are wrong, and a mechanism may drive toward a zero that is somewhere else. Two habits reduce that risk. Print the robot type once at start-up, so the Driver Station log shows which one the code thinks it is on. And put check the robot type on the pre-deploy checklist. Automatic detection is a question for a mentor; this lesson does not assume one.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Constants Best Practices, Part 1</h2><ul>
      <li><span class="num">1</span><span>Every constant is public static final</span></li>
      <li><span class="num">2</span><span>Name it for what it is, with the unit: MAX_METERS, not MAX</span></li>
      <li><span class="num">3</span><span>One source per fact; derive the rest</span></li>
      <li><span class="num">4</span><span>Group by mechanism, in a nested class</span></li>
    </ul></div>''',
        "speak": 'Now the best practices. Every constant is public static final, because a value that can change at run time is not a constant. Name it for what it is, with the unit: max meters, not max. One source per fact, and derive the rest. And group by mechanism, in a nested class, so everything about the elevator is in one place.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Constants Best Practices, Part 2</h2><ul>
      <li><span class="num">1</span><span>Comment where the number came from, with a date: measured with calipers, 12-01-2026</span></li>
      <li><span class="num">2</span><span>Mark placeholders clearly: TODO: measure</span></li>
      <li><span class="num">3</span><span>No hardware and no logic in Constants</span></li>
    </ul></div>''',
        "speak": 'Comment where the number came from, with a date, such as measured with calipers on the first of December, so the next student knows whether to trust it. Mark placeholders clearly with to do, measure, because an unmeasured guess looks exactly like a real value unless someone labels it. And no hardware and no logic in constants: it holds numbers and names.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Constants Best Practices, Part 3</h2><ul>
      <li><span class="num">1</span><span>Change constants through a pull request (Lesson 29.4)</span></li>
      <li><span class="num">2</span><span>Check them with a test: typos in constants are quiet bugs</span></li>
      <li><span class="num">3</span><span>A test catches them before the robot does</span></li>
    </ul></div>''',
        "speak": 'Change constants through a pull request, because a new gear ratio affects every line that uses it, so a mentor looks at the change. And check them with a test. Typos in constants are quiet bugs, and a test catches them before the robot does. The last habit is cheap, and the next two screens show it.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Pure Helper: ConstantsCheck</div>
    <pre class="code"><code>import java.util.HashSet;
import java.util.Set;

public final class ConstantsCheck
{
    private ConstantsCheck() {}

    // Returns "OK", or a short message about the first problem found
    public static String checkIds(int[] ids)
    {
        Set&lt;Integer&gt; seen = new HashSet&lt;&gt;();

        for (int id : ids)
        {
            if (id &lt; 1 || id &gt; 63)
            {
                return "bad id " + id;
            }
            if (!seen.add(id))
            {
                return "duplicate " + id;
            }
        }
        return "OK";
    }
}</code></pre>''',
        "speak": "Here is a pure helper, in the util package, that checks a list of can I D's against the rules from lesson forty-one point two for this team. Every I D from one to sixty-three, since zero is the factory default and means not set yet, and no two devices share one. It returns okay, or a short message about the first problem found. A set remembers the I D's already seen.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What checkIds Returns</h2><ul>
      <li><span class="num">1</span><span>checkIds(new int[] {10, 11, 20}) gives OK</span></li>
      <li><span class="num">2</span><span>{10, 11, 10} gives duplicate 10</span></li>
      <li><span class="num">3</span><span>{10, 0, 20} gives bad id 0</span></li>
      <li><span class="num">4</span><span>Also run on the code checker: {10, 64} gives bad id 64</span></li>
    </ul></div>''',
        "speak": 'Ten, eleven and twenty give okay. Ten, eleven and ten give duplicate ten. Ten, zero and twenty give bad I D zero. Sixty-four also gives bad I D, since it is out of range. These outputs came from a real run.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A JUnit Test for the Wiring List</div>
    <pre class="code"><code>import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

class ConstantsTest
{
    @Test
    void canIdsAreValidAndUnique()
    {
        int[] ids = {
            Constants.CanIds.ELEVATOR_LEADER,
            Constants.CanIds.ELEVATOR_FOLLOWER,
            Constants.CanIds.PIGEON
        };
        assertEquals("OK", ConstantsCheck.checkIds(ids));
    }
}</code></pre>''',
        "speak": "A J unit test, from lesson thirty-two point three, then fails the build on a typo in the wiring list. It gathers the three can I D's from the constants class and asserts that checking them gives okay.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Rule That Matches Reality</h2><ul>
      <li><span class="num">1</span><span>A real robot: two devices conflict only when manufacturer, device type and number all match (Lesson 41.2)</span></li>
      <li><span class="num">2</span><span>A team that allows the same number on a SPARK and a Pigeon would write a different check</span></li>
      <li><span class="num">3</span><span>Whatever the rule is, write it down as code</span></li>
      <li><span class="num">4</span><span>Then the next student cannot break it by accident</span></li>
    </ul></div>''',
        "speak": "A real robot has a different rule for real I D's: two devices conflict only when manufacturer, device type and number all match. So a team that allows the same number on a spark and a pigeon would write a different check. Whatever the rule is, write it down as code, so the next student cannot break it by accident.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Structure for Every Subsystem, Part 1</h2><ul>
      <li><span class="num">1</span><span>Subsystem: one class that implements Mechanism: Elevator</span></li>
      <li><span class="num">2</span><span>IO interface and inputs: plain Java, standard units: ElevatorIO, ElevatorInputs</span></li>
      <li><span class="num">3</span><span>Implementations: one per vendor, one for simulation: ElevatorIOSparkMax, ElevatorIOSim</span></li>
    </ul></div>''',
        "speak": 'Now that the team has a util package, tunables and a constants class, the same mechanism always has the same pieces, in the same places, with the same names. The subsystem is one class that implements mechanism. The I O interface and inputs are plain Java in standard units. And implementations: one per hardware vendor, and one for simulation.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Structure for Every Subsystem, Part 2</h2><ul>
      <li><span class="num">1</span><span>Constants: one nested class named like the mechanism: Constants.Elevator</span></li>
      <li><span class="num">2</span><span>Tunables: TunableNumber, in fields, named Mechanism/value, defaults from Constants: "Elevator/kP"</span></li>
      <li><span class="num">3</span><span>CAN IDs: in Constants.CanIds only: ELEVATOR_LEADER</span></li>
      <li><span class="num">4</span><span>Tests: a fake IO and a test class (Lesson 32.4): FakeElevatorIO, ElevatorTest</span></li>
    </ul></div>''',
        "speak": "Constants live in one nested class of the constants class, with the same name as the mechanism. Tunables are tunable numbers, created in fields, named mechanism slash value, with defaults from constants. Can I D's live in the can I D's class only. And tests use a fake I O and a test class.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Same Order Inside Every Subsystem</h2><ul>
      <li><span class="num">1</span><span>Constants and tunables, then the constructor</span></li>
      <li><span class="num">2</span><span>Then the getters, then the one private method that sends a voltage (Lesson 43.4)</span></li>
      <li><span class="num">3</span><span>Then the commands</span></li>
      <li><span class="num">4</span><span>Command factories end in Command: moveToCommand</span></li>
      <li><span class="num">5</span><span>Getters carry their unit: getPositionMeters</span></li>
    </ul></div>''',
        "speak": 'Inside the subsystem class, the order is also the same every time: constants and tunables, the constructor, the getters, the one private method that sends a voltage, and then the commands. Command factories end in command. Getters carry their unit. And every number has its unit in its name or type.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Bother?</h2><ul>
      <li><span class="num">1</span><span>The team changes every year</span></li>
      <li><span class="num">2</span><span>A student who has read one subsystem can read all of them</span></li>
      <li><span class="num">3</span><span>A mentor reviews a new one by asking the same questions</span></li>
      <li><span class="num">4</span><span>A bug fixed in the pattern is fixed everywhere</span></li>
    </ul></div>''',
        "speak": 'Why bother? Because the team changes every year. A new student who has read one subsystem can read all of them. A mentor can review a new one by asking the same questions. And a bug fixed in the pattern is fixed everywhere.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Reviewer's Checklist</h2><ul>
      <li><span class="num">1</span><span>Inputs class, IO interface, a simulation and a real implementation?</span></li>
      <li><span class="num">2</span><span>Does the subsystem file import any vendor class? It must not</span></li>
      <li><span class="num">3</span><span>All numbers in Constants with units, all CAN IDs in CanIds?</span></li>
      <li><span class="num">4</span><span>Every tunable a TunableNumber with a safe default, applied only when it changes?</span></li>
      <li><span class="num">5</span><span>A fake IO and a test of the limits? Names follow the pattern?</span></li>
    </ul></div>''',
        "speak": "When a pull request adds a subsystem, a reviewer can use a short checklist. Is there an inputs class, an I O interface, a simulation and a real implementation? Does the subsystem file import any vendor class? It must not. Are all numbers in constants with units, and all can I D's in the I D class? Is every tunable safe and applied only on change? Is there a fake I O and a test of the limits? Do the names follow the pattern?",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 1</h2><ul>
      <li><span class="num">1</span><span>Making everything a tunable</span></li>
      <li><span class="num">2</span><span>A per-robot value hardcoded in a subsystem: if (practiceRobot) offset = 0.871</span></li>
      <li><span class="num">3</span><span>Deploying with the wrong ROBOT</span></li>
    </ul></div>''',
        "speak": 'Pitfalls. Making everything a tunable: every tunable is a number someone can change at the wrong time. A per-robot value hardcoded in a subsystem, which scatters the decision, so choose it once, in constants. And deploying with the wrong robot type: print it at start-up and put it on the checklist.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 2</h2><ul>
      <li><span class="num">1</span><span>A constant with no source: if nobody knows where 0.213 came from, nobody knows if it is right</span></li>
      <li><span class="num">2</span><span>A subsystem that does it differently</span></li>
      <li><span class="num">3</span><span>Testing only the code, never the constants</span></li>
    </ul></div>''',
        "speak": 'A constant with no source: if nobody knows where zero point two one three came from, nobody can tell whether it is still right, so comment it with a date. A subsystem that does it differently is cheap to write and expensive to read, so follow the pattern. And testing only the code, never the constants. A duplicate can I D is a bug as real as an off by one, and a small test costs five lines.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Sort every number: constant, tunable, or per-robot value</span></li>
      <li><span class="num">2</span><span>Per-robot values live in Constants, chosen by an enum and a switch expression the compiler forces to be complete; print the robot type at start-up</span></li>
      <li><span class="num">3</span><span>Best practices: public static final, units, one source, grouped, dated comments, marked placeholders, no logic, pull requests, tests</span></li>
      <li><span class="num">4</span><span>ConstantsCheck.checkIds turns a wiring rule into code a test can run</span></li>
      <li><span class="num">5</span><span>Every subsystem has the same pieces in the same places with the same names</span></li>
    </ul></div>''',
        "speak": 'To sum up. Sort every number as a constant, a tunable or a per-robot value. Per-robot values live in constants, chosen by an enum and a switch expression that the compiler forces to be complete. Follow the best practices, and let a small helper turn a wiring rule into a test. And give every subsystem the same pieces, in the same places, with the same names, so the whole team can read and review all of them.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add RobotType and ROBOT to Constants, plus the switch for ABSOLUTE_OFFSET_ROTATIONS</span></li>
      <li><span class="num">2</span><span>Run it: Robot type: COMPETITION and 0.213; switch to PRACTICE and see 0.871</span></li>
      <li><span class="num">3</span><span>Add PROTOTYPE without touching the switch, and watch the compiler complain</span></li>
      <li><span class="num">4</span><span>Add ConstantsCheck and the test; run WPILib: Test Robot Code</span></li>
      <li><span class="num">5</span><span>Set ELEVATOR_FOLLOWER to 10: the test fails with duplicate 10</span></li>
    </ul></div>''',
        "speak": 'Now try it yourself. The lesson page has a checklist to try on your own laptop. Add the robot type enum and the per-robot offset, and run it for both robots. Add a third robot type without touching the switch, and watch the compiler refuse. Then add the checking helper and the test. Set the follower I D to ten, the same as the leader, and the test should fail with duplicate ten.',
    },
]
