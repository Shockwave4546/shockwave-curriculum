BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 33 &middot; WPILib Geometry</div>
      <h1>Here, Facing That Way</h1>
      <p class="scr-sub">Pose2d: position plus heading, and the idea that every pose has its own axes.</p>
    </div>''',
        "speak": "A Translation two D says where something is. A Rotation two D says which way it points. A robot needs both at once. I am here, facing that way. W P I lib calls that combination a pose, and the class is Pose two D. This lesson introduces it, and the idea that makes it powerful. Every pose carries its own set of axes.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Position Plus Heading</h2><ul>
      <li><span class="num">1</span><span>A Pose2d is a Translation2d plus a Rotation2d</span></li>
      <li><span class="num">2</span><span>Build it from both, or from X, Y, and a Rotation2d</span></li>
      <li><span class="num">3</span><span>The heading must be a Rotation2d: new Pose2d(2.0, 1.0, 90.0) does not compile</span></li>
      <li><span class="num">4</span><span>Pose2d.ZERO is the origin facing along +X</span></li>
    </ul></div>''',
        "speak": "A Pose two D is a Translation two D, the position in meters, together with a Rotation two D, the heading. The heading must be a Rotation two D, not a plain number, so passing ninety as a bare number does not compile. That is the class protecting you from the degrees-or-radians question from lesson 33.1. Pose two D dot ZERO is the origin, facing along positive X.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Building a Pose2d</div>
    <pre class="code"><code><span class="t">Translation2d</span> where = <span class="k">new</span> Translation2d(<span class="n">2.0</span>, <span class="n">1.0</span>);
<span class="t">Pose2d</span> robot = <span class="k">new</span> Pose2d(where, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>));

<span class="t">Pose2d</span> samePose = <span class="k">new</span> Pose2d(<span class="n">2.0</span>, <span class="n">1.0</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>));</code></pre>''',
        "speak": "Two ways to build the same pose. First make a translation, two, one, then pass it with a Rotation two D of ninety degrees. Or give the X and Y directly, followed by the rotation. This robot is at two meters forward, one to the left, facing the positive Y direction.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Printing a Pose2d</div>
    <pre class="code"><code><span class="t">System</span>.out.<span class="me">println</span>(robot);</code></pre>
    <pre class="code"><code>Pose2d(Translation2d(X: 2.00, Y: 1.00), Rotation2d(Rads: 1.57, Deg: 90.00))</code></pre>''',
        "speak": "Read the parts back with get X, get Y, get translation, and get rotation. Printing a pose shows both parts, the translation and the rotation. A Pose two D is immutable, like the other geometry classes. There is no set X. To change a pose, make a new one.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Every Pose Is Its Own Frame</h2><ul>
      <li><span class="num">1</span><span>The frame origin is the pose position</span></li>
      <li><span class="num">2</span><span>Its +X axis points the way the pose is heading</span></li>
      <li><span class="num">3</span><span>Its +Y axis points to the pose left</span></li>
      <li><span class="num">4</span><span>A pose is not only a place to stand; it defines a coordinate frame</span></li>
    </ul></div>''',
        "speak": "Here is the idea to hold on to. A pose is not only a place to stand. It defines a coordinate frame. The frame's origin is the pose's position. Its positive X axis points the way the pose is heading. And its positive Y axis points to the pose's left.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Field Frame and Robot Frame</h2><ul>
      <li><span class="num">1</span><span>Field frame: origin at field center, +X toward the blue alliance wall</span></li>
      <li><span class="num">2</span><span>Robot frame: origin at the middle of the robot, +X ahead, +Y left</span></li>
      <li><span class="num">3</span><span>The robot frame moves and turns with the robot</span></li>
      <li><span class="num">4</span><span>Real robot code has to translate between these views</span></li>
    </ul></div>''',
        "speak": "On the field you describe the robot's pose in the field frame. The origin is the center of the field, and positive X points toward the blue alliance wall. But the robot has its own frame too. In the robot frame, the origin is the middle of the robot, positive X is straight ahead, and positive Y is to its left. It moves and turns with the robot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Which Frame Fits</h2><ul>
      <li><span class="num">1</span><span>A camera 0.3 m ahead and 0.2 m left is (0.3, 0.2) in the robot frame, always</span></li>
      <li><span class="num">2</span><span>A target the camera sees is in the camera frame</span></li>
      <li><span class="num">3</span><span>A game piece on the floor is naturally in the field frame</span></li>
      <li><span class="num">4</span><span>Pose2d is built for translating between them</span></li>
    </ul></div>''',
        "speak": "Things on the robot are naturally written in the robot frame, because they do not change as the robot drives. A camera mounted point three meters ahead and point two left is point three, point two in the robot frame, whether the robot is parked in a corner or racing downfield. A target the camera sees comes out in the camera's frame. A game piece on the floor is naturally in the field frame. Pose two D is built to translate between these views.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">relativeTo: Seeing Things from the Robot</div>
    <pre class="code"><code><span class="t">Pose2d</span> robot = <span class="k">new</span> Pose2d(<span class="n">2.0</span>, <span class="n">1.0</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>));
<span class="t">Pose2d</span> target = <span class="k">new</span> Pose2d(<span class="n">2.0</span>, <span class="n">4.0</span>, <span class="t">Rotation2d</span>.ZERO);

<span class="t">Pose2d</span> targetFromRobot = target.<span class="me">relativeTo</span>(robot);
<span class="t">System</span>.out.<span class="me">println</span>(targetFromRobot);</code></pre>
    <pre class="code"><code>Pose2d(Translation2d(X: 3.00, Y: 0.00), Rotation2d(Rads: -1.57, Deg: -90.00))</code></pre>''',
        "speak": "Target relative to robot re-describes the target as seen from the robot's frame. The robot becomes the new origin, and its heading becomes the new positive X. On the field, the robot is at two, one facing positive Y, and the target is at two, four, straight along the direction the robot faces. In the robot's frame, that reads X three, Y zero: three meters straight ahead.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Result</h2><ul>
      <li><span class="num">1</span><span>The rotation, -90 degrees, is the target heading as seen by the robot</span></li>
      <li><span class="num">2</span><span>Move the target to (5, 1): X 0.00, Y -3.00</span></li>
      <li><span class="num">3</span><span>Facing field +Y, field +X is the robot right, so Y is negative</span></li>
      <li><span class="num">4</span><span>relativeTo answers: how far ahead, and how far to the side?</span></li>
    </ul></div>''',
        "speak": "The rotation says the target's own heading, field positive X, is ninety degrees clockwise from the robot's heading, which is the robot's right. Move the target to five, one instead, and relative to gives X zero, Y negative three. Facing field positive Y, the field's positive X direction is the robot's right, so three meters toward positive X is three meters to the right. Relative to answers what a driver asks. How far ahead is it, and how far to the side?",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Distance and Turn Error</h2><ul>
      <li><span class="num">1</span><span>Aim the robot at the point (0.0, 5.0) on the field</span></li>
      <li><span class="num">2</span><span>Step 1: the arrow from the robot to the point</span></li>
      <li><span class="num">3</span><span>Step 2: its angle on the field</span></li>
      <li><span class="num">4</span><span>Step 3: subtract the robot heading to get the turn error</span></li>
    </ul></div>''',
        "speak": "Combining lessons 33.2 and 33.3 gives the numbers an aiming command needs. Suppose the robot should face the point zero, five on the field. First, the arrow from the robot to the point. Then that arrow's angle on the field. Then how far that angle is from the robot's current heading, using Rotation two D minus. That difference is the turn error.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Computing the Turn Error</div>
    <pre class="code"><code><span class="t">Translation2d</span> point = <span class="k">new</span> Translation2d(<span class="n">0.0</span>, <span class="n">5.0</span>);

<span class="t">Translation2d</span> robotToPoint = point.<span class="me">minus</span>(robot.<span class="me">getTranslation</span>());
<span class="t">Rotation2d</span> fieldAngle = robotToPoint.<span class="me">getAngle</span>().<span class="me">orElse</span>(robot.<span class="me">getRotation</span>());
<span class="t">Rotation2d</span> turnError = fieldAngle.<span class="me">minus</span>(robot.<span class="me">getRotation</span>());</code></pre>''',
        "speak": "Robot to point is the point minus the robot's translation, X negative two, Y four. The field angle is about one sixteen point five seven degrees. And the turn error prints as degrees twenty-six point five seven, so the robot must turn about twenty-six and a half degrees to the left. The or else keeps the robot's heading if the point is exactly where the robot is. The distance is get norm of robot to point, about four point four seven meters.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Same Error from the Robot Frame</div>
    <pre class="code"><code><span class="t">Pose2d</span> pointPose = <span class="k">new</span> Pose2d(point, <span class="t">Rotation2d</span>.ZERO);

<span class="t">Rotation2d</span> sameError = pointPose.<span class="me">relativeTo</span>(robot).<span class="me">getTranslation</span>().<span class="me">getAngle</span>().<span class="me">orElse</span>(<span class="t">Rotation2d</span>.ZERO);</code></pre>''',
        "speak": "You can get the same turn error from the robot's point of view. In the robot frame, straight ahead is the positive X axis, so the angle of the point's position there is the turn error. This also gives about twenty-six point five seven degrees. A Pose two D needs some rotation, so we gave the point a rotation of zero. It does not affect the position.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What You Cannot Do with Two Poses</h2><ul>
      <li><span class="num">1</span><span>A pose is a state, not an arrow</span></li>
      <li><span class="num">2</span><span>"Robot pose plus target pose" has no meaning</span></li>
      <li><span class="num">3</span><span>Pose2d has no method that adds another Pose2d</span></li>
      <li><span class="num">4</span><span>To move a pose, WPILib uses Transform2d (Lesson 33.4)</span></li>
    </ul></div>''',
        "speak": "A pose is a state, not an arrow. You can add two arrows, but robot pose plus target pose has no meaning, and Pose two D has no method that adds another Pose two D. To move a pose, W P I lib uses a different class, Transform two D, which is next in lesson 33.4.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Mixing frames: put the frame in the name (fieldToRobot, robotToCamera).</li>
      <li><span class="check">!</span>Treating robot-frame X and Y as field X and Y.</li>
      <li><span class="check">!</span>Reading relativeTo backwards: a.relativeTo(b) is a seen from b.</li>
      <li><span class="check">!</span>Passing a number where a Rotation2d is required.</li>
      <li><span class="check">!</span>Trying to add two poses.</li>
      <li><span class="check">!</span>Expecting a pose to change in place.</li>
    </ul></div>''',
        "speak": "Six pitfalls. Mixing frames. Both look the same in code, so put the frame in the variable name, like field to robot, and never add numbers from two frames. Treating robot-frame X and Y as field X and Y. Reading relative to backwards. A relative to B is A seen from B. Passing a number where a Rotation two D is required. Trying to add two poses. And expecting a pose to change in place.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>A Pose2d is a Translation2d plus a Rotation2d, and immutable.</li>
      <li><span class="check">&#10003;</span>Every pose defines a frame: origin, +X heading, +Y left.</li>
      <li><span class="check">&#10003;</span>The field frame is fixed; the robot frame moves with the robot.</li>
      <li><span class="check">&#10003;</span>target.relativeTo(robot) re-expresses the target in the robot frame.</li>
      <li><span class="check">&#10003;</span>Turn error is the arrow angle minus the robot heading.</li>
    </ul></div>''',
        "speak": "To recap. A Pose two D is a position plus a heading, and it is immutable. Every pose defines a frame, with its position as the origin, its heading as positive X, and its left as positive Y. The field frame is fixed, and the robot frame moves with the robot. Target relative to robot re-expresses the target in the robot's frame. And a turn error is the arrow's angle minus the robot's heading.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Create a Pose2d at (2.0, 1.0) facing 90 degrees and print it</span></li>
      <li><span class="num">2</span><span>Print target.relativeTo(robot) for targets at (2, 4) and (5, 1)</span></li>
      <li><span class="num">3</span><span>Set the robot heading to zero and watch the frames line up</span></li>
      <li><span class="num">4</span><span>Compute the turn error to (0, 5): about 26.57 degrees</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. You build a pose, print relative to for two different targets, line the frames up by setting the heading to zero, compute the turn error, and see that swapping the two poses changes the answer. Each step says what you should see. Next up, lesson 33.4: Transform two D.",
    },
]
