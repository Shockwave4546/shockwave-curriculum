BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 46 &middot; Field Constants</div>
      <h1>Grouping and Using Field Constants</h1>
      <p class="scr-sub">A FieldConstants class for the field's numbers, used from a helper, a subsystem and a command.</p>
    </div>''',
        "speak": "Lesson forty-six point one said every field fact should be typed once, and lesson forty-six point two loaded the tag layout. This lesson builds the home for the rest: a field constants class that holds the field's dimensions, the tag I Ds, the scoring and pickup spots and the starting poses. Then it uses that class from a helper, a subsystem and a command. The rules are the ones from lesson forty-five point three, applied to positions.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>A second Constants class: why the field gets its own</span></li>
      <li><span class="num">2</span><span>What goes in, reading the whole class</span></li>
      <li><span class="num">3</span><span>A unit-taking constructor for numbers measured in inches</span></li>
      <li><span class="num">4</span><span>A helper that uses the constants</span></li>
      <li><span class="num">5</span><span>A subsystem and a command that use them</span></li>
    </ul></div>''',
        "speak": 'Here is the plan. Why the field gets a second constants class of its own. What goes in, reading the whole class. How to state a number in the unit you measured it in. A helper that uses the constants. And a subsystem and a command that use them.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Second Constants Class</h2><ul>
      <li><span class="num">1</span><span>Constants (Lesson 45.3) holds the robot's own numbers: CAN IDs, gear ratios, limits</span></li>
      <li><span class="num">2</span><span>Field facts get a separate class, FieldConstants</span></li>
      <li><span class="num">3</span><span>They change on different schedules: a new season replaces nearly every field number</span></li>
      <li><span class="num">4</span><span>One question picks the file: does it belong to the robot, or to the field?</span></li>
    </ul></div>''',
        "speak": "The team already has constants from lesson forty-five point three, for the robot's own numbers: C A N I Ds, gear ratios, limits. Field facts get a separate class, field constants, because the two change on different schedules. The robot's gear ratio does not change when the game does, but every new season replaces nearly every number about the field. So at the start of a season you rewrite one file and leave the other alone.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Goes In: The Rules</h2><ul>
      <li><span class="num">1</span><span>Nested classes group related numbers, like Constants does</span></li>
      <li><span class="num">2</span><span>final, with a private constructor; public static final fields; ALL_CAPS names</span></li>
      <li><span class="num">3</span><span>Units in the names or types; derived numbers computed, not typed again</span></li>
      <li><span class="num">4</span><span>It reads the layout, so it needs WPILib's library: text only</span></li>
      <li><span class="num">5</span><span>Comment at the top: all positions in meters, in the WPILib 2027 field system</span></li>
    </ul></div>''',
        "speak": "Here is field constants for the example field. It uses nested classes to group related numbers, and follows the rules of lesson forty-five point three: final with a private constructor, public static final fields, all caps names, units in the names or types, and numbers derived from other numbers instead of typed again. Because it reads the layout, it needs W P I lib's library, so it is text only.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">FieldConstants, Part 1</div>
    <pre class="code"><code>import static org.wpilib.units.Units.*;

import org.wpilib.math.geometry.Pose2d;
import org.wpilib.math.geometry.Rotation2d;
import org.wpilib.math.geometry.Translation2d;
import org.wpilib.units.measure.Distance;

// Example field (Lesson 46.1): all positions are in meters, in the WPILib 2027 field system.
// Everything is written for the BLUE alliance. Red's version comes from the flip (Lesson 46.4).
public final class FieldConstants
{
    private FieldConstants() {}

    // Which kind of field the game has (Lesson 46.4)
    public enum Symmetry { ROTATED, MIRRORED }

    public static final Symmetry SYMMETRY = Symmetry.ROTATED;

    // The size comes from the layout file, so it is typed in one place only (Lesson 46.2)
    public static final class Dimensions
    {
        public static final Distance LENGTH = Meters.of(FieldLayout.LAYOUT.getFieldLength());
        public static final Distance WIDTH = Meters.of(FieldLayout.LAYOUT.getFieldWidth());

        public static final double HALF_LENGTH_METERS = LENGTH.in(Meters) / 2.0;
        public static final double HALF_WIDTH_METERS = WIDTH.in(Meters) / 2.0;
    }</code></pre>''',
        "speak": 'The comment at the top says the unit and the system, and that everything is written for the blue alliance. A symmetry enum says whether the field is rotated or mirrored, which lesson forty-six point four uses. The dimensions class reads length and width from the layout, so they are typed in one place only, and the half dimensions are derived from them.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">FieldConstants, Part 2</div>
    <pre class="code"><code>    // Tag IDs, named for the job each tag does
    public static final class Tags
    {
        public static final int BLUE_TARGET = 1;
        public static final int BLUE_PICKUP = 2;
    }

    public static final class Blue
    {
        public static final Translation2d TARGET = new Translation2d(6.0, 1.0);
        public static final Pose2d PICKUP = new Pose2d(6.5, -3.5, Rotation2d.fromDegrees(180.0));

        // Where a blue robot may start, facing the field (as drawn in Lesson 46.1)
        public static final class Start
        {
            public static final Pose2d TOP = new Pose2d(7.0, 2.5, Rotation2d.fromDegrees(180.0));
            public static final Pose2d MIDDLE = new Pose2d(7.0, 0.0, Rotation2d.fromDegrees(180.0));
            public static final Pose2d BOTTOM = new Pose2d(7.0, -2.5, Rotation2d.fromDegrees(180.0));
        }

        // Derived: how far the pickup is from the middle start
        public static final double MIDDLE_START_TO_PICKUP_METERS =
            Start.MIDDLE.getTranslation().getDistance(PICKUP.getTranslation());
    }
}</code></pre>''',
        "speak": 'The tags class names each tag for the job it does. The blue class holds the target, the pickup, and the three start poses, each facing one hundred eighty degrees. And the distance from the middle start to the pickup is derived, using get distance.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Every Part Has a Reason, Part 1</h2><ul>
      <li><span class="num">1</span><span>The size is read from the layout: LENGTH and WIDTH are typed once, in the JSON file</span></li>
      <li><span class="num">2</span><span>HALF_LENGTH_METERS is derived, so changing the file corrects both</span></li>
      <li><span class="num">3</span><span>Tag IDs have names: Tags.BLUE_TARGET says what tag 1 is, and one line changes when the game does</span></li>
      <li><span class="num">4</span><span>Spots are written for blue only: red is made by the flip (Lesson 46.4), so they cannot drift apart</span></li>
    </ul></div>''',
        "speak": 'Every part has a reason. The size is read from the layout, and the half length is derived, so changing the file corrects both. Tag I Ds have names. Nobody should have to remember that tag one is the one behind the blue target, and when the game changes the I Ds, one line changes. And spots are written for blue only. A red spot is never typed. It is made from the blue one by the flip, so the two can never drift apart.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Every Part Has a Reason, Part 2</h2><ul>
      <li><span class="num">1</span><span>Start poses are named by place: TOP, MIDDLE, BOTTOM, each facing 180 degrees</span></li>
      <li><span class="num">2</span><span>The distance is derived: MIDDLE_START_TO_PICKUP_METERS prints 3.5355339059327378</span></li>
      <li><span class="num">3</span><span>The class holds numbers, not behavior: no robot, no alliance (Lesson 45.3)</span></li>
      <li><span class="num">4</span><span>The top comment says the unit and the system</span></li>
    </ul></div>''',
        "speak": 'The start poses are named by place, in terms of the lesson forty-six point one drawing, and each faces one hundred eighty degrees, into the field from the blue wall. The distance is derived, by get distance from the two positions, so if the pickup moves it is right again. The class holds numbers, not behavior: no method reads a robot or checks an alliance. And the comment at the top says the unit and the system, so a reader never has to guess.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">State It in the Unit You Measured</div>
    <pre class="code"><code>Translation2d target = new Translation2d(Inches.of(236.22), Inches.of(39.37));
System.out.println(target);</code></pre>
    <pre class="code"><code>Translation2d(X: 6.00, Y: 1.00)</code></pre>''',
        "speak": 'When a number was measured in another unit, write it in that unit. The unit-taking constructors from chapter thirty-four convert for you. This target is written in inches, and prints as six, one, the same spot as six point zero, one point zero in meters.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Placeholders Are Marked</h2><ul>
      <li><span class="num">1</span><span>A spot nobody has measured yet is a placeholder</span></li>
      <li><span class="num">2</span><span>It gets a // TODO: measure comment (Lesson 45.3)</span></li>
      <li><span class="num">3</span><span>So nobody mistakes a guess for a fact</span></li>
    </ul></div>''',
        "speak": 'As in lesson forty-five point three, a spot that nobody has measured yet is a placeholder, and it gets a to-do measure comment, so nobody mistakes a guess for a fact.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Using the Constants: a Helper</h2><ul>
      <li><span class="num">1</span><span>Call sites read the full name, so a reader sees where a number comes from</span></li>
      <li><span class="num">2</span><span>A small pure helper in the util package (Lesson 45.1)</span></li>
      <li><span class="num">3</span><span>It reads only the poses it is given: no robot, no alliance, no motor</span></li>
      <li><span class="num">4</span><span>So it can be run and tested anywhere</span></li>
    </ul></div>''',
        "speak": 'Call sites read the full name, so a reader always sees where a number comes from. Here is a small pure helper, in the util package of lesson forty-five point one, that works out where a target is relative to the robot. It does not read the robot, the alliance or a motor, only the poses it is given, so it can be run and tested anywhere.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Targeting Helper</div>
    <pre class="code"><code>import org.wpilib.math.geometry.Pose2d;
import org.wpilib.math.geometry.Rotation2d;
import org.wpilib.math.geometry.Translation2d;

public final class Targeting
{
    private Targeting() {}

    // The angle from the robot's heading to the target. Positive means the target is to the left.
    public static Rotation2d angleToTarget(Pose2d robot, Translation2d target)
    {
        Translation2d toTarget = target.minus(robot.getTranslation());

        // A zero-length arrow has no direction: say "no turn needed"
        Rotation2d fieldAngle = toTarget.getAngle().orElse(robot.getRotation());
        return fieldAngle.minus(robot.getRotation());
    }

    public static double distanceToTarget(Pose2d robot, Translation2d target)
    {
        return robot.getTranslation().getDistance(target);
    }
}</code></pre>''',
        "speak": "Angle to target subtracts the robot's position from the target to get the arrow from robot to target, takes the arrow's direction on the field, and subtracts the robot's heading. The direction is an optional, and the helper falls back to the robot's own heading, meaning no turn needed. Distance to target is just the distance between the two positions.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How angleToTarget Works</h2><ul>
      <li><span class="num">1</span><span>target.minus(robot) is the arrow from the robot to the target (Lesson 33.2)</span></li>
      <li><span class="num">2</span><span>getAngle() is its direction on the field: an Optional, empty only if the robot is exactly on the target</span></li>
      <li><span class="num">3</span><span>Subtracting the robot's heading gives an angle from the robot's own front (Lesson 33.3)</span></li>
      <li><span class="num">4</span><span>Positive means the target is to the left</span></li>
    </ul></div>''',
        "speak": "Target minus robot is the arrow from the robot to the target, from lesson thirty-three point two. Get angle is its direction on the field, an optional that is empty only if the robot is exactly on the target. Subtracting the robot's heading turns that into an angle from the robot's own front, from lesson thirty-three point three. Positive means the target is to the left.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It: a Robot at (3, -1)</div>
    <pre class="code"><code>Pose2d robot = new Pose2d(3.0, -1.0, Rotation2d.fromDegrees(180.0));

System.out.println(Targeting.distanceToTarget(robot, FieldConstants.Blue.TARGET));
System.out.println(Targeting.angleToTarget(robot, FieldConstants.Blue.TARGET));</code></pre>
    <pre class="code"><code>3.605551275463989
Rotation2d(Rads: -2.55, Deg: -146.31)</code></pre>''',
        "speak": 'Try it with a robot at three, negative one, facing the red wall. The target is three point six meters away, and the angle is negative one hundred forty-six degrees.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Answer</h2><ul>
      <li><span class="num">1</span><span>The target is 3.6 meters away</span></li>
      <li><span class="num">2</span><span>The robot faces -X and the target is on the +X side: behind the robot and to its right</span></li>
      <li><span class="num">3</span><span>An angle of -146.31 degrees from the robot's front</span></li>
      <li><span class="num">4</span><span>This run used the same numbers as plain values, because FieldConstants needs the layout file</span></li>
    </ul></div>''',
        "speak": "The robot faces negative X and the target is on the positive X side, so the target is behind the robot and to its right, which is an angle of negative one hundred forty-six degrees from the robot's front. This run typed the numbers from field constants as plain values, because field constants itself needs the layout file.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Using the Constants: a Subsystem</h2><ul>
      <li><span class="num">1</span><span>A turret needs the robot's pose, which comes from outside, and the target, from FieldConstants</span></li>
      <li><span class="num">2</span><span>The pose comes in as a Supplier&lt;Pose2d&gt;, so the turret does not depend on the drivetrain class</span></li>
      <li><span class="num">3</span><span>The command repeats: goal = angleToTarget(pose, target)</span></li>
      <li><span class="num">4</span><span>The turret's own control (Lesson 44.1) turns toward the goal</span></li>
    </ul></div>''',
        "speak": "A turret subsystem, in the style of lessons forty-three point one and forty-four point one, needs the robot's pose, which comes from outside, and the target, which comes from field constants. The subsystem takes the pose as a supplier of pose, so it does not depend on the drivetrain class.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Turret Subsystem</div>
    <pre class="code"><code>import java.util.function.Supplier;
import org.wpilib.command3.Command;
import org.wpilib.command3.Mechanism;
import org.wpilib.math.geometry.Pose2d;
import org.wpilib.math.geometry.Rotation2d;

public class Turret implements Mechanism
{
    private final Supplier&lt;Pose2d&gt; robotPose;

    private Rotation2d goal = Rotation2d.ZERO;

    public Turret(Supplier&lt;Pose2d&gt; robotPose)
    {
        this.robotPose = robotPose;
    }

    // Keeps the turret pointed at the scoring target
    public Command aimAtTargetCommand()
    {
        return runRepeatedly(() -&gt; {
            goal = Targeting.angleToTarget(robotPose.get(), FieldConstants.Blue.TARGET);
            // The turret's own control (Lesson 44.1) turns toward the goal
        }).named("Aim Turret At Target");
    }
}</code></pre>''',
        "speak": "The aim at target command runs repeatedly. Each time, it sets the goal from the targeting helper, using the robot's pose and the blue target constant. The turret's own control from lesson forty-four point one turns toward the goal.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Structure Is the Point</h2><ul>
      <li><span class="num">1</span><span>This turret aims at the BLUE target on both alliances: wrong for a red robot</span></li>
      <li><span class="num">2</span><span>The fix is one call from Lesson 46.4</span></li>
      <li><span class="num">3</span><span>The number 6.0, 1.0 is nowhere in the turret</span></li>
      <li><span class="num">4</span><span>Move the target once: the turret, the autonomous routine and the lights all follow</span></li>
    </ul></div>''',
        "speak": 'This turret aims at the blue target on both alliances, which is wrong for a red robot. The fix is one call from lesson forty-six point four. The structure is what matters here: the number six, one is nowhere in the turret, so when the field team moves the target, the turret, the autonomous routine and the lights all follow, because they read the same constant.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Starting Pose</div>
    <pre class="code"><code>Pose2d start = FieldConstants.Blue.Start.MIDDLE;</code></pre>''',
        "speak": 'The same goes for a starting pose. Read it from field constants by its full name.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Never Copy a Value Out</h2><ul>
      <li><span class="num">1</span><span>Never copy a value out of FieldConstants into a local number that lives on</span></li>
      <li><span class="num">2</span><span>A copy is a second source</span></li>
      <li><span class="num">3</span><span>The point of the class is that there is only one</span></li>
    </ul></div>''',
        "speak": 'Never copy a value out of field constants into a local number that lives on. A copy is a second source, and the whole point of the class is that there is only one.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 1</h2><ul>
      <li><span class="num">1</span><span>Typing the same spot in two places: a pasted 6.0, 1.0 is the bug this chapter prevents</span></li>
      <li><span class="num">2</span><span>Mixing field facts into Constants: they change on different schedules</span></li>
      <li><span class="num">3</span><span>Typing a red version of a spot: red is computed from blue (Lesson 46.4)</span></li>
      <li><span class="num">4</span><span>No unit and no system: say meters and the 2027 field system at the top</span></li>
    </ul></div>''',
        "speak": 'Common pitfalls. Typing the same spot in two places. Every use reads field constants, and a pasted six, one is the bug this chapter exists to prevent. Mixing field facts into constants, when they change on different schedules. Typing a red version of a spot, when red is computed from blue. And no unit and no system. Say meters and the twenty twenty-seven field system at the top of the file.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 2</h2><ul>
      <li><span class="num">1</span><span>Logic inside FieldConstants: numbers and names only; the rest belongs in a subsystem or helper</span></li>
      <li><span class="num">2</span><span>A guess that looks like a fact: mark it // TODO: measure</span></li>
      <li><span class="num">3</span><span>Forgetting getAngle() can be empty: use orElse, as Targeting does</span></li>
    </ul></div>''',
        "speak": 'More pitfalls. Logic inside field constants: it holds numbers and names, and anything that reads the robot or the alliance belongs in a subsystem or a helper. A guess that looks like a fact: mark an unmeasured spot with a to-do. And forgetting that get angle can be empty. A zero-length arrow has no direction, so use or else, as the targeting helper does.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways, Part 1</h2><ul>
      <li><span class="num">1</span><span>Field facts live in FieldConstants, separate from the robot's Constants</span></li>
      <li><span class="num">2</span><span>It follows Lesson 45.3: final, private constructor, public static final, ALL_CAPS, nested classes, units in names or types</span></li>
      <li><span class="num">3</span><span>Dimensions come from the layout file, tag IDs get names, spots are written for blue only, dependent numbers are derived</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Field facts live in a field constants class, separate from the robot's constants, because a new game replaces the field's numbers and leaves the robot's alone. It follows lesson forty-five point three, with nested classes and units in names or types. Dimensions come from the layout file, tag I Ds get names, spots are written for blue only, and dependent numbers are derived.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways, Part 2</h2><ul>
      <li><span class="num">1</span><span>Code that uses the constants reads them by full name and never copies a value</span></li>
      <li><span class="num">2</span><span>angleToTarget subtracts the robot's heading from the arrow's field angle, and handles an empty getAngle() with orElse</span></li>
      <li><span class="num">3</span><span>A turret that reads Blue.TARGET aims at blue on both alliances until the flip of Lesson 46.4 is added</span></li>
    </ul></div>''',
        "speak": "Code that uses the constants, a pure helper, a subsystem, a command, reads them by full name and never copies a value. Angle to target subtracts the robot's heading from the arrow's field angle, and handles an empty get angle with or else. And a turret that reads the blue target aims at blue on both alliances, until the flip of lesson forty-six point four is added.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Use your Chapter 43 project in desktop simulation, with example-field.json in src/main/deploy; do not commit</span></li>
      <li><span class="num">2</span><span>Create FieldLayout.java, FieldConstants.java and Targeting.java next to Robot.java</span></li>
      <li><span class="num">3</span><span>Print LENGTH (16.0) and MIDDLE_START_TO_PICKUP_METERS (3.5355339059327378), then the angle: Deg -146.31</span></li>
      <li><span class="num">4</span><span>Change Blue.TARGET to (6.0, 3.0) and run again: one edit moved the answer for every caller</span></li>
      <li><span class="num">5</span><span>Undo with git restore, or delete the files and lines</span></li>
    </ul></div>''',
        "speak": 'Now try it yourself. The lesson page has a checklist for your own laptop, using your chapter forty-three project in desktop simulation. Create the three classes next to the robot file, print the length, the distance and the angle, and compare them to the lesson. Then change the blue target in one place and run again: one edit in one file moves the answer for every caller. Change it back, and undo your changes when you are done.',
    },
]
