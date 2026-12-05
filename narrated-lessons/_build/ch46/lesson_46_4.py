BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 46 &middot; Field Constants</div>
      <h1>The Alliance Flip</h1>
      <p class="scr-sub">Computing the red alliance's version of a spot written once for blue.</p>
    </div>''',
        "speak": 'Lesson forty-six point three wrote every field spot once, for the blue alliance. A red robot needs the same spots as seen from the red side: its target is at the other end of the field, and its starting pose faces the other way. Instead of typing a second copy, we compute the red version from the blue one. That is the alliance flip, and with the center origin it is a few sign changes.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Two kinds of field: rotated and mirrored</span></li>
      <li><span class="num">2</span><span>The flip formulas with a center origin</span></li>
      <li><span class="num">3</span><span>The AllianceFlip code, and checking it by flipping twice</span></li>
      <li><span class="num">4</span><span>Asking the Driver Station for the alliance</span></li>
      <li><span class="num">5</span><span>When to flip, and what never to flip</span></li>
      <li><span class="num">6</span><span>Testing the flip</span></li>
    </ul></div>''',
        "speak": 'Here is the plan. Two kinds of field, rotated and mirrored. The flip formulas with a center origin. The flip code, and a check by flipping twice. How to ask for the alliance. When to flip, and what never to flip. And a unit test of the flip.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Kinds of Field</h2><ul>
      <li><span class="num">1</span><span>Fields give the two alliances a fair, matching half</span></li>
      <li><span class="num">2</span><span>Rotated: red's half is blue's half turned 180 degrees about the center</span></li>
      <li><span class="num">3</span><span>Mirrored: red's half is blue's half reflected across the center line, x = 0</span></li>
      <li><span class="num">4</span><span>Upper right of the blue half: its partner is lower left (rotated) or upper left (mirrored)</span></li>
    </ul></div>''',
        "speak": "Fields are built so that the two alliances have a fair, matching half, in one of two ways. In a rotated field, red's half is blue's half turned one hundred eighty degrees about the center. A thing at the upper right of the blue half has its partner at the lower left of the red half. In a mirrored field, red's half is reflected across the center line, so the partner is at the upper left. The flip is different for each.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Which Kind Is Our Field?</h2><ul>
      <li><span class="num">1</span><span>It is a fact about the game's field, shown on the drawing in the game manual</span></li>
      <li><span class="num">2</span><span>Find one matching pair of tags: tag 1 is at (8, 2), tag 4 is at (-8, -2)</span></li>
      <li><span class="num">3</span><span>Turn (8, 2) half a turn about the center: (-8, -2). The example field is rotated</span></li>
      <li><span class="num">4</span><span>If the partner had been at (-8, 2), it would be mirrored</span></li>
      <li><span class="num">5</span><span>So FieldConstants has a one-line SYMMETRY setting: write down the kind once</span></li>
    </ul></div>''',
        "speak": 'Which one a game uses is a fact on the field drawing in the game manual. To see it yourself, find one matching pair of tags. In our example field, tag one is at eight, two, and tag four is at negative eight, negative two. Turn eight, two half a turn about the center and you get negative eight, negative two, so the example field is rotated. If the partner had been at negative eight, two, it would be mirrored. That is why field constants has a one-line symmetry setting.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Flipping with a Center Origin</h2><ul>
      <li><span class="num">1</span><span>Both flips are pure sign changes: no field length or width needed</span></li>
      <li><span class="num">2</span><span>Rotated: (-x, -y, heading + 180 degrees): a half turn flips both coordinates and turns the robot around</span></li>
      <li><span class="num">3</span><span>Mirrored: (-x, y, 180 degrees - heading): a reflection flips only X, and reflects the heading</span></li>
    </ul></div>''',
        "speak": 'In the twenty twenty-seven system the origin is the center of the field, so both flips are pure sign changes. They need no field length or width. For a blue pose x, y, heading: a rotated field gives negative x, negative y, and heading plus one hundred eighty, because a half turn flips both coordinates and turns the robot around. A mirrored field gives negative x, y, and one hundred eighty minus heading, because a reflection flips only X.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Mirrored Heading Surprises People</h2><ul>
      <li><span class="num">1</span><span>A reflection across the vertical center line turns a robot facing +X (0 degrees) into one facing -X (180)</span></li>
      <li><span class="num">2</span><span>A robot facing +Y (90) still faces +Y: 180 minus 90 is 90</span></li>
      <li><span class="num">3</span><span>So the heading is not just plus 180</span></li>
    </ul></div>''',
        "speak": 'The mirrored heading is the one that surprises people. A reflection across the vertical center line turns a robot facing positive X, zero degrees, into one facing negative X, one hundred eighty. And it leaves a robot facing positive Y, ninety degrees, still facing positive Y, because one hundred eighty minus ninety is ninety. So the heading is not just plus one hundred eighty.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The AllianceFlip Class</div>
    <pre class="code"><code>import org.wpilib.math.geometry.Pose2d;
import org.wpilib.math.geometry.Rotation2d;
import org.wpilib.math.geometry.Translation2d;

public final class AllianceFlip
{
    private AllianceFlip() {}

    public static Translation2d flip(Translation2d blue, FieldConstants.Symmetry symmetry)
    {
        return switch (symmetry)
        {
            case ROTATED -&gt; blue.unaryMinus();
            case MIRRORED -&gt; new Translation2d(-blue.getX(), blue.getY());
        };
    }

    public static Rotation2d flip(Rotation2d blue, FieldConstants.Symmetry symmetry)
    {
        return switch (symmetry)
        {
            case ROTATED -&gt; blue.plus(Rotation2d.PI);
            case MIRRORED -&gt; Rotation2d.PI.minus(blue);
        };
    }

    public static Pose2d flip(Pose2d blue, FieldConstants.Symmetry symmetry)
    {
        return new Pose2d(flip(blue.getTranslation(), symmetry), flip(blue.getRotation(), symmetry));
    }

    // The red version of a blue pose if red is true, and the pose itself if not
    public static Pose2d apply(Pose2d blue, boolean red, FieldConstants.Symmetry symmetry)
    {
        return red ? flip(blue, symmetry) : blue;
    }
}</code></pre>''',
        "speak": 'Here is the flip as code. It is a pure function: the answer depends only on the arguments, and nothing reads the robot or the Driver Station. The translation flip negates the position for rotated, and negates only X for mirrored. The rotation flip adds pi for rotated, and subtracts from pi for mirrored. The pose flip combines them, and apply returns the flipped pose if red, or the pose itself.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why a switch Expression</h2><ul>
      <li><span class="num">1</span><span>A switch expression over an enum (Lesson 5.12 and Chapter 11)</span></li>
      <li><span class="num">2</span><span>The compiler checks that both kinds of field are handled</span></li>
      <li><span class="num">3</span><span>If a third kind were added to Symmetry, the code would stop compiling</span></li>
      <li><span class="num">4</span><span>Instead of quietly doing the wrong thing</span></li>
    </ul></div>''',
        "speak": 'The switch expression over an enum, from lesson five point twelve and chapter eleven, makes the compiler check that both kinds of field are handled. If a third kind were ever added to the symmetry enum, this code would stop compiling, instead of quietly doing the wrong thing.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Flip the Blue Pickup Both Ways</div>
    <pre class="code"><code>Pose2d bluePickup = new Pose2d(6.5, -3.5, Rotation2d.fromDegrees(180.0));

System.out.println("Rotated:  " + AllianceFlip.flip(bluePickup, FieldConstants.Symmetry.ROTATED));
System.out.println("Mirrored: " + AllianceFlip.flip(bluePickup, FieldConstants.Symmetry.MIRRORED));</code></pre>
    <pre class="code"><code>Rotated:  Pose2d(Translation2d(X: -6.50, Y: 3.50), Rotation2d(Rads: -0.00, Deg: -0.00))
Mirrored: Pose2d(Translation2d(X: -6.50, Y: -3.50), Rotation2d(Rads: 0.00, Deg: 0.00))</code></pre>''',
        "speak": 'Now flip the blue pickup pose from lesson forty-six point three, at six point five, negative three point five, facing one hundred eighty degrees, both ways. The rotated flip moves it to the opposite corner. The mirrored flip moves it across the center line only, and Y stays.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Two Results</h2><ul>
      <li><span class="num">1</span><span>Rotated: X and Y both change sign</span></li>
      <li><span class="num">2</span><span>Mirrored: only X changes sign; Y stays</span></li>
      <li><span class="num">3</span><span>In both cases the robot faces the field from the red wall: heading 0</span></li>
      <li><span class="num">4</span><span>-0.00 is a tiny negative number left from adding 180 to 180 and wrapping: it is zero degrees</span></li>
      <li><span class="num">5</span><span>Compare rotations with equals, never by printed text (Lesson 33.1)</span></li>
    </ul></div>''',
        "speak": 'In both cases the robot now faces the field from the red wall, heading zero. The negative zero in the first line is a tiny negative number left over from adding one hundred eighty degrees to one hundred eighty and wrapping. It is zero degrees. This is why lesson thirty-three point one told you to compare rotations with equals, never by reading the printed text.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A One-Call Version for Rotated Fields</div>
    <pre class="code"><code>Pose2d red = bluePickup.rotateBy(Rotation2d.PI);</code></pre>''',
        "speak": 'For a rotated field there is also a one-call version, because a flip is just a half turn about the origin. Rotate by pi turns both the position and the heading about the origin, which is now the middle of the field. It gives the same pose as the rotated line above.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Keep AllianceFlip Anyway</h2><ul>
      <li><span class="num">1</span><span>rotateBy covers only rotated fields</span></li>
      <li><span class="num">2</span><span>AllianceFlip also covers a mirrored field</span></li>
      <li><span class="num">3</span><span>The team's one SYMMETRY setting decides which applies</span></li>
      <li><span class="num">4</span><span>A good check of any flip: flipping twice gives the original back, because red's red alliance is blue</span></li>
    </ul></div>''',
        "speak": "Keep the alliance flip class anyway. It also covers a mirrored field, and the team's one symmetry setting decides which applies. And a good check of any flip is that flipping twice gives the original back, because the red alliance's red alliance is blue.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Flipping Twice</div>
    <pre class="code"><code>Pose2d twice = AllianceFlip.flip(
    AllianceFlip.flip(bluePickup, FieldConstants.Symmetry.MIRRORED), FieldConstants.Symmetry.MIRRORED);

System.out.println(twice.equals(bluePickup));</code></pre>
    <pre class="code"><code>true</code></pre>''',
        "speak": 'Here is the check. Flip the pickup twice with the mirrored kind, then compare to the original with equals. It prints true.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Asking for the Alliance</h2><ul>
      <li><span class="num">1</span><span>WPILib 2027: MatchState.getAlliance() returns an Optional&lt;Alliance&gt;</span></li>
      <li><span class="num">2</span><span>Alliance.RED or Alliance.BLUE</span></li>
      <li><span class="num">3</span><span>The Optional is empty when the Driver Station has not said which alliance: for example before it connects</span></li>
      <li><span class="num">4</span><span>It needs the Driver Station's library: text only</span></li>
    </ul></div>''',
        "speak": "The flip needs to know whether the robot is red. W P I lib twenty twenty-seven reports that through match state get alliance, which returns an optional alliance. The alliance enum is red or blue. The optional is empty when the Driver Station has not said which alliance the robot is on, for example before it connects. Because this needs the Driver Station's library, this code is text only.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Adding isRed and apply</div>
    <pre class="code"><code>import org.wpilib.driverstation.Alliance;
import org.wpilib.driverstation.MatchState;

// Add to AllianceFlip. Whether we are red RIGHT NOW. If the alliance is not known yet, assume Red 1.
public static boolean isRed()
{
    return MatchState.getAlliance().orElse(Alliance.RED) == Alliance.RED;
}

public static Translation2d apply(Translation2d blue)
{
    return isRed() ? flip(blue, FieldConstants.SYMMETRY) : blue;
}

public static Pose2d apply(Pose2d blue)
{
    return apply(blue, isRed(), FieldConstants.SYMMETRY);
}</code></pre>''',
        "speak": 'Add these to the alliance flip class. Is red asks the match state, falling back to red if the alliance is unknown. The two apply methods return the red version of a blue spot if red, and the blue spot itself if not.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Decisions Inside isRed()</h2><ul>
      <li><span class="num">1</span><span>What to do when the alliance is unknown: this lesson assumes Red 1; ask your team's standard</span></li>
      <li><span class="num">2</span><span>orElse(Alliance.RED) always gives the code an answer, but it is a guess until the Driver Station reports</span></li>
      <li><span class="num">3</span><span>The answer is not stored anywhere</span></li>
      <li><span class="num">4</span><span>isRed() asks every time, so the real alliance takes over as soon as it is reported</span></li>
    </ul></div>''',
        "speak": "Two decisions are inside is red. First, what to do when the alliance is unknown. This lesson assumes red one, the red alliance and station one. Ask what your team's standard is. Or else red always gives the code an answer. It is a guess, so a blue robot gets red answers until the Driver Station reports. Second, the answer is not stored anywhere. Is red asks every time it is called, so as soon as the Driver Station reports the real alliance, the right answer takes over.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When to Flip</h2><ul>
      <li><span class="num">1</span><span>The alliance can change after the robot code starts (Lesson 33.1)</span></li>
      <li><span class="num">2</span><span>For example, when someone sets the alliance station before a match</span></li>
      <li><span class="num">3</span><span>Flip at the moment you use a spot, and never keep the result</span></li>
    </ul></div>''',
        "speak": 'Lesson thirty-three point one warned that the alliance can change after the robot code starts, for example when someone sets the alliance station in the Driver Station before a match. So the rule is: flip at the moment you use a spot, and never keep the result.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Wrong and Right</div>
    <pre class="code"><code>// Wrong: decided once, when the class loads, before the Driver Station has said anything
private static final Translation2d MY_TARGET = AllianceFlip.apply(FieldConstants.Blue.TARGET);

// Right: asked each time, so a change of alliance takes effect
Translation2d target = AllianceFlip.apply(FieldConstants.Blue.TARGET);</code></pre>''',
        "speak": 'The first line freezes whatever alliance was true at startup, before the Driver Station has said anything. The second reads the alliance when the code runs, so a change of alliance takes effect.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Turret with the Fix</div>
    <pre class="code"><code>public Command aimAtTargetCommand()
{
    return runRepeatedly(() -&gt; {
        Translation2d target = AllianceFlip.apply(FieldConstants.Blue.TARGET);

        goal = Targeting.angleToTarget(robotPose.get(), target);
    }).named("Aim Turret At Target");
}</code></pre>''',
        "speak": 'Here is the turret from lesson forty-six point three with the fix, one line. Inside the repeating command, it asks for the alliance-aware target each time, and then aims at it.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Flipping in Autonomous</h2><ul>
      <li><span class="num">1</span><span>Build the poses when the routine runs, inside the command</span></li>
      <li><span class="num">2</span><span>Not when the Robot is constructed</span></li>
      <li><span class="num">3</span><span>A routine built at startup keeps the poses of whatever alliance was set at startup</span></li>
    </ul></div>''',
        "speak": 'For an autonomous routine, the same rule means: build the poses when the routine runs, inside the command, not when the robot is constructed. A routine that was built at startup keeps the poses of whatever alliance was set at startup.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Things Are Never Flipped</h2><ul>
      <li><span class="num">1</span><span>Anything that was measured: the pose estimator's robot pose already says where the robot really is</span></li>
      <li><span class="num">2</span><span>Tag poses from the layout: it lists the tags of both alliances at their real positions</span></li>
      <li><span class="num">3</span><span>Tag 4 is on the red wall because it is on the red wall</span></li>
      <li><span class="num">4</span><span>The flip is only for things you wrote down once, for blue</span></li>
      <li><span class="num">5</span><span>Field-oriented driving: ask the same isRed() at the moment you need it</span></li>
    </ul></div>''',
        "speak": "Two things are never flipped. Anything that was measured: the robot's pose from the pose estimator already says where the robot really is, and flipping it would move the robot to the wrong end of the field. And tag poses from the layout, which lists the tags of both alliances at their real positions. The flip is only for things you wrote down once, for blue. Field-oriented driving asks the same is red question, at the moment it needs it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Testing the Flip</div>
    <pre class="code"><code>import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;
import org.wpilib.math.geometry.Pose2d;
import org.wpilib.math.geometry.Rotation2d;

class AllianceFlipTest
{
    @Test
    void rotatedFlipTurnsThePoseAHalfTurn()
    {
        Pose2d blue = new Pose2d(6.5, -3.5, Rotation2d.fromDegrees(180.0));
        Pose2d expected = new Pose2d(-6.5, 3.5, Rotation2d.ZERO);

        assertEquals(expected, AllianceFlip.flip(blue, FieldConstants.Symmetry.ROTATED));
    }

    @Test
    void flippingTwiceGivesTheOriginalBack()
    {
        Pose2d blue = new Pose2d(7.0, 2.5, Rotation2d.fromDegrees(180.0));

        for (FieldConstants.Symmetry symmetry : FieldConstants.Symmetry.values())
        {
            Pose2d twice = AllianceFlip.flip(AllianceFlip.flip(blue, symmetry), symmetry);
            assertEquals(blue, twice);
        }
    }
}</code></pre>''',
        "speak": 'Because flip is a pure function, a unit test from chapter thirty-two is cheap. One test flips the blue pickup on a rotated field and expects the half-turned pose. The other flips a start pose twice, for every kind of symmetry, and expects the original back.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Pose Equality Works in a Test</h2><ul>
      <li><span class="num">1</span><span>Pose2d compares with equals, which allows for rounding</span></li>
      <li><span class="num">2</span><span>So assertEquals(expected, actual) works on poses</span></li>
      <li><span class="num">3</span><span>A test of FieldConstants itself would load the layout file</span></li>
      <li><span class="num">4</span><span>Keep tests of pure functions like this one separate</span></li>
    </ul></div>''',
        "speak": 'Pose two d compares with equals, which allows for rounding, so assert equals works on poses. A test of field constants itself would load the layout file, so keep tests of pure functions like this one separate.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 1</h2><ul>
      <li><span class="num">1</span><span>Using the rotated formula on a mirrored field, or the reverse: check one tag pair, record it in SYMMETRY</span></li>
      <li><span class="num">2</span><span>Adding 180 degrees to a mirrored heading: it is 180 degrees minus heading</span></li>
      <li><span class="num">3</span><span>Reading the alliance once and storing it: ask every time you use a spot</span></li>
      <li><span class="num">4</span><span>Calling get() on the alliance Optional: use orElse(Alliance.RED)</span></li>
    </ul></div>''',
        "speak": 'Common pitfalls. Using the rotated formula on a mirrored field, or the reverse: check one matching pair of tags and record the answer in symmetry. Adding one hundred eighty degrees to a mirrored heading, when it is one hundred eighty minus heading. Reading the alliance once and storing it. And calling get on the alliance optional, when it is empty before the Driver Station speaks. Use or else blue.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 2</h2><ul>
      <li><span class="num">1</span><span>Flipping something that is already real: a measured pose or a layout tag</span></li>
      <li><span class="num">2</span><span>Flipping twice: the pose lands back on the blue side, with no error message</span></li>
      <li><span class="num">3</span><span>Comparing flipped poses by printed text: -0.00 and 0.00 are the same heading; use equals</span></li>
    </ul></div>''',
        "speak": 'More pitfalls. Flipping something that is already real, like a measured robot pose or a tag from the layout. Flipping twice, when a pose already flipped by one method is flipped again by the next and lands back on the blue side with no error message. And comparing flipped poses by printed text. Negative zero and zero are the same heading, so use equals.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways, Part 1</h2><ul>
      <li><span class="num">1</span><span>The flip turns a spot written for blue into red's version, so each spot is typed once</span></li>
      <li><span class="num">2</span><span>Rotated: turn blue's half 180 degrees about the center; mirrored: reflect across x = 0; SYMMETRY records which</span></li>
      <li><span class="num">3</span><span>Center origin: rotated is (-x, -y, heading + 180); mirrored is (-x, y, 180 - heading); for rotated, pose.rotateBy(Rotation2d.PI) does the same</span></li>
    </ul></div>''',
        "speak": "Key takeaways. The alliance flip turns a spot written for blue into the red alliance's version, so each spot is typed once. A rotated field turns blue's half by one hundred eighty degrees about the center. A mirrored field reflects it across the line X equals zero. Symmetry records which. With the center origin, rotated is negative x, negative y, heading plus one hundred eighty. Mirrored is negative x, y, one hundred eighty minus heading.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways, Part 2</h2><ul>
      <li><span class="num">1</span><span>A pure flip with a switch over Symmetry runs and tests anywhere; flipping twice returns the original</span></li>
      <li><span class="num">2</span><span>MatchState.getAlliance() returns an Optional&lt;Alliance&gt;, empty when the Driver Station has not said; this lesson falls back to red one and asks every time</span></li>
      <li><span class="num">3</span><span>Flip at the moment of use and never store the result; never flip a measured pose or a layout tag</span></li>
    </ul></div>''',
        "speak": 'A pure flip function with a switch over the symmetry enum can be run and unit tested anywhere, and flipping twice must return the original. Match state get alliance returns an optional, empty when the Driver Station has not said. This lesson falls back to red one and asks again every time. And flip at the moment of use and never store the result, because the alliance can change after startup. Never flip a measured pose or a tag pose from the layout.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Use your Lesson 46.3 project in desktop simulation; do not commit</span></li>
      <li><span class="num">2</span><span>Create AllianceFlip.java: the pure part first. Print the rotated and mirrored pickup flips</span></li>
      <li><span class="num">3</span><span>Set SYMMETRY to MIRRORED, add isRed and apply, and print the flipped target each loop</span></li>
      <li><span class="num">4</span><span>In the FMS window, the alliance station starts at Red 1: expect the red target. Switch to Blue 1 while it runs: the printed lines switch</span></li>
      <li><span class="num">5</span><span>Set SYMMETRY back to ROTATED; undo with git restore</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist for your own laptop, using your lesson forty-six point three project in desktop simulation. Create the alliance flip class, and print both flips of the pickup. Then add the alliance part and print the flipped target every loop. In the simulation's F M S window, switch the alliance station while it runs. The printed lines should switch, because nothing was stored. Then undo your changes.",
    },
]
