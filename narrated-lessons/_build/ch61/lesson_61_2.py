import html as _h

EYEBROW = "Ch. 61 &middot; Aiming &amp; Drive-to-Pose"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


AIM = """// The robot heading that points the mechanism at a field point
public static Rotation2d headingToAim(Translation2d robot, Translation2d target,
                                      Rotation2d mechanismDirection, Rotation2d ifOnTop)
{
    Rotation2d bearing = target.minus(robot).getAngle().orElse(ifOnTop);
    return bearing.minus(mechanismDirection);
}"""

BIND = """driver.rightTrigger().whileTrue(drive.headingLockCommand(
    () -> -driver.getLeftY(),
    () -> -driver.getLeftX(),
    () -> Aiming.headingToAim(
        drive.getPose().getTranslation(),
        AllianceFlip.apply(FieldConstants.Blue.TARGET),      // flipped now, never stored
        SHOOTER_DIRECTION,
        drive.getPose().getRotation())));"""

CAMERA = """// yawDegrees comes from one picture, headingAtCapture is the robot's heading at that picture's timestamp
public static Rotation2d headingFromCamera(Rotation2d headingAtCapture, Rotation2d cameraDirection,
                                           double yawDegrees, Rotation2d mechanismDirection)
{
    Rotation2d bearing = headingAtCapture.plus(cameraDirection).plus(Rotation2d.fromDegrees(yawDegrees));
    return bearing.minus(mechanismDirection);
}"""

HEADING_AT = """// In Drive
public Optional<Rotation2d> headingAt(double timestampSeconds)
{
    return poseEstimator.sampleAt(timestampSeconds).map(Pose2d::getRotation);
}"""

BEATS = [
    {"screen": _title("Aiming at a Target", "Which direction should heading lock hold?"),
     "speak": "Lesson sixty-one point one's heading lock holds any direction you give it. Aiming is only a question of which direction to give it: the one that points the robot's mechanism at a target. There are two ways to find that direction. One uses the robot's estimated pose and the target's known place on the field. The other uses the camera's yaw to a tag, from lesson fifty-nine point three. This lesson builds both, says when each works, and covers the part that is easy to forget: what to do when the information is old or missing."},
    {"screen": _bul("The Road Ahead", ["Which side of the robot faces the target", "Aiming from the pose", "Aiming from the camera", "Which one to use", "No target and old targets", "Moving while aiming"]),
     "speak": "Here is the plan. Which side of the robot faces the target. Aiming from the pose. Aiming from the camera. Which one to use. What to do with no target or an old one. And moving while aiming. The target is the example field's blue target, at six, one, from lesson forty-six point three, flipped for red. All the numbers are made-up examples."},
    {"screen": _bul("Which Side Faces the Target", ["A robot aims with a mechanism, which may point out of the front, back or a side", "mechanismDirection: its direction in the robot's frame (Lesson 33.1)", "Front: Rotation2d.ZERO", "Back: Rotation2d.PI", "Left side: Rotation2d.CCW_90DEG", "Depends on this year's robot: keep it in the constants (Lesson 45.3)"]),
     "speak": "A robot does not aim with its heading. It aims with a mechanism, and the mechanism may point out of the front, the back or a side. Write that as a constant, mechanism direction, which is the mechanism's direction in the robot's frame. For the front it is Rotation two D zero. For the back, Rotation two D pi. For the left side, Rotation two D counter-clockwise ninety degrees. Which one is right depends on this year's robot. Put it in the constants, never in the middle of the math."},
    {"screen": _bul("Aiming from the Pose", ["Bearing: the direction on the field of the vector from the robot to the target", "Choose the heading so that heading + mechanismDirection = bearing", "So: heading = bearing - mechanismDirection"]),
     "speak": "Aiming from the pose. The vector from the robot to the target has a direction on the field, called the bearing. The robot's heading must be chosen so that the heading plus the mechanism direction equals that bearing. So the heading to hold is the bearing minus the mechanism direction."},
    {"screen": _code("headingToAim", AIM),
     "speak": "Heading to aim gives the robot heading that points the mechanism at a field point. It takes the robot's position, the target, the mechanism direction, and what to answer if on top of the target. The bearing is the angle of target minus robot, or else that fallback. It returns the bearing minus the mechanism direction. In W P I Lib twenty twenty-seven, get angle returns an optional Rotation two D, because a zero-length vector has no direction, as in lesson forty-six point three."},
    {"screen": _bul("Robot at (3.0, -1.0), Target at (6.0, 1.0)", ["Front: heading to hold 33.7 degrees", "Back: -146.3 degrees", "Left side: -56.3 degrees", "This is a field heading to hold", "Targeting.angleToTarget (Lesson 46.3) answers another question: how far from the front NOW, which a turret needs"]),
     "speak": "On the course's code checker, with the robot at three, minus one, and the target at six, one: a front mechanism needs a heading of thirty-three point seven degrees, a back mechanism minus one hundred forty-six point three, and a left side mechanism minus fifty-six point three. This is the heading to hold, a field heading. Lesson forty-six point three's angle to target answers a different question, how far is the target from the robot's front now, which is what a turret needs."},
    {"screen": _code("Plugging It Into Heading Lock", BIND),
     "speak": "Lesson sixty-one point one's command takes a supplier, so aiming is only a different supplier. Here the right trigger, while true, runs the heading lock command. Translation still comes from the left stick. The goal supplier calls heading to aim with the robot's current position, the blue target flipped for the alliance now and never stored, the shooter direction, and the robot's own heading. It reads the pose and the alliance every loop, so the goal follows the robot as it drives."},
    {"screen": _bul("What Pose-Based Aiming Can and Cannot Do", ["Last argument: the answer if sitting on the target = own heading, meaning \"do not turn\"", "The button is a choice for this year's drivers (Lesson 57.4)", "Works anywhere on the field, with or without a tag in view", "Only as good as the pose", "0.2 m sideways pose error at 4 m = about 2.9 degrees of aim error, and the aim code cannot notice"]),
     "speak": "The last argument is what to answer if the robot is somehow sitting on the target: its own heading, which means do not turn. The button is again a choice for this year's drivers. Pose-based aiming works anywhere on the field, with or without a tag in view. Its weakness: it is only as good as the pose. A sideways pose error of zero point two meters at four meters from the target is an aim error of about two point nine degrees, and nothing in the aim code can notice it."},
    {"screen": _bul("Aiming from the Camera", ["target.getYaw(): degrees, positive to the left (Lesson 59.3)", "Check the sign on your robot: the PhotonVision doc pages do not agree", "Does not depend on odometry", "Depends on: a tag in view, the tag marking what you want to hit, the camera being where you think", "The trap is age: the picture is tens of milliseconds old (Lesson 59.1)"]),
     "speak": "Aiming from the camera. A camera can measure the angle to a tag directly: target dot get yaw, in degrees, positive to the left. Check the sign on your robot, since the PhotonVision documentation pages do not agree. It does not depend on odometry. It does depend on a tag being in view, on that tag marking the thing you want to hit, and on the camera being where you think it is. The trap is age. The yaw describes the picture, and the picture is tens of milliseconds old. The robot has already turned since then. The fix is to turn the yaw into a field heading, using the heading the robot had when the picture was taken."},
    {"screen": _code("headingFromCamera", CAMERA),
     "speak": "Heading from camera takes the heading at capture, the camera's direction, the yaw in degrees, and the mechanism direction. The yaw comes from one picture, and the heading at capture is the robot's heading at that picture's timestamp. The bearing is the heading at capture, plus the camera direction, plus the yaw as a rotation. It returns the bearing minus the mechanism direction."},
    {"screen": _code("The Heading at Capture", HEADING_AT),
     "speak": "The heading at the time of capture comes from the pose estimator's history. Pose estimator has sample at, with a timestamp in seconds, which returns an optional pose, empty when there is no history for that time. The drive subsystem can offer it as a one-line method, heading at, which returns the sampled pose's rotation. The timestamp is the result's own get timestamp seconds, from lesson fifty-nine point three. This part is text only."},
    {"screen": _bul("How Much Does It Matter?", ["Made-up simulation: a 30 degree turn", "kP = 4, yaw 100 ms old. Old yaw as today's error: 4.6 degrees overshoot, 39 loops to stay within 2 degrees", "Field heading with heading at capture: no overshoot, 27 loops", "kP = 8, yaw 200 ms old: first version swung 64 degrees past, not settled after 300 loops", "The second overshot 1.8 degrees and settled in 13", "The first version steers by a view of the past"]),
     "speak": "How much does it matter? In a made-up simulation of a thirty degree turn, with k P of four and a yaw that is one hundred milliseconds old, using the old yaw as today's error overshot by four point six degrees and took thirty-nine loops to stay within two degrees. Converting to a field heading with the heading at capture had no overshoot and took twenty-seven loops. With k P of eight and a yaw that is two hundred milliseconds old, the first version swung sixty-four degrees past and had not settled after three hundred loops, and the second overshot by one point eight degrees and settled in thirteen. The first version steers by a view of the past."},
    {"screen": _bul("Two Simplifications in headingFromCamera", ["The camera's direction is a flat angle: a tilted camera's yaw is only close to this", "It ignores that the camera is not at the robot's center; up close, that offset matters"]),
     "speak": "Two simplifications are inside heading from camera. It takes the camera's direction as a flat angle, and a tilted camera's yaw is only close to this. And it ignores that the camera is not at the robot's center. Up close, that offset matters."},
    {"screen": _bul("Which One to Use: From the Pose", ["Needs a tag in view: no", "Depends fully on the odometry and vision estimate", "Works for a target without a tag", "Error sources: pose drift, wrong layout", "Good when the target is a place on the field"]),
     "speak": "Which one to use. Aiming from the pose needs no tag in view. It depends fully on the odometry and vision estimate. It works for a target without a tag. Its error sources are pose drift and a wrong layout. It is a good choice when the target is a place on the field."},
    {"screen": _bul("Which One to Use: From the Camera's Yaw", ["Needs a tag in view: yes (at least recently)", "Depends on the estimate only for the heading history", "No use for a target without a tag", "Error sources: camera mounting, latency, wrong tag", "Good when a tag is right at what you aim at and the pose is not trusted"]),
     "speak": "Aiming from the camera's yaw needs a tag in view, at least recently. It depends on the estimate only for the heading history. It does not work for a target without a tag. Its error sources are camera mounting, latency and the wrong tag. It is a good choice when a tag is right at the thing you are aiming at, and the pose is not trusted."},
    {"screen": _bul("No Target and Old Targets", ["Check the ID: any other tag is \"no target\"", "Check the age: in this example, older than 0.25 s is too old to start a new aim", "With nothing new, keep the last goal: a field heading does not go stale while you turn", "After a few seconds with no sighting, give the driver back the rotation stick", "Never aim at zero by accident: \"heading 0\" spins the robot toward the blue wall", "Is the pose estimate still good? Lesson 61.4"]),
     "speak": "An aim command must decide what to do when it has nothing new. Check the I D: only the tag you mean to aim at counts, and any other tag is no target. Check the age: compare the robot's clock now with the result's timestamp. In this example, a result older than zero point two five seconds is too old to start a new aim. With nothing new, keep the last goal, since it is a field heading and does not go stale while you turn. After a while with no sighting, a few seconds, say, give the driver back the rotation stick instead of holding a guess. And never aim at zero by accident: a missing value that turns into heading zero spins the robot toward the blue wall. Pose-based aiming has its own freshness question, is the estimate still good? Lesson sixty-one point four covers that."},
    {"screen": _bul("Moving While Aiming", ["The goal heading changes as the robot moves; a controller that only reacts to error lags", "Made-up run: sideways at 2 m/s, about 4 m from the target: about 7 degrees behind with kP = 4, 3.5 with kP = 8", "A launched game piece also carries the robot's velocity", "\"Shooting on the move\" is beyond this chapter", "Slow down or stop before you shoot", "Report \"aimed\" only when heading error is small AND the robot is slow enough"]),
     "speak": "Moving while aiming. The driver can keep moving while the aim holds, and the goal heading changes as the robot moves. A controller that only reacts to error lags behind a moving goal. In a made-up run, a robot driving sideways at two meters per second, about four meters from the target, stayed about seven degrees behind with k P of four, and about three and a half degrees behind with k P of eight. A game piece launched from a moving robot also carries the robot's velocity. Handling both, often called shooting on the move, is beyond this chapter. For now, slow down or stop before you shoot, and only report aimed when the heading error is small and the robot is slow enough."},
    {"screen": _bul("Common Pitfalls (1)", ["Ignoring the mechanism direction", "Subtracting in the wrong order: target.minus(robot) points from the robot to the target", "Aiming at the blue target as a red robot: flip at the moment of use, never store it", "Feeding raw camera yaw to the controller"]),
     "speak": "Pitfalls. Ignoring the mechanism direction: a rear shooter aimed with its front points exactly the wrong way. Subtracting in the wrong order: target minus robot points from the robot to the target, and the other order points away. Aiming at the blue target as a red robot: flip the target at the moment of use, and never store the flipped point. And feeding raw camera yaw to the controller: an old yaw makes the robot swing past, so convert it with the heading at capture time."},
    {"screen": _bul("Common Pitfalls (2)", ["Using the heading of now with a yaw from earlier", "Treating \"no target\" as zero", "Aiming at any tag: filter by ID", "Expecting the controller to keep up with a fast moving goal"]),
     "speak": "More pitfalls. Using the heading of now with a yaw from earlier: that is the same mistake wearing a different hat. Treating no target as zero: keep the last goal, or give control back. Aiming at any tag: filter by I D. And expecting the controller to keep up with a fast moving goal. It lags, so slow down for accuracy."},
    {"screen": _bul("Key Takeaways", ["Aiming = heading lock with a computed goal: bearing minus the mechanism's direction", "Pose-based aiming works anywhere but is only as good as the pose", "Camera yaw needs a tag, and the heading at the picture's timestamp (sampleAt)", "Check the tag ID and the age; decide what happens with no target", "Flip the target for red at the moment of use", "A moving robot makes the aim lag; shooting on the move is a separate topic"]),
     "speak": "Takeaways. Aiming is heading lock with a computed goal: the bearing to the target minus the mechanism's direction on the robot. Pose-based aiming works anywhere but is only as good as the pose. Camera yaw aiming needs a tag, and must be converted to a field heading with the heading at the picture's timestamp, using sample at. Check the tag I D and the age, and decide what happens with no target. Flip the target for red at the moment of use. And a moving robot makes the aim lag; shooting on the move is a separate topic."},
    {"screen": _bul("Try It Yourself", ["In simulation; do not commit these changes", "1. Add an Aiming.java class with headingToAim", "2. Print it for (3.0, -1.0) to (6.0, 1.0) with Rotation2d.PI: about -146.31 degrees", "3. Rotation2d.ZERO: about 33.69; CCW_90DEG: about -56.31", "4. Bind the aim supplier, hold and drive: one side stays toward the target", "5. Switch the simulated alliance while holding: the robot faces the other end", "6. Undo with git restore (Lesson 30.4)"]),
     "speak": "The lesson page has steps to try in simulation. They were not run when the lesson was written, so tell a mentor if a name differs, and do not commit these changes. One: add an Aiming class with heading to aim, importing Rotation two D and Translation two D. Two: in the Robot constructor, print heading to aim for a robot at three, minus one, a target at six, one, and a back-facing mechanism. Run Simulate Robot Code, and you should see a rotation of about minus one hundred forty-six point three one degrees. Three: change the direction to zero and then to counter-clockwise ninety. You should see about thirty-three point six nine and minus fifty-six point three one degrees. Four: if your simulated drive has heading lock, bind the aim supplier shown in this lesson. Hold the button, drive around, and watch the drawn robot keep one side toward the target point. Add the target to the AdvantageScope two D Field tab if you log it. Five: switch the simulated alliance while holding the button. The robot should turn to face the other end. Six: undo your changes with git restore."},
]
