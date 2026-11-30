BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 33 &middot; WPILib Geometry</div>
      <h1>Walking from the Field to the Target</h1>
      <p class="scr-sub">Transform2d: a relative move, and how to chain frames.</p>
    </div>''',
        "speak": "Lesson 33.3 ended with a problem. You cannot add two poses. This lesson solves it with Transform two D, WPILib's class for a relative move. A transform answers questions like, where is the camera on the field, if it sits point three meters ahead of the robot? And where is the target on the field, if the camera sees it two meters in front? By chaining transforms you walk from field to robot to camera to target.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Transform2d Is</h2><ul>
      <li><span class="num">1</span><span>A translation plus a rotation, just like a pose</span></li>
      <li><span class="num">2</span><span>A pose says where something is</span></li>
      <li><span class="num">3</span><span>A transform says how to get from one pose to another</span></li>
      <li><span class="num">4</span><span>Measured in the starting pose own frame</span></li>
    </ul></div>''',
        "speak": "A Transform two D has a translation and a rotation, just like a pose. The difference is how you read it. A pose says where something is. A transform says how to get from one pose to another, measured in the starting pose's own frame. Forward one meter and turn left ninety degrees is a transform. It does not mention the field at all, so it means the same thing wherever the robot is.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Building a Transform2d</div>
    <pre class="code"><code><span class="t">Transform2d</span> forwardOne = <span class="k">new</span> Transform2d(<span class="n">1.0</span>, <span class="n">0.0</span>, <span class="t">Rotation2d</span>.ZERO);
<span class="t">Transform2d</span> fromTranslation = <span class="k">new</span> Transform2d(<span class="k">new</span> Translation2d(<span class="n">1.0</span>, <span class="n">0.0</span>), <span class="t">Rotation2d</span>.ZERO);</code></pre>''',
        "speak": "Two ways to build the same transform. Give the X, the Y, and a Rotation two D. Or pass a Translation two D and a rotation. Both mean forward one meter, no turn. Transform two D dot ZERO is the move that goes nowhere, and a transform is immutable like the other geometry classes.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Applying a Transform to a Pose</div>
    <pre class="code"><code><span class="t">Pose2d</span> robot = <span class="k">new</span> Pose2d(<span class="n">2.0</span>, <span class="n">1.0</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>));
<span class="t">Transform2d</span> forwardOne = <span class="k">new</span> Transform2d(<span class="n">1.0</span>, <span class="n">0.0</span>, <span class="t">Rotation2d</span>.ZERO);

<span class="t">Pose2d</span> moved = robot.<span class="me">plus</span>(forwardOne);
<span class="t">System</span>.out.<span class="me">println</span>(moved);</code></pre>
    <pre class="code"><code>Pose2d(Translation2d(X: 2.00, Y: 2.00), Rotation2d(Rads: 1.57, Deg: 90.00))</code></pre>''',
        "speak": "To move a pose by a transform, use plus, or its twin transform by, which does the same thing. The robot is at two, one, facing ninety degrees, and the transform says forward one meter. The result is X two, Y two, still facing ninety degrees. The robot faces field positive Y, so forward moved it along Y.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Transform Lives in the Robot Frame</h2><ul>
      <li><span class="num">1</span><span>The transform says (1.0, 0.0), but the field result moved along Y</span></li>
      <li><span class="num">2</span><span>The transform is applied in the robot frame</span></li>
      <li><span class="num">3</span><span>WPILib rotates the translation by the pose heading (rotateBy from 33.2)</span></li>
      <li><span class="num">4</span><span>Then it adds the position and adds the two rotations</span></li>
    </ul></div>''',
        "speak": "That is the point. The transform said one, zero, but the field result moved along Y, because the transform is applied in the robot's frame. W P I lib does it by rotating the transform's translation by the pose's heading, the rotate by from lesson 33.2. Then it adds that to the pose's position, and adds the two rotations.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Robot Facing 45 Degrees</div>
    <pre class="code"><code><span class="t">Pose2d</span> diagonal = <span class="k">new</span> Pose2d(<span class="n">2.0</span>, <span class="n">1.0</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">45.0</span>));
<span class="t">Pose2d</span> moved = diagonal.<span class="me">plus</span>(<span class="k">new</span> Transform2d(<span class="n">2.0</span>, <span class="n">0.0</span>, <span class="t">Rotation2d</span>.ZERO));</code></pre>''',
        "speak": "Apply a two meter forward transform to a robot that faces forty-five degrees, and forward is diagonal. The result is X three point four one, Y two point four one, still facing forty-five degrees. A move in the Y direction of the transform is a move to the robot's left. On the ninety degree robot from before, a transform of zero, point five takes it from two, one to one point five, one. That's half a meter toward field negative X.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Transform Between Two Poses</div>
    <pre class="code"><code><span class="t">Pose2d</span> a = <span class="k">new</span> Pose2d(<span class="n">1.0</span>, <span class="n">1.0</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>));
<span class="t">Pose2d</span> b = <span class="k">new</span> Pose2d(<span class="n">1.0</span>, <span class="n">3.0</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">180.0</span>));

<span class="t">Transform2d</span> aToB = b.<span class="me">minus</span>(a);
<span class="t">System</span>.out.<span class="me">println</span>(aToB);
<span class="t">System</span>.out.<span class="me">println</span>(a.<span class="me">plus</span>(aToB).<span class="me">equals</span>(b));</code></pre>
    <pre class="code"><code>Transform2d(Translation2d(X: 2.00, Y: 0.00), Rotation2d(Rads: 1.57, Deg: 90.00))
true</code></pre>''',
        "speak": "You can also build a transform from two poses. B minus A is the transform that takes you from pose A to pose B, expressed in A's frame. Here the result is X two, Y zero, turned ninety degrees. From A, which faces positive Y, pose B is two meters straight ahead and turned ninety degrees to the left. Adding the transform to A gets back exactly B, which prints true.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Compared with relativeTo</h2><ul>
      <li><span class="num">1</span><span>b.minus(a) is the transform from a to b, in a frame</span></li>
      <li><span class="num">2</span><span>new Transform2d(a, b) does the same thing</span></li>
      <li><span class="num">3</span><span>b.relativeTo(a) gives the same numbers</span></li>
      <li><span class="num">4</span><span>relativeTo returns a Pose2d; minus returns a Transform2d</span></li>
    </ul></div>''',
        "speak": "The constructor Transform two D of A, B does the same thing as B minus A. Compare this with relative to from lesson 33.3. B relative to A gives the same numbers, as a Pose two D instead of a Transform two D.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Order Matters</div>
    <pre class="code"><code><span class="t">Transform2d</span> forward = <span class="k">new</span> Transform2d(<span class="n">1.0</span>, <span class="n">0.0</span>, <span class="t">Rotation2d</span>.ZERO);
<span class="t">Transform2d</span> turn = <span class="k">new</span> Transform2d(<span class="n">0.0</span>, <span class="n">0.0</span>, <span class="t">Rotation2d</span>.CCW_90DEG);

<span class="t">Pose2d</span> forwardThenTurn = <span class="t">Pose2d</span>.ZERO.<span class="me">plus</span>(forward).<span class="me">plus</span>(turn);
<span class="t">Pose2d</span> turnThenForward = <span class="t">Pose2d</span>.ZERO.<span class="me">plus</span>(turn).<span class="me">plus</span>(forward);</code></pre>
    <pre class="code"><code>forwardThenTurn: Pose2d(Translation2d(X: 1.00, Y: 0.00), Rotation2d(Rads: 1.57, Deg: 90.00))
turnThenForward: Pose2d(Translation2d(X: 0.00, Y: 1.00), Rotation2d(Rads: 1.57, Deg: 90.00))</code></pre>''',
        "speak": "Transforms do not commute, because a transform is applied in the frame left by the one before it. Driving one meter and then turning left leaves you at one, zero. Turning left and then driving one meter leaves you at zero, one. Both end up facing ninety degrees, in different places. Transforms can be added together too, with the same ordering rule.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Camera Chain Setup</h2><ul>
      <li><span class="num">1</span><span>robotToCamera is a constant: measure it once</span></li>
      <li><span class="num">2</span><span>cameraToTarget comes from vision</span></li>
      <li><span class="num">3</span><span>fieldToRobot comes from the robot position tracking</span></li>
      <li><span class="num">4</span><span>Name each one startToEnd, as in Lesson 33.2</span></li>
    </ul></div>''',
        "speak": "Now the payoff. A camera is bolted to the robot, so robot to camera is a constant you measure once. Vision gives you the target as seen from the camera, camera to target. The robot's pose on the field, field to robot, comes from the robot's position tracking. Naming each one start to end, the chain is field, robot, camera, target.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Chaining Frames</div>
    <pre class="code"><code><span class="t">Pose2d</span> fieldToRobot = <span class="k">new</span> Pose2d(<span class="n">2.0</span>, <span class="n">1.0</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>));
<span class="t">Transform2d</span> robotToCamera = <span class="k">new</span> Transform2d(<span class="n">0.3</span>, <span class="n">0.2</span>, <span class="t">Rotation2d</span>.ZERO);
<span class="t">Transform2d</span> cameraToTarget = <span class="k">new</span> Transform2d(<span class="n">2.0</span>, -<span class="n">0.5</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">180.0</span>));

<span class="t">Pose2d</span> fieldToCamera = fieldToRobot.<span class="me">plus</span>(robotToCamera);
<span class="t">Pose2d</span> fieldToTarget = fieldToCamera.<span class="me">plus</span>(cameraToTarget);</code></pre>
    <pre class="code"><code>fieldToCamera: Pose2d(Translation2d(X: 1.80, Y: 1.30), Rotation2d(Rads: 1.57, Deg: 90.00))
fieldToTarget: Pose2d(Translation2d(X: 2.30, Y: 3.30), Rotation2d(Rads: -1.57, Deg: -90.00))</code></pre>''',
        "speak": "Field to camera is field to robot plus robot to camera. Then field to target is field to camera plus camera to target. The camera ends up at one point eight, one point three on the field. The target is two point three, three point three, facing negative ninety degrees. Read the names. The inner names cancel, and you are left with field to target.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Chain</h2><ul>
      <li><span class="num">1</span><span>The camera is 0.3 m ahead, 0.2 m left; the robot faces +Y</span></li>
      <li><span class="num">2</span><span>So on the field the camera is at (1.8, 1.3)</span></li>
      <li><span class="num">3</span><span>The target is 2 m ahead of the camera and 0.5 m to its right</span></li>
      <li><span class="num">4</span><span>180 degrees means it faces back toward the camera, like a wall tag</span></li>
    </ul></div>''',
        "speak": "The camera is point three meters ahead and point two left of the robot's center. The robot faces positive Y, so on the field the camera ends up at one point eight, one point three. The target is two meters ahead of the camera and half a meter to its right. Its rotation of one eighty degrees means it faces back toward the camera, the way a wall-mounted vision tag does.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Combining Transforms First</h2><ul>
      <li><span class="num">1</span><span>robotToCamera.plus(cameraToTarget) is robotToTarget</span></li>
      <li><span class="num">2</span><span>fieldToRobot.plus(robotToTarget) gives the same fieldToTarget</span></li>
      <li><span class="num">3</span><span>Handy when the camera mount never changes</span></li>
      <li><span class="num">4</span><span>Compute robotToTarget once per reading</span></li>
    </ul></div>''',
        "speak": "You can also combine the two transforms first. Robot to camera plus camera to target is robot to target, and field to robot plus robot to target gives the same field to target. That is handy when the camera mount never changes. Compute robot to target once per reading.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">inverse(): Going the Other Way</h2><ul>
      <li><span class="num">1</span><span>A tool may give targetToCamera when you wanted cameraToTarget</span></li>
      <li><span class="num">2</span><span>inverse() flips a transform so it goes backward</span></li>
      <li><span class="num">3</span><span>It is not just negating each number</span></li>
      <li><span class="num">4</span><span>The translation is re-expressed in the other pose frame</span></li>
    </ul></div>''',
        "speak": "Sometimes a tool gives you a transform in the opposite direction from the one you need. The camera as seen from the target, when you wanted the target as seen from the camera. Inverse flips a transform so it goes backward. It is not simply negating each number, because the translation has to be re-expressed in the other pose's frame, which inverse does for you.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Inverting a Transform</div>
    <pre class="code"><code><span class="t">Transform2d</span> aToB = <span class="k">new</span> Transform2d(<span class="n">2.0</span>, <span class="n">1.0</span>, <span class="t">Rotation2d</span>.<span class="me">fromDegrees</span>(<span class="n">90.0</span>));
<span class="t">Transform2d</span> bToA = aToB.<span class="me">inverse</span>();
<span class="t">System</span>.out.<span class="me">println</span>(bToA);</code></pre>
    <pre class="code"><code>Transform2d(Translation2d(X: -1.00, Y: 2.00), Rotation2d(Rads: -1.57, Deg: -90.00))</code></pre>''',
        "speak": "A to B is two meters ahead, one to the left, and turned left ninety degrees. Its inverse, B to A, prints X negative one, Y two, turned negative ninety. From B's point of view, A is one meter behind, two meters to the left, and turned ninety degrees to the right.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Turning Around a Vision Result</div>
    <pre class="code"><code><span class="t">Transform2d</span> cameraToTarget = targetToCamera.<span class="me">inverse</span>();</code></pre>''',
        "speak": "A vision tool might hand you target to camera. Turn it around with inverse to get camera to target, then chain as before. Applying a transform and then its inverse takes you back to the pose you started from, up to tiny rounding. WPILib also has a Twist two D, a movement along an arc that odometry classes use to update a robot's pose from wheel movement. It is not needed for this chain.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Adding in the wrong order.</li>
      <li><span class="check">!</span>Reading a transform as a field move: it is in the pose own frame.</li>
      <li><span class="check">!</span>Mixing up plus and minus between poses: b.minus(a) goes from a to b.</li>
      <li><span class="check">!</span>Negating instead of inverting.</li>
      <li><span class="check">!</span>Ignoring the result: Pose2d and Transform2d are immutable.</li>
      <li><span class="check">!</span>Chains whose names do not cancel.</li>
    </ul></div>''',
        "speak": "Six pitfalls. Adding in the wrong order, because each transform applies in the frame left by the one before. Reading a transform as a field move, when it is in the pose's own frame. Mixing up plus and minus between poses. B minus A goes from A to B. Negating instead of inverting, which breaks whenever there is a turn. Ignoring the result. And chains whose inner names do not cancel, which means something is backwards, and inverse is needed.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>A Transform2d is a relative move in the frame of the pose it is applied to.</li>
      <li><span class="check">&#10003;</span>pose.plus(transform) and pose.transformBy(transform) apply it.</li>
      <li><span class="check">&#10003;</span>b.minus(a) is the transform from a to b.</li>
      <li><span class="check">&#10003;</span>Transforms do not commute: chain them in the order of the names.</li>
      <li><span class="check">&#10003;</span>inverse() reverses a transform and re-expresses it in the other frame.</li>
    </ul></div>''',
        "speak": "To recap. A Transform two D is a relative move, in the frame of the pose it is applied to, not in field terms. Plus and transform by apply it. B minus A is the transform from A to B. Transforms do not commute, so chain them in the order of the names, field to robot, robot to camera, camera to target. And inverse reverses a transform, re-expressing it in the other frame.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Print robot.plus(forwardOne), then change the heading to zero</span></li>
      <li><span class="num">2</span><span>Compare forward-then-turn with turn-then-forward</span></li>
      <li><span class="num">3</span><span>Build the camera chain and print fieldToTarget</span></li>
      <li><span class="num">4</span><span>Swap the last two steps, and try inverse()</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. You move a pose with a transform, change the heading and watch the same transform go somewhere new, compare the two orders, build the camera chain, break it by swapping steps, and try inverse. Each step says what you should see. That finishes chapter thirty-three.",
    },
]
