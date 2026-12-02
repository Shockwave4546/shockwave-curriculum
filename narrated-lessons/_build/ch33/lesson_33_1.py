BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 33 &middot; WPILib Geometry</div>
      <h1>Where Is the Robot, and Which Way?</h1>
      <p class="scr-sub">The field coordinate system, and Rotation2d, the class that holds an angle.</p>
    </div>''',
        "speak": "Almost everything a robot program cares about comes down to two questions. Where is something, and which way is it pointing? Autonomous paths, vision, and aiming a shooter all need one shared way to write that down. This chapter teaches W P I lib's geometry classes, and this first lesson covers the coordinate system and the class that holds an angle, Rotation two D.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>33.1: the coordinate system and Rotation2d</span></li>
      <li><span class="num">2</span><span>33.2: Translation2d, a point or an arrow in meters</span></li>
      <li><span class="num">3</span><span>33.3: Pose2d, position plus heading</span></li>
      <li><span class="num">4</span><span>33.4: Transform2d and moving between frames</span></li>
    </ul></div>''',
        "speak": "Here's the plan. This lesson is the coordinate system and Rotation two D. Lesson 33.2 is Translation two D. 33.3 is Pose two D. And 33.4 is Transform two D, which lets you walk from the field to the robot to a camera to a target.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Shared Language</h2><ul>
      <li><span class="num">1</span><span>Autonomous paths, vision, and aiming all ask: where, and which way?</span></li>
      <li><span class="num">2</span><span>The classes live in org.wpilib.math.geometry</span></li>
      <li><span class="num">3</span><span>You met Pose2d and Rotation2d as constructor examples in Lesson 4.5</span></li>
      <li><span class="num">4</span><span>Now you learn what they mean</span></li>
    </ul></div>''',
        "speak": "These classes live in the package org dot W P I lib dot math dot geometry. You saw Pose two D and Rotation two D back in lesson 4.5, as examples of constructors. Here you learn what they actually mean, and how to use them. The big benefit is that every part of the robot code, and every teammate, agrees on one way to describe a position.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">WPILib's Coordinate System</h2><ul>
      <li><span class="num">1</span><span>Looking down at the robot from above:</span></li>
      <li><span class="num">2</span><span>+X points forward, the way the robot drives</span></li>
      <li><span class="num">3</span><span>+Y points left</span></li>
      <li><span class="num">4</span><span>Counter-clockwise rotation is positive</span></li>
    </ul></div>''',
        "speak": "Look down at the robot from above. Positive X points forward, in the direction the robot drives. Positive Y points left. And counter-clockwise rotation is positive, so turning left is a positive turn, and turning right is negative. Memorize this triple: X forward, Y left, counter-clockwise positive.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Looking Down at the Robot</div>
    <pre class="code"><code>                 +X  (forward, 0 degrees)
                  ^
                  |
                  |
 +Y  &lt;------------+
 (left, +90 degrees)</code></pre>''',
        "speak": "This little drawing shows it. Positive X goes straight up the page, which is forward, and that direction is zero degrees. Positive Y goes to the left, and that direction is ninety degrees. Turning from forward toward left is the positive direction of rotation.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Same Axes Everywhere</h2><ul>
      <li><span class="num">1</span><span>Called NWU: North, West, Up</span></li>
      <li><span class="num">2</span><span>The field uses the same axes, with a fixed origin</span></li>
      <li><span class="num">3</span><span>The robot position is how far it is from that origin, along X and Y</span></li>
      <li><span class="num">4</span><span>Distances are always in meters</span></li>
    </ul></div>''',
        "speak": "This is called the N W U convention, for north, west, up. If north is straight ahead, west is to the left, and up is toward the ceiling. The field uses the same axes, with a fixed point as the origin, and the robot's position is how far it is from that point along X and Y. Distances are always in meters.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Most Common Mix-Up</h2><ul>
      <li><span class="num">1</span><span>Many people think Y is forward, like a math graph or a game map</span></li>
      <li><span class="num">2</span><span>WPILib does not</span></li>
      <li><span class="num">3</span><span>Mixing the two conventions causes bugs that take weeks to find</span></li>
      <li><span class="num">4</span><span>Settle it now: X forward, Y left, CCW positive</span></li>
    </ul></div>''',
        "speak": "Many people naturally think Y is forward, the way a graph on a math worksheet or a video game map is drawn. W P I lib does not. Mixing the two conventions is one of the most common ways to create bugs that take weeks to track down. So settle it now. X is forward, Y is left, and counter-clockwise is positive.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Angles</h2><ul>
      <li><span class="num">1</span><span>0 degrees points along +X, straight ahead</span></li>
      <li><span class="num">2</span><span>90 degrees points along +Y, to the left</span></li>
      <li><span class="num">3</span><span>180 degrees points along -X, backward</span></li>
      <li><span class="num">4</span><span>-90 degrees points along -Y, to the right</span></li>
      <li><span class="num">5</span><span>Range: -180 to 180 degrees; 180 and -180 are the same direction</span></li>
    </ul></div>''',
        "speak": "Angles are measured from the positive X axis, and they grow counter-clockwise. Zero degrees is straight ahead. Ninety degrees is to the left. One hundred eighty degrees is backward. And negative ninety degrees is to the right. A full circle is the range from negative one eighty to one eighty, and those two end values are the same direction.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where the Field Origin Goes</h2><ul>
      <li><span class="num">1</span><span>WPILib 2027: the origin is the center of the field</span></li>
      <li><span class="num">2</span><span>+X points toward the blue alliance wall, +Y points left when facing +X</span></li>
      <li><span class="num">3</span><span>2026 and earlier used a different origin, so check old numbers</span></li>
      <li><span class="num">4</span><span>Your alliance can change after the code starts, so check it again</span></li>
    </ul></div>''',
        "speak": "W P I lib twenty twenty-seven fixes the field origin for everyone. The origin is the center of the field, on the floor. Positive X points toward the blue alliance wall, and positive Y points left when you face positive X. Both alliances use the same axes. Code from twenty twenty-six and earlier used a different origin, so check old numbers. Your alliance can also change after the code starts, so check it again, not once. Chapter forty-six shows the flip for red.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Joysticks and Sensors Disagree</h2><ul>
      <li><span class="num">1</span><span>Joystick: pushing forward gives a negative Y value</span></li>
      <li><span class="num">2</span><span>So drive code puts a minus sign in front of getY()</span></li>
      <li><span class="num">3</span><span>Some gyros, like the NavX, report clockwise as positive: negate them</span></li>
      <li><span class="num">4</span><span>Continuous sensors keep counting past 180 degrees</span></li>
    </ul></div>''',
        "speak": "Not everything uses these axes. Joysticks push forward as a negative Y value, which is why drive code has minus signs in front of get Y. Some gyros, such as the Nav X, report clockwise as positive, so you negate them before handing them to W P I lib. Read the documentation, then test by turning the robot left and checking the number goes up. Continuous sensors can read one eighty-one instead of negative one seventy-nine, so make sure code and sensor agree.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Rotation2d: An Angle You Can Trust</h2><ul>
      <li><span class="num">1</span><span>Plain doubles make every method guess: degrees or radians?</span></li>
      <li><span class="num">2</span><span>Does 370 mean 370, or 10?</span></li>
      <li><span class="num">3</span><span>Rotation2d knows its angle, in any unit you ask for</span></li>
      <li><span class="num">4</span><span>It always keeps the angle between -180 and 180</span></li>
    </ul></div>''',
        "speak": "You could pass angles around as plain doubles, but then every method has to guess whether the number is degrees or radians, and whether three seventy means three seventy or ten. Rotation two D removes the guessing. It knows what angle it is, in any unit you ask for, and it always keeps the angle between negative one eighty and one eighty.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Creating and Reading a Rotation2d</div>
    <pre class="code"><code><span class="t">Rotation2d</span> facingForward = <span class="t">Rotation2d</span>.ZERO;
<span class="t">Rotation2d</span> left = <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>);
<span class="t">Rotation2d</span> alsoLeft = <span class="t">Rotation2d</span>.<span class="me">fromRadians</span>(<span class="t">Math</span>.PI / <span class="n">2.0</span>);
<span class="t">Rotation2d</span> quarterTurn = <span class="t">Rotation2d</span>.<span class="me">fromRotations</span>(<span class="n">0.25</span>);

<span class="t">double</span> degrees = left.<span class="me">getDegrees</span>();
<span class="t">double</span> radians = left.<span class="me">getRadians</span>();
<span class="t">double</span> rotations = quarterTurn.<span class="me">getRotations</span>();</code></pre>''',
        "speak": "Create one with a static factory. Rotation two D dot ZERO is facing forward. From degrees ninety is a left turn. From radians takes pi over two, and from rotations takes a quarter. Then read the angle back with get degrees, get radians, or get rotations. Left, also left, and quarter turn are all the same angle.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Printing a Rotation2d</div>
    <pre class="code"><code><span class="t">System</span>.out.<span class="me">println</span>(quarterTurn);</code></pre>
    <pre class="code"><code>Rotation2d(Rads: 1.57, Deg: 90.00)</code></pre>''',
        "speak": "Printing a Rotation two D shows both units, rounded to two decimals. A quarter turn prints as radians one point five seven, degrees ninety.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Constants and a Careful Constructor</h2><ul>
      <li><span class="num">1</span><span>Rotation2d.ZERO, CCW_90DEG, CW_90DEG, and PI (180 degrees)</span></li>
      <li><span class="num">2</span><span>Older code calls ZERO "kZero"; WPILib 2027 renamed it</span></li>
      <li><span class="num">3</span><span>new Rotation2d(90) takes radians: that is 90 radians, about 116.6 degrees</span></li>
      <li><span class="num">4</span><span>Use fromDegrees when you mean degrees</span></li>
    </ul></div>''',
        "speak": "The class has constants for common angles: ZERO, a counter-clockwise ninety degree one, a clockwise ninety degree one, and PI, which is one eighty. Older code, and the team deck this course draws on, calls the first one k Zero. W P I lib twenty twenty-seven renamed it, so you may see both. Careful with the plain constructor. New Rotation two D of ninety takes radians, so that is ninety radians, about one sixteen point six degrees.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Rotations Are Immutable</div>
    <pre class="code"><code><span class="t">Rotation2d</span> heading = <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">40.0</span>);
heading.<span class="me">plus</span>(<span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">10.0</span>));
<span class="t">System</span>.out.<span class="me">println</span>(heading);</code></pre>
    <pre class="code"><code>Rotation2d(Rads: 0.70, Deg: 40.00)</code></pre>''',
        "speak": "A Rotation two D never changes after it is created, just like a String. Here, plus computes fifty degrees, but nothing catches the result, so heading still prints forty degrees. To keep the answer, assign it, either back to heading or to a new variable.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Plus Wraps the Angle</div>
    <pre class="code"><code><span class="t">Rotation2d</span> heading = <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">170.0</span>);
<span class="t">Rotation2d</span> turned = heading.<span class="me">plus</span>(<span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">20.0</span>));
<span class="t">System</span>.out.<span class="me">println</span>(turned);</code></pre>
    <pre class="code"><code>Rotation2d(Rads: -2.97, Deg: -170.00)</code></pre>''',
        "speak": "Plus and minus combine two rotations, and the result wraps back into negative one eighty to one eighty. Turning twenty degrees left from one seventy does not give one ninety. It gives negative one seventy, which is the same direction. The same wrapping applies when you create an angle, so from degrees of four hundred is about forty.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Minus Finds the Shortest Turn</div>
    <pre class="code"><code><span class="t">Rotation2d</span> current = <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">350.0</span>);
<span class="t">Rotation2d</span> target = <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">10.0</span>);
<span class="t">Rotation2d</span> error = target.<span class="me">minus</span>(current);
<span class="t">System</span>.out.<span class="me">println</span>(error);</code></pre>
    <pre class="code"><code>Rotation2d(Rads: 0.35, Deg: 20.00)</code></pre>''',
        "speak": "Wrapping makes minus useful for the shortest turn. The robot faces three fifty degrees, which is negative ten, and should face ten. Target minus current gives a twenty degree left turn. Plain subtraction of the numbers, ten minus three fifty, says negative three forty, which sends the robot nearly all the way around the wrong way.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two More Operations</h2><ul>
      <li><span class="num">1</span><span>unaryMinus() reverses the direction of an angle</span></li>
      <li><span class="num">2</span><span>times(2.0) scales it: 30 degrees times 2 is 60 degrees</span></li>
      <li><span class="num">3</span><span>Do not compare angles with ==</span></li>
      <li><span class="num">4</span><span>Use equals, or compare doubles with a tolerance</span></li>
    </ul></div>''',
        "speak": "Two more operations. Unary minus reverses the direction of an angle. And times two scales it, so thirty degrees times two is sixty. When comparing rotations, never use double equals. That checks whether two variables hold the same object. Use equals, which treats two rotations as equal when they point the same way, within a tiny tolerance.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Comparing Rotations</div>
    <pre class="code"><code><span class="t">Rotation2d</span> a = <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>);
<span class="t">System</span>.out.<span class="me">println</span>(a == <span class="t">Rotation2d</span>.CCW_90DEG);
<span class="t">System</span>.out.<span class="me">println</span>(a.<span class="me">equals</span>(<span class="t">Rotation2d</span>.CCW_90DEG));</code></pre>
    <pre class="code"><code>false
true</code></pre>''',
        "speak": "Here the double equals check prints false, even though both angles are ninety degrees, because they are different objects. Equals prints true. If you compare the doubles from get degrees instead, expect tiny rounding differences, like thirty-nine point nine nine nine nine, so use a tolerance, the same idea as the delta in a J Unit assert equals from chapter thirty-two.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Thinking +Y is forward: WPILib has +X forward, +Y left.</li>
      <li><span class="check">!</span>Passing degrees to the plain constructor: it takes radians.</li>
      <li><span class="check">!</span>Ignoring the result of plus or minus: Rotation2d is immutable.</li>
      <li><span class="check">!</span>Subtracting angles as plain numbers: use Rotation2d.minus.</li>
      <li><span class="check">!</span>Feeding a clockwise-positive gyro straight into WPILib.</li>
      <li><span class="check">!</span>Using == to compare rotations.</li>
    </ul></div>''',
        "speak": "Six pitfalls. Thinking Y is forward. Passing degrees to the plain constructor, which takes radians. Ignoring the result of plus or minus, because rotations are immutable. Subtracting angles as plain numbers, which ignores wrapping. Feeding a clockwise-positive gyro straight into W P I lib without negating it. And using double equals to compare rotations.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>X forward, Y left, counter-clockwise positive, distances in meters.</li>
      <li><span class="check">&#10003;</span>The 2027 field origin is the center of the field; +X points toward the blue wall.</li>
      <li><span class="check">&#10003;</span>Joysticks and some gyros use different conventions; flip them.</li>
      <li><span class="check">&#10003;</span>Rotation2d holds an angle in any unit and wraps it to -180..180.</li>
      <li><span class="check">&#10003;</span>It is immutable: plus, minus, unaryMinus, times return new objects.</li>
    </ul></div>''',
        "speak": "To recap. W P I lib uses X forward, Y left, counter-clockwise positive, in meters. In 2027 the field origin is the center of the field, with positive X toward the blue alliance wall. Joysticks and some gyros disagree, so flip their values. Rotation two D holds an angle in any unit and wraps it. And it is immutable, so plus, minus, and times return new objects, and target minus current gives the shortest turn.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Create GeometryPlay.java in your robot project; do not commit it</span></li>
      <li><span class="num">2</span><span>Print Rotation2d.fromDegrees(90.0)</span></li>
      <li><span class="num">3</span><span>Compare new Rotation2d(90) with fromDegrees(90.0)</span></li>
      <li><span class="num">4</span><span>Try plus and minus, the immutability trap, and == against equals</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. You create a scratch file in your robot project, print a few rotations, and see the radians trap, the wrapping, the shortest turn, and the equals check for yourself. Each step says what you should see. Next up, lesson 33.2: Translation two D.",
    },
]
