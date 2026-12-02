BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 46 &middot; Field Constants</div>
      <h1>Why Centralize Field Geometry?</h1>
      <p class="scr-sub">and the 2027 Field Coordinate System</p>
    </div>''',
        "speak": 'Every game has places that matter: where the robot starts, where it picks up, where it scores, and where the april tags are stuck to the walls. This chapter is about where those numbers live, so they are written once and agree everywhere. This first lesson gives the reason, then teaches the coordinate system all of those numbers are written in.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>A bug: one spot copied into four files</span></li>
      <li><span class="num">2</span><span>The cure: one source of truth</span></li>
      <li><span class="num">3</span><span>The 2027 field coordinate system and headings on the field</span></li>
      <li><span class="num">4</span><span>Why left and right depend on which way you face</span></li>
      <li><span class="num">5</span><span>What changed from 2026 and earlier</span></li>
    </ul></div>''',
        "speak": 'Here is the plan. First, a bug that comes from copying one spot into four files. Then the cure, one source of truth. Then the twenty twenty-seven field coordinate system, and headings on that field. Then why left and right depend on which way you face. And last, what changed from twenty twenty-six and earlier.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Same Spot, Four Copies</div>
    <pre class="code"><code>// In AutoDriveCommand
Translation2d target = new Translation2d(6.0, 1.0);

// In TurretAimCommand
double targetX = 6.0;
double targetY = 1.0;

// In LedStatus
boolean nearTarget = robot.getX() &gt; 5.0;

// In ShotSimulation
Translation2d target = new Translation2d(6.0, 1.1);</code></pre>''',
        "speak": "Picture a robot that has to aim at a scoring target. By the middle of build season, the target's position has been typed into four files: an auto drive command, a turret aim command, a status light, and a shot simulation. Look closely at the numbers.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why That Bug Is Hard to Find</h2><ul>
      <li><span class="num">1</span><span>Three of the four agree, and one has a typo</span></li>
      <li><span class="num">2</span><span>The third file holds only a number that was true when someone measured it</span></li>
      <li><span class="num">3</span><span>The field team says the target is 0.2 meters further left: someone must find every copy</span></li>
      <li><span class="num">4</span><span>Miss one: aims correctly in autonomous, misses in teleop</span></li>
    </ul></div>''',
        "speak": 'Three of the four agree, and one has a typo. The third file does not even hold the target, only a number that was true when someone measured it. When the field team re-measures and says the target is point two meters further left, a student must find every copy. Miss one, and the robot aims correctly in autonomous and misses in teleop. Every file looks right on its own.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Source of Truth</h2><ul>
      <li><span class="num">1</span><span>Every fact about the field is typed once, in one place</span></li>
      <li><span class="num">2</span><span>Everything else reads it, like the gear ratios in Lesson 45.3</span></li>
      <li><span class="num">3</span><span>Field dimensions: 16 meters long, 8 meters wide</span></li>
      <li><span class="num">4</span><span>The AprilTag layout, scoring spots, pickup spots, starting poses</span></li>
    </ul></div>''',
        "speak": 'The cure is the same as for the gear ratios in lesson forty-five point three. Every fact about the field is typed once, in one place, and everything else reads it. The facts that belong there are the field dimensions, sixteen meters long and eight meters wide, the april tag layout, scoring spots, pickup spots, and starting poses.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What the Next Lessons Build</h2><ul>
      <li><span class="num">1</span><span>46.2: how WPILib stores the tag layout</span></li>
      <li><span class="num">2</span><span>46.3: a FieldConstants class that groups all of it</span></li>
      <li><span class="num">3</span><span>46.4: the red alliance's version of any spot</span></li>
      <li><span class="num">4</span><span>First: every number is a position, and a position needs an origin and axes</span></li>
    </ul></div>''',
        "speak": "The next lessons build this. Lesson forty-six point two covers how W P I lib stores the tag layout. Lesson forty-six point three builds a field constants class that groups everything. Lesson forty-six point four shows how to get the red alliance's version of any spot. But every one of those numbers is a position, and a position means nothing until you know where the origin is, and which way the axes point.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The 2027 Field Coordinate System</h2><ul>
      <li><span class="num">1</span><span>Origin: the center of the field, on the floor</span></li>
      <li><span class="num">2</span><span>+X points toward the blue alliance wall</span></li>
      <li><span class="num">3</span><span>+Y points left when you face +X; +Z points up</span></li>
      <li><span class="num">4</span><span>Rotation is counter-clockwise positive</span></li>
      <li><span class="num">5</span><span>Heading 0 faces +X, toward the blue alliance wall</span></li>
    </ul></div>''',
        "speak": "W P I lib twenty twenty-seven defines the field's coordinate system, and every field-relative pose uses it. The origin is the center of the field, on the floor. Positive X points toward the blue alliance wall. Positive Y points left when you face positive X. Positive Z points up. Rotation is counter-clockwise positive, and a heading of zero faces positive X, toward the blue wall.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Example Field, Seen from Above</div>
    <pre class="code"><code>                           +Y
                            ^
                            |
        red wall            |            blue wall
        x = -8              |            x = +8
     +----------------------+----------------------+  y = +4
     |                      |                      |
     |                      |                      |
     |                      |                      |
 -X &lt;-----------------------O----------------------&gt; +X
     |                   (0, 0)                    |
     |                      |                      |
     |                      |                      |
     +----------------------+----------------------+  y = -4
                            |
                            v
                           -Y</code></pre>''',
        "speak": "Chapter thirty-three gave you the robot's axes. The field uses the same handedness, and twenty twenty-seven simply fixes where the origin sits and which wall positive X points at. Here is the example field, with the blue wall on the right, the usual way W P I lib draws its field images. The origin is in the middle, and X runs from the red wall to the blue wall.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Places on the Example Field (X, Y in meters)</h2><ul>
      <li><span class="num">1</span><span>Center of the field: (0, 0)</span></li>
      <li><span class="num">2</span><span>Middle of the blue alliance wall: (8, 0)</span></li>
      <li><span class="num">3</span><span>Middle of the red alliance wall: (-8, 0)</span></li>
      <li><span class="num">4</span><span>Top corner of the blue wall in the drawing: (8, 4)</span></li>
      <li><span class="num">5</span><span>Bottom corner of the red wall in the drawing: (-8, -4)</span></li>
      <li><span class="num">6</span><span>The red half has negative X; below the middle line has negative Y</span></li>
    </ul></div>''',
        "speak": 'A few places on the example field. The center is zero, zero. The middle of the blue wall is eight, zero. The middle of the red wall is negative eight, zero. The top corner of the blue wall is eight, four. The bottom corner of the red wall is negative eight, negative four. The red half has negative X, and below the middle line has negative Y. The distance from the origin to either wall is the same.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Headings on the Field</h2><ul>
      <li><span class="num">1</span><span>Facing the blue wall: heading 0 degrees</span></li>
      <li><span class="num">2</span><span>Facing the red wall: heading 180 degrees</span></li>
      <li><span class="num">3</span><span>Facing +Y, toward the top of the drawing: 90 degrees</span></li>
      <li><span class="num">4</span><span>A blue robot at its wall faces into the field: heading 180</span></li>
      <li><span class="num">5</span><span>A red robot at its wall faces into the field: heading 0</span></li>
    </ul></div>''',
        "speak": "Because heading zero faces positive X, headings are measured from facing the blue wall. Facing the blue wall is zero degrees. Facing the red wall is one hundred eighty. Facing positive Y, toward the top of the drawing, is ninety. At the start of a match a blue robot stands at the blue wall and faces into the field, so its heading is one hundred eighty. A red robot's heading is zero. Neither is wrong.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Blue and Red Start Poses</div>
    <pre class="code"><code>Pose2d blueStart = new Pose2d(7.0, 0.0, Rotation2d.fromDegrees(180.0));
Pose2d redStart = new Pose2d(-7.0, 0.0, Rotation2d.ZERO);

double blueToBlueWall = 8.0 - blueStart.getX();
double redToRedWall = redStart.getX() - (-8.0);

System.out.println("Blue start: " + blueStart);
System.out.println("Red start:  " + redStart);
System.out.println("Blue robot to the blue wall: " + blueToBlueWall + " m");
System.out.println("Red robot to the red wall:   " + redToRedWall + " m");</code></pre>
    <pre class="code"><code>Blue start: Pose2d(Translation2d(X: 7.00, Y: 0.00), Rotation2d(Rads: 3.14, Deg: 180.00))
Red start:  Pose2d(Translation2d(X: -7.00, Y: 0.00), Rotation2d(Rads: 0.00, Deg: 0.00))
Blue robot to the blue wall: 1.0 m
Red robot to the red wall:   1.0 m</code></pre>''',
        "speak": "Here are both starts as code. The blue start is at seven, zero, heading one hundred eighty degrees. The red start is at negative seven, zero, heading zero. Then the code works out each robot's distance to its own wall, and prints the poses and the distances.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What the Start Poses Show</h2><ul>
      <li><span class="num">1</span><span>Both robots start 1 meter from their own wall</span></li>
      <li><span class="num">2</span><span>The coordinates differ only by a sign</span></li>
      <li><span class="num">3</span><span>The headings differ by 180 degrees</span></li>
      <li><span class="num">4</span><span>Lesson 46.4 turns that pattern into code</span></li>
    </ul></div>''',
        "speak": 'Both robots start one meter from their own wall. The coordinates differ only by a sign, and the headings differ by one hundred eighty degrees. Lesson forty-six point four turns that pattern into code.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Left and Right Depend on Which Way You Face</h2><ul>
      <li><span class="num">1</span><span>+Y is left only when you face +X</span></li>
      <li><span class="num">2</span><span>The blue robot faces -X, so +Y is on its right</span></li>
      <li><span class="num">3</span><span>Tag 1 is at (8, 2); the blue robot is at (7, 0), heading 180</span></li>
      <li><span class="num">4</span><span>Where is the tag from the robot's seat? Use relativeTo (Lesson 33.3)</span></li>
    </ul></div>''',
        "speak": "Positive Y is left is true when you face positive X. The blue robot faces negative X, so for that robot positive Y is on its right. This catches students every year, so check it with the relative to method from lesson thirty-three point three. Tag one is at eight, two, and the blue robot is at seven, zero, heading one hundred eighty. Where is the tag from the robot's seat?",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Tag from the Robot's Seat</div>
    <pre class="code"><code>Pose2d tag = new Pose2d(8.0, 2.0, Rotation2d.ZERO);
Pose2d seenFromRobot = tag.relativeTo(blueStart);

System.out.println(seenFromRobot.getTranslation());</code></pre>
    <pre class="code"><code>Translation2d(X: -1.00, Y: -2.00)</code></pre>''',
        "speak": "The code builds the tag's pose, then asks for it relative to the blue start, and prints the translation. The answer is X negative one, Y negative two.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Answer</h2><ul>
      <li><span class="num">1</span><span>Field Y is positive, but from the robot Y is negative: the tag is on the robot's right</span></li>
      <li><span class="num">2</span><span>Robot X is negative: the tag is behind the robot, which faces away from the blue wall</span></li>
      <li><span class="num">3</span><span>Field numbers and robot numbers answer different questions</span></li>
      <li><span class="num">4</span><span>relativeTo is the bridge between them</span></li>
    </ul></div>''',
        "speak": "The tag has a positive Y on the field, yet from the robot it is at negative Y, which is on the robot's right. It is also at negative X, because the tag is behind the robot, which faces away from the blue wall. Field numbers and robot numbers answer different questions, and relative to is the bridge between them.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">2026 and Earlier Versus 2027</h2><ul>
      <li><span class="num">1</span><span>Origin: right corner of the blue wall, versus the center of the field</span></li>
      <li><span class="num">2</span><span>+X: away from the blue wall, versus toward the blue wall</span></li>
      <li><span class="num">3</span><span>+Y: left when facing +X, in both</span></li>
      <li><span class="num">4</span><span>Heading 0: faces the red wall, versus faces the blue wall</span></li>
    </ul></div>''',
        "speak": 'You will see older code, tutorials, path files and logs written for twenty twenty-six and earlier. They used a different system. The origin was the right corner of the blue wall, positive X pointed away from the blue wall, and heading zero faced the red wall. In twenty twenty-seven the origin is the center, positive X points toward the blue wall, and heading zero faces the blue wall. Positive Y points left in both.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why the Change Is Dangerous</h2><ul>
      <li><span class="num">1</span><span>2027 is the old system rotated 180 degrees, and moved to the center</span></li>
      <li><span class="num">2</span><span>Both X and Y flip direction, and so does every heading</span></li>
      <li><span class="num">3</span><span>An old pose is a valid-looking pose: wrong place, wrong direction, no crash</span></li>
      <li><span class="num">4</span><span>A pose on a dashboard or in a log does not say which system it is in</span></li>
    </ul></div>''',
        "speak": 'The new system is the old one rotated one hundred eighty degrees, and moved to the center. Both X and Y flip direction, and so does every heading. That is why the change is dangerous. An old pose is a valid-looking pose in the new system, only in the wrong place and facing the wrong way, and nothing crashes. And a pose on a dashboard or in a log does not say which system it is in.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Converting an Old Pose</h2><ul>
      <li><span class="num">1</span><span>Move it by the field's half dimensions and add 180 degrees</span></li>
      <li><span class="num">2</span><span>Field length L and width W: old pose (x, y, heading)</span></li>
      <li><span class="num">3</span><span>becomes (L / 2 - x, W / 2 - y, heading + 180 degrees)</span></li>
    </ul></div>''',
        "speak": "To bring an old pose into the new system, move it by the field's half dimensions and add one hundred eighty degrees. For a field of length L and width W, an old pose x, y, heading becomes L over two minus x, W over two minus y, and heading plus one hundred eighty degrees.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">An Old Pose in the New System</div>
    <pre class="code"><code>double length = 16.0;
double width = 8.0;

Pose2d old = new Pose2d(2.0, 1.0, Rotation2d.ZERO);
Pose2d now = new Pose2d(
    length / 2.0 - old.getX(),
    width / 2.0 - old.getY(),
    old.getRotation().plus(Rotation2d.PI));

System.out.println(now);</code></pre>
    <pre class="code"><code>Pose2d(Translation2d(X: 6.00, Y: 3.00), Rotation2d(Rads: 3.14, Deg: 180.00))</code></pre>''',
        "speak": 'Here is that conversion for our sixteen by eight field. The old pose is at two, one, facing zero. It comes out at X six, Y three, facing one hundred eighty degrees.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checking the Conversion by Eye</h2><ul>
      <li><span class="num">1</span><span>Old pose: 2 meters from the blue wall, 1 meter from its right corner, facing the red wall</span></li>
      <li><span class="num">2</span><span>New: x = 6 (2 meters from the blue wall at x = 8)</span></li>
      <li><span class="num">3</span><span>New: y = 3 (1 meter inside the corner at y = 4)</span></li>
      <li><span class="num">4</span><span>New: heading 180, facing the red wall. Everything agrees</span></li>
    </ul></div>''',
        "speak": 'The old pose was two meters from the blue wall, one meter from its right corner, facing the red wall. In the new system that spot is X six, two meters from the blue wall at eight, and Y three, one meter inside the corner at four. The robot faces the red wall, heading one hundred eighty. Everything agrees.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">You Rarely Convert by Hand</h2><ul>
      <li><span class="num">1</span><span>Find out which system older code assumes before reusing its numbers</span></li>
      <li><span class="num">2</span><span>Write a comment saying which system a file uses if there is any doubt</span></li>
      <li><span class="num">3</span><span>Treat last year's numbers as untrusted until checked against the real field</span></li>
    </ul></div>''',
        "speak": "You rarely convert by hand. When you meet older code, find out which system it assumes before you reuse its numbers, and write a comment saying which system a file's numbers use if there is any doubt. Teams that move numbers from last year's code should treat them as untrusted until they have been checked against the real field.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 1</h2><ul>
      <li><span class="num">1</span><span>Mixing the 2026 and 2027 systems: check which one a number is in, and convert it</span></li>
      <li><span class="num">2</span><span>Forgetting that heading 0 faces the blue wall: a blue start is 180, not 0</span></li>
      <li><span class="num">3</span><span>Thinking +Y is left everywhere: at the blue wall, facing the field, it is on the right</span></li>
    </ul></div>''',
        "speak": "Common pitfalls. Mixing the twenty twenty-six and twenty twenty-seven systems: check which one a number is in, and convert it. Forgetting that heading zero faces the blue wall, so a blue robot's start is one hundred eighty, not zero. And thinking positive Y is left everywhere. At the blue wall, facing the field, it is on the right.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 2</h2><ul>
      <li><span class="num">1</span><span>Typing a field number in more than one place</span></li>
      <li><span class="num">2</span><span>Assuming a dashboard knows the system: it is just numbers</span></li>
      <li><span class="num">3</span><span>Using feet: WPILib field positions are in meters</span></li>
    </ul></div>''',
        "speak": 'More pitfalls. Typing a field number in more than one place: four copies become three matching and one typo. Assuming a dashboard knows the system, when a pose sent over network tables or written to a log is just numbers. And using feet. Field positions in W P I lib are in meters, even when a drawing or a manual gives inches or feet.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways, Part 1</h2><ul>
      <li><span class="num">1</span><span>Field facts are typed once, in one place, and everything else reads them</span></li>
      <li><span class="num">2</span><span>2027: origin at the field center on the floor, +X toward the blue wall, +Y left when facing +X, +Z up, counter-clockwise positive</span></li>
      <li><span class="num">3</span><span>Heading 0 faces the blue wall: a blue start is 180, a red start is 0</span></li>
    </ul></div>''',
        "speak": 'Key takeaways. Field facts are typed once, in one place, and everything else reads them. In twenty twenty-seven the origin is the field center on the floor, positive X points toward the blue wall, positive Y is left when facing positive X, positive Z is up, and counter-clockwise is positive. Heading zero faces the blue wall, so a blue start is one hundred eighty and a red start is zero.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways, Part 2</h2><ul>
      <li><span class="num">1</span><span>+Y is left when facing +X; use relativeTo to see a spot from the robot's seat</span></li>
      <li><span class="num">2</span><span>2026 and earlier is the 2027 system rotated 180 degrees, origin at the blue wall's right corner</span></li>
      <li><span class="num">3</span><span>An old pose becomes (L / 2 - x, W / 2 - y, heading + 180 degrees)</span></li>
      <li><span class="num">4</span><span>A pose on a dashboard or in a log does not say which system it is in</span></li>
    </ul></div>''',
        "speak": "Positive Y is left when facing positive X, and relative to shows a spot from the robot's seat. The twenty twenty-six and earlier system is the new one rotated one hundred eighty degrees, with its origin at the blue wall's right corner. An old pose becomes L over two minus x, W over two minus y, and heading plus one hundred eighty. And a pose on a dashboard or in a log does not say which system it is in, so check older code and tools before trusting their numbers.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Use the scratch GeometryPlay.java file from Chapter 33; do not commit it</span></li>
      <li><span class="num">2</span><span>Paste the start-pose block, and the tag relativeTo block, and run both</span></li>
      <li><span class="num">3</span><span>Change blueStart to face 0 degrees: the tag becomes X 1.00, Y 2.00</span></li>
      <li><span class="num">4</span><span>Paste the old-to-new conversion; try the old origin and predict the answer first</span></li>
      <li><span class="num">5</span><span>Ask a mentor which system your team's older numbers use</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist to try on your own laptop, using the scratch geometry play file from chapter thirty-three. Paste in the start pose block, the tag block and the conversion block, and compare each result to the lesson. Try the old origin and predict the answer first. And ask a mentor which system your team's older numbers use.",
    },
]
