BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 33 &middot; WPILib Geometry</div>
      <h1>Points and Arrows</h1>
      <p class="scr-sub">Translation2d: a position or a displacement, in meters.</p>
    </div>''',
        "speak": "Lesson 33.1 gave you the axes and the angle class. This lesson adds the other half of where is it. Translation two D is WPILib's class for a point or an arrow on the floor, measured in meters. The distance to a scoring target, the offset of a camera from the robot's center, the displacement between two waypoints. All of them are Translation two D objects.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Class, Two Ways to Read It</h2><ul>
      <li><span class="num">1</span><span>A Translation2d holds an X value and a Y value</span></li>
      <li><span class="num">2</span><span>As a point: where something is, measured from the origin</span></li>
      <li><span class="num">3</span><span>As a vector: how far to move, and in which direction</span></li>
      <li><span class="num">4</span><span>X is forward, Y is left, both in meters</span></li>
    </ul></div>''',
        "speak": "A Translation two D holds an X value and a Y value, and you can read the same two numbers in two ways. As a point, where something is, measured from the origin. Or as a vector, an arrow showing how far to move and in which direction. The point three, four is also the arrow starting at the origin and ending there. A good variable name tells the reader which one you mean.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Creating and Reading One</div>
    <pre class="code"><code><span class="t">Translation2d</span> point = <span class="k">new</span> Translation2d(<span class="n">3.0</span>, <span class="n">4.0</span>);

<span class="t">double</span> x = point.<span class="me">getX</span>();
<span class="t">double</span> y = point.<span class="me">getY</span>();
<span class="t">double</span> length = point.<span class="me">getNorm</span>();</code></pre>''',
        "speak": "Build one from an X and a Y. Then get X and get Y read the two numbers. Get norm is the length of the arrow, its straight-line distance from the origin. That's the Pythagorean theorem, which W P I lib does for you. For three, four, the norm is five.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Printing a Translation2d</div>
    <pre class="code"><code><span class="t">System</span>.out.<span class="me">println</span>(point);</code></pre>
    <pre class="code"><code>Translation2d(X: 3.00, Y: 4.00)</code></pre>''',
        "speak": "Printing the object shows both values with two decimals. X three point zero zero, Y four point zero zero.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">From a Distance and an Angle</div>
    <pre class="code"><code><span class="t">Translation2d</span> ahead = <span class="k">new</span> Translation2d(<span class="n">2.0</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>));</code></pre>''',
        "speak": "You can also build one from a distance and an angle, which is handy for two meters in this direction. Two meters at ninety degrees is two meters toward positive Y, which prints as X zero, Y two. And Translation two D dot ZERO is the origin.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Distance Between Two Points</div>
    <pre class="code"><code><span class="t">Translation2d</span> robot = <span class="k">new</span> Translation2d(<span class="n">1.0</span>, <span class="n">1.0</span>);
<span class="t">Translation2d</span> target = <span class="k">new</span> Translation2d(<span class="n">4.0</span>, <span class="n">5.0</span>);

<span class="t">double</span> distance = robot.<span class="me">getDistance</span>(target);</code></pre>''',
        "speak": "To find the distance between two points, ask one of them. The robot at one, one and the target at four, five are three meters apart in X and four in Y, so get distance returns five.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Direction With getAngle</div>
    <pre class="code"><code><span class="t">Translation2d</span> arrow = <span class="k">new</span> Translation2d(<span class="n">3.0</span>, <span class="n">4.0</span>);

<span class="t">Optional</span>&lt;<span class="t">Rotation2d</span>&gt; angle = arrow.<span class="me">getAngle</span>();
<span class="t">System</span>.out.<span class="me">println</span>(angle);
<span class="t">System</span>.out.<span class="me">println</span>(<span class="t">Translation2d</span>.ZERO.<span class="me">getAngle</span>());</code></pre>
    <pre class="code"><code>Optional[Rotation2d(Rads: 0.93, Deg: 53.13)]
Optional.empty</code></pre>''',
        "speak": "The direction of an arrow comes from get angle, measured counter-clockwise from positive X. It returns an Optional of Rotation two D, not a plain one, because an arrow of length zero points nowhere. This is the Optional from chapter twenty-four in a real W P I lib method. For three, four it holds fifty-three degrees. For ZERO, it prints Optional dot empty.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Handling the Empty Case</div>
    <pre class="code"><code><span class="t">Rotation2d</span> direction = arrow.<span class="me">getAngle</span>().<span class="me">orElse</span>(<span class="t">Rotation2d</span>.ZERO);</code></pre>''',
        "speak": "Handle the empty case the way chapter twenty-four taught, for example with or else. If the arrow has no angle, you get Rotation two D dot ZERO instead. Optional lives in java dot util, so add an import for it when you write the type out.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Arithmetic on Translations</div>
    <pre class="code"><code><span class="t">Translation2d</span> a = <span class="k">new</span> Translation2d(<span class="n">1.0</span>, <span class="n">2.0</span>);
<span class="t">Translation2d</span> b = <span class="k">new</span> Translation2d(<span class="n">3.0</span>, <span class="n">1.0</span>);

<span class="t">Translation2d</span> sum = a.<span class="me">plus</span>(b);
<span class="t">Translation2d</span> difference = <span class="k">new</span> Translation2d(<span class="n">5.0</span>, <span class="n">4.0</span>).<span class="me">minus</span>(a);
<span class="t">Translation2d</span> doubled = <span class="k">new</span> Translation2d(<span class="n">2.0</span>, <span class="n">2.5</span>).<span class="me">times</span>(<span class="n">2.0</span>);
<span class="t">Translation2d</span> halved = <span class="k">new</span> Translation2d(<span class="n">2.0</span>, <span class="n">2.5</span>).<span class="me">div</span>(<span class="n">2.0</span>);
<span class="t">Translation2d</span> flipped = a.<span class="me">unaryMinus</span>();</code></pre>
    <pre class="code"><code>sum:        Translation2d(X: 4.00, Y: 3.00)
difference: Translation2d(X: 4.00, Y: 2.00)
doubled:    Translation2d(X: 4.00, Y: 5.00)
halved:     Translation2d(X: 1.00, Y: 1.25)
flipped:    Translation2d(X: -1.00, Y: -2.00)</code></pre>''',
        "speak": "All of these return a new Translation two D, and the originals never change. A plus B adds the arrows. Minus subtracts. Times and div scale an arrow by a plain number. And unary minus flips both signs. The five printed results, each labeled here, are sum four, three. Difference four, two. Doubled four, five. Halved one, one point two five. And flipped negative one, negative two.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Each Operation Means</h2><ul>
      <li><span class="num">1</span><span>plus adds the arrows tip to tail; the order does not matter</span></li>
      <li><span class="num">2</span><span>minus is the arrow from the second one to the first</span></li>
      <li><span class="num">3</span><span>times and div scale the arrow; a negative factor flips it</span></li>
      <li><span class="num">4</span><span>unaryMinus points the arrow the opposite way</span></li>
    </ul></div>''',
        "speak": "Plus adds arrows tip to tail, and the order does not matter. Minus is the arrow from the second one to the first. So target minus robot is the arrow that starts at the robot and ends at the target. Times and div scale the arrow by a plain number, keeping the direction, and a negative factor flips it. Unary minus points the arrow the opposite way.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Moving a Quarter of the Way</div>
    <pre class="code"><code><span class="t">Translation2d</span> start = <span class="k">new</span> Translation2d(<span class="n">0.0</span>, <span class="n">0.0</span>);
<span class="t">Translation2d</span> goal = <span class="k">new</span> Translation2d(<span class="n">8.0</span>, <span class="n">4.0</span>);

<span class="t">Translation2d</span> quarterWay = start.<span class="me">plus</span>(goal.<span class="me">minus</span>(start).<span class="me">times</span>(<span class="n">0.25</span>));</code></pre>''',
        "speak": "A common pattern combines them. To move one quarter of the way from a start point to a goal, take the arrow between them, goal minus start, scale it by point two five, and add it to the start. From zero, zero toward eight, four, this gives X two, Y one.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Rotating a Translation</div>
    <pre class="code"><code><span class="t">Translation2d</span> shooterOffset = <span class="k">new</span> Translation2d(<span class="n">0.5</span>, <span class="n">0.0</span>);
<span class="t">Rotation2d</span> heading = <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>);

<span class="t">Translation2d</span> offsetOnField = shooterOffset.<span class="me">rotateBy</span>(heading);</code></pre>''',
        "speak": "Rotate by turns the arrow counter-clockwise about the origin by a Rotation two D. It is the key to moving between the robot's point of view and the field's. A shooter mounted half a meter ahead of center is point five, zero in the robot's own terms, wherever the robot is. If the robot faces ninety degrees, ahead means toward positive Y, so the field offset is X zero, Y point five.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Name Your Arrows</div>
    <pre class="code"><code><span class="t">Translation2d</span> robotToCamera = <span class="k">new</span> Translation2d(<span class="n">0.3</span>, <span class="n">0.2</span>);
<span class="t">Translation2d</span> cameraToTarget = <span class="k">new</span> Translation2d(<span class="n">2.7</span>, <span class="n">3.8</span>);

<span class="t">Translation2d</span> robotToTarget = robotToCamera.<span class="me">plus</span>(cameraToTarget);</code></pre>''',
        "speak": "Geometry bugs usually come from adding the wrong arrows. A habit that prevents most of them is naming every Translation two D start to end. Robot to camera plus camera to target gives robot to target. The inner names cancel. The result is X three, Y four, and its norm is five.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checking the Names</h2><ul>
      <li><span class="num">1</span><span>The inner names must match: robotToCamera + cameraToTarget</span></li>
      <li><span class="num">2</span><span>Mismatched names, like robotToCamera + robotToTarget, add the wrong arrows</span></li>
      <li><span class="num">3</span><span>Going backwards: robotToTarget.minus(robotToCamera) is cameraToTarget</span></li>
      <li><span class="num">4</span><span>Plain addition needs both arrows along the same axes</span></li>
    </ul></div>''',
        "speak": "If the inner names do not match, such as adding robot to camera to robot to target, you are adding the wrong arrows, and the names tell you so. Going backwards works the same way. Robot to target minus robot to camera gives camera to target again. One condition hides in this example. Plain addition only works when both arrows are written along the same axes. When the camera points a different way, one arrow must be rotated first, which lesson 33.4 handles.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Comparing Translations</h2><ul>
      <li><span class="num">1</span><span>equals is true when X and Y both match within a tiny tolerance</span></li>
      <li><span class="num">2</span><span>(0.1 + 0.2, 0.0) equals (0.3, 0.0), even though 0.1 + 0.2 is not exactly 0.3</span></li>
      <li><span class="num">3</span><span>== only asks whether two variables hold the same object</span></li>
    </ul></div>''',
        "speak": "Equals on two translations is true when both X and Y match within a tiny tolerance. So zero point one plus zero point two, compared with zero point three, is true, even though that sum is not exactly zero point three in a double. The double equals operator, as always, only asks whether two variables hold the same object.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Using inches or feet: a Translation2d is in meters.</li>
      <li><span class="check">!</span>Subtracting in the wrong order: a.minus(b) points from b to a.</li>
      <li><span class="check">!</span>Ignoring the result: Translation2d is immutable.</li>
      <li><span class="check">!</span>Calling get() on an empty getAngle().</li>
      <li><span class="check">!</span>Adding arrows written in different frames.</li>
      <li><span class="check">!</span>Forgetting that rotateBy turns around the origin.</li>
    </ul></div>''',
        "speak": "Six pitfalls. Using inches or feet, when everything is in meters. Subtracting in the wrong order. A minus B points from B to A. Ignoring the result, since translations are immutable. Calling get on an empty get angle, which throws an exception. Adding arrows written in different frames. And forgetting that rotate by turns around the origin, so it moves a position along a circle rather than spinning an object in place.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>A Translation2d is a point or arrow in meters; getX, getY, getNorm read it.</li>
      <li><span class="check">&#10003;</span>getDistance measures between two; getAngle returns an Optional.</li>
      <li><span class="check">&#10003;</span>plus, minus, times, div, unaryMinus each return a new Translation2d.</li>
      <li><span class="check">&#10003;</span>rotateBy turns an arrow counter-clockwise about the origin.</li>
      <li><span class="check">&#10003;</span>Name arrows startToEnd so chains can be checked by reading the names.</li>
    </ul></div>''',
        "speak": "To recap. A Translation two D is a point or an arrow in meters. Get distance measures between two, and get angle gives the direction as an Optional that is empty for a zero-length arrow. Plus, minus, times, div, and unary minus each return a new Translation two D. Rotate by turns an arrow counter-clockwise, which turns a robot-relative offset into a field-relative one. And name arrows start to end.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Reuse GeometryPlay.java and import Translation2d</span></li>
      <li><span class="num">2</span><span>Print a point, its norm, and its angle</span></li>
      <li><span class="num">3</span><span>Rotate (0.5, 0.0) by 90 degrees, then predict 180</span></li>
      <li><span class="num">4</span><span>Chain robotToCamera and cameraToTarget</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Using the same scratch file, you print a point and its length, check the Optional angle, measure a distance, rotate an offset, and chain two arrows. Each step says what you should see. Next up, lesson 33.3: Pose two D.",
    },
]
