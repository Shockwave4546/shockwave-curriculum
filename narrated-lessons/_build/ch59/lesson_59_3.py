import html as _h

EYEBROW = "Ch. 59 &middot; PhotonVision"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


CAMERA = """import org.photonvision.PhotonCamera;

PhotonCamera camera = new PhotonCamera("front");     // "front" is an example nickname"""

RESULTS = """import java.util.List;
import org.photonvision.targeting.PhotonPipelineResult;

List<PhotonPipelineResult> results = camera.getAllUnreadResults();   // call ONCE per loop

for (PhotonPipelineResult result : results)
{
    // each result is one frame, in order
}"""

SAFE = """for (PhotonPipelineResult result : camera.getAllUnreadResults())
{
    double capturedAt = result.getTimestampSeconds();

    if (!result.hasTargets())
    {
        continue;                                // an empty frame: nothing to read
    }

    for (PhotonTrackedTarget target : result.getTargets())
    {
        // read one target
    }
}"""

READER_A = """public class TagReader
{
    private static final double MAX_AMBIGUITY = 0.2;          // PhotonVision's advice

    private final PhotonCamera camera;

    public TagReader(String cameraName)
    {
        camera = new PhotonCamera(cameraName);
    }"""

READER_B = """    // Call once per loop.
    public void periodic()
    {
        Logger.recordOutput("Vision/Connected", camera.isConnected());

        List<PhotonPipelineResult> results = camera.getAllUnreadResults();
        Logger.recordOutput("Vision/ResultsThisLoop", results.size());"""

READER_C = """        for (PhotonPipelineResult result : results)
        {
            double capturedAt = result.getTimestampSeconds();

            for (PhotonTrackedTarget target : result.getTargets())
            {
                double ambiguity = target.getPoseAmbiguity();
                boolean usable = ambiguity >= 0.0 && ambiguity <= MAX_AMBIGUITY;
                // ... keep (capturedAt, target.getFiducialId(), target.getBestCameraToTarget())
                //     for the next stage if usable
            }
        }
    }
}"""

BEATS = [
    {"screen": _title("Reading Results from Code", "PhotonLib turns what the coprocessor found into Java objects"),
     "speak": "The coprocessor finds tags and sends what it found to the robot. PhotonLib, the library the robot project adds as a vendor dependency, turns what arrives into ordinary Java objects. This lesson shows the classes you read from: the camera, the result of one frame, and the targets inside it. It spends most of its time on three habits that decide whether vision code is safe: reading each result exactly once, treating no target as an ordinary answer, and keeping each result's timestamp."},
    {"screen": _bul("Text Only, and the Road Ahead", ["All the PhotonLib code here is text only: the course's code checker cannot run it", "Checked against PhotonLib's source, not run on a camera", "The camera, reading once per loop, one result, one target", "The timestamp, NetworkTables under the hood, a complete reader"]),
     "speak": "All the PhotonLib code in this chapter is text only. It needs PhotonLib and W P I Lib's native libraries, so the course's code checker cannot run it, and it was checked against PhotonLib's source, not run on a camera. The vendor library's names are real; the camera name, the team's loop and the numbers are examples. Here is the plan: the camera, reading results once per loop, one result, one target, the timestamp, NetworkTables under the hood, and then a complete reader. Lesson fifty-nine point four puts this reading behind an I O interface."},
    {"screen": _code("The Camera", CAMERA),
     "speak": "A PhotonCamera is the robot code's handle for one camera on the coprocessor. It is built with the camera's nickname, the unique name given in the PhotonVision interface, from lesson fifty-nine point two. Here the nickname is front, which is an example."},
    {"screen": _bul("A Wrong Name Fails Silently", ["A string that differs from the nickname, even by a capital letter: built without complaint, and NOTHING ever arrives", "The first thing to check when no data comes", "The first PhotonCamera also starts a small time-sync server on the robot", "The camera reports itself disconnected, as a dashboard alert, when its coprocessor stops sending", "camera.isConnected() answers the same question in code"]),
     "speak": "If the string differs from the nickname, even by a capital letter, the camera object is built without complaint and nothing ever arrives. That is the first thing to check when no data comes. Two more facts from the source. Constructing the first PhotonCamera also starts a small time-sync server on the robot, which is how the coprocessor's clock is brought into agreement with the robot's, and the timestamps below depend on it. And the camera reports itself disconnected, as a dashboard alert, when its coprocessor stops sending. Camera dot is connected answers the same question in code."},
    {"screen": _bul("Results Do Not Match the Loop", ["The coprocessor makes a result for every frame, at the camera's rate: for example 30 or 60 a second", "The robot loop runs 50 times a second", "A slow camera gives some loops no result; a fast one gives some loops two", "PhotonLib uses a queue"]),
     "speak": "The coprocessor produces a result for every frame it processes, at the camera's rate, for example thirty or sixty per second, and the robot loop runs fifty times a second. The two are not in step: a slow camera gives some loops no result, and a fast one gives some loops two. PhotonLib handles this with a queue."},
    {"screen": _code("Reading Results: Once per Loop", RESULTS),
     "speak": "Each call to get all unread results returns every result that arrived since the last call, oldest first, and empties the queue. The comment says it: call once per loop. Then a for loop walks the results, and each result is one frame, in order."},
    {"screen": _bul("The Once-per-Loop Rule", ["Call it exactly once per loop: a second call returns different, probably empty, results", "The queue holds at most 20 results; call often enough that old ones are not discarded", "The list is often EMPTY: a normal answer, not an error", "Older examples call getLatestResult(): deprecated for removal. It returns only the newest, so it can MISS results or return the SAME one twice", "Use getAllUnreadResults()"]),
     "speak": "The library's own documentation says to call it exactly once per loop: a second call in the same loop returns different, probably empty, results, so the first caller gets everything and the second gets nothing. The queue holds at most twenty results, so the call must also be made often enough that old results are not discarded. The list is often empty: that is a normal answer, not an error. You will see older examples, including some of PhotonVision's own documentation pages, that call get latest result. In the PhotonLib source it is marked deprecated for removal, with the reason given: it returns only the most recent result, so it can miss results, when two frames arrived in one loop and the first is lost, or return the same one twice, when there is no new frame this loop. Use get all unread results."},
    {"screen": _bul("One Result: PhotonPipelineResult", ["hasTargets(): true if at least one target was found", "getTargets(): a copy of the target list, in the sort mode set in the interface", "getBestTarget(): the first target, or null if there are none", "getTimestampSeconds(): when the frame was CAPTURED, in the robot's clock", "getMultiTagResult(): an Optional with the combined solution of all tags (Lesson 59.2); empty if MultiTag is off or there is nothing to combine"]),
     "speak": "A PhotonPipelineResult is everything the coprocessor found in one frame. Has targets is true if at least one target was found. Get targets gives a copy of the list of targets, in the order of the sort mode set in the interface. Get best target gives the first target of that list, or null if there are none. Get timestamp seconds gives when the frame was captured, in seconds, in the robot's clock. And get multi tag result gives an Optional with the combined solution of all the tags, from lesson fifty-nine point two. It is empty if MultiTag is off or there is nothing to combine."},
    {"screen": _code("The Safe Way to Read a Result", SAFE),
     "speak": "The safe way to read a result starts with has targets. Each frame, grab the capture time first. Then, if the result has no targets, continue: an empty frame, nothing to read. Otherwise loop over the targets and read one target at a time."},
    {"screen": _bul("Never Use a Null Target", ["getBestTarget() returns null when there is nothing; the library prints a warning with a stack trace the first time", "A null used as a target is a NullPointerException (Lesson 51.2)", "The classic vision crash: the first time the camera sees nothing, often the first loop on a bench", "Check first, every time; prefer looping over getTargets(), which is simply empty"]),
     "speak": "Get best target returns null when there is nothing, and the library prints a warning with a stack trace the first time it happens. It tells you to check has targets first. A null used as a target is a NullPointerException, from lesson fifty-one point two, the classic vision crash. It happens the first time the camera sees nothing, which on a bench is often the first loop. Check first, every time, and prefer looping over get targets, which is simply empty."},
    {"screen": _bul("One Target: PhotonTrackedTarget (1)", ["getFiducialId(): the tag's ID, or -1 if not a tag", "getYaw(): degrees, positive to the LEFT, from the middle of the picture", "getPitch(): degrees, positive up", "getArea(): how much of the picture the target fills, 0 to 100 percent"]),
     "speak": "A PhotonTrackedTarget is one thing found in the frame. For an AprilTag these are the fields worth knowing. Get fiducial I D is the tag's I D, or minus one if the target is not a tag. Get yaw is in degrees, positive to the left, from the middle of the picture, according to the library's own documentation of the field. Get pitch is in degrees, positive up. And get area is how much of the picture the target fills, as a percentage from zero to one hundred."},
    {"screen": _bul("One Target: PhotonTrackedTarget (2)", ["getPoseAmbiguity(): how unsure the solver is, 0 to 1; -1 means INVALID", "getBestCameraToTarget(): a Transform3d, where the tag is relative to the camera, in the solver's best solution", "getAlternateCameraToTarget(): the other, ambiguous solution", "getDetectedCorners(): the four corners of the tag in the picture, in pixels", "Camera frame: X forward out of the lens, Y left, Z up"]),
     "speak": "Get pose ambiguity is how unsure the solver is, from zero to one, and minus one means invalid. Get best camera to target is a Transform3d: where the tag is, relative to the camera, in the solver's best solution. Get alternate camera to target is the other, ambiguous solution. And get detected corners gives the four corners of the tag in the picture, in pixels. The first group, ID, yaw, pitch and area, is the aim answer of lesson fifty-nine point one. The two transforms are the where is the robot answer. A Transform3d is a three D version of the Transform2d of lesson thirty-three point four: a move in X, Y and Z and a rotation. The camera's own frame is the same shape as the robot's: X forward out of the lens, Y to the left, Z up. Turning the tag is three meters ahead and zero point four meters to my left into a robot pose is the work of the next chapter, AprilTags and Pose."},
    {"screen": _bul("Pose Ambiguity", ["A flat tag seen nearly head-on fits two 3D positions almost equally well; the pose can FLIP from frame to frame", "The number is the ratio of the two solutions' errors: near 0, one is clearly better; near 1, equally good", "Docs: reject poses with ambiguity above 0.2", "Best defenses: cameras at oblique angles, and MultiTag (Lesson 60.1)", "-1 means invalid; a filter testing only ambiguity &lt;= 0.2 would ACCEPT -1", "The Coding exercise writes the correct test"]),
     "speak": "Two of these fields need care. First, pose ambiguity. A flat tag seen nearly head-on fits two different three D positions almost equally well, and the solver can pick the wrong one, so the pose appears to flip from frame to frame. The ambiguity number is the ratio of the two solutions' errors: near zero means one answer is clearly better, near one means they are equally good. PhotonVision's docs say to reject poses whose ambiguity is above zero point two, and PhotonLib's own comment says numbers above zero point two are likely ambiguous. The best defenses are cameras mounted at oblique angles and MultiTag, which combines tags and removes most of the problem, as lesson sixty point one explains. A value of minus one means the number is invalid, the target is not a tag, for example, and a filter that tests only ambiguity less than or equal to zero point two would accept minus one. The Coding exercise of this lesson writes the correct test."},
    {"screen": _bul("The Sign of Yaw", ["Library documentation: yaw is positive to the LEFT, matching WPILib's counter-clockwise-positive convention (Lesson 33.1)", "PhotonVision's NetworkTables entries page says positive RIGHT for a raw targetYaw entry", "When code turns the robot by the yaw, check the sign ON THE ROBOT, wheels off the floor (Lesson 57.4), not on paper"]),
     "speak": "Second, the sign of yaw. The library documentation says yaw is positive to the left, matching W P I Lib's counter-clockwise-positive convention, from lesson thirty-three point one. PhotonVision's documentation page of NetworkTables entries says positive right for a raw target yaw entry. When code turns the robot by the yaw, check the sign on the robot, with the wheels off the floor, as in lesson fifty-seven point four, not on paper."},
    {"screen": _bul("The Timestamp", ["getTimestampSeconds(): the time the frame was captured, in the robot's clock", "The second argument of addVisionMeasurement (Lesson 58.2)", "Trustworthy because of the time-sync (Lessons 59.1 and 59.2)"]),
     "speak": "Get timestamp seconds is the time the frame was captured, in the robot's clock. It is what the estimator wants as the second argument of add vision measurement, from lesson fifty-eight point two, and the reason it is trustworthy is the time-sync of lessons fifty-nine point one and fifty-nine point two. Three rules follow."},
    {"screen": _bul("Three Timestamp Rules", ["Keep each result's OWN timestamp: two results in one loop were captured at different times. Never stamp every result with the loop's time", "Never use the time you read it: that is tens of milliseconds after the capture", "A missing time-sync is a visible fault: after five seconds without an answer, PhotonLib raises an alert and a Driver Station warning naming the coprocessor and pointing to /photonvision/.timesync/. Do not feed the estimator until it clears (Lesson 60.4)"]),
     "speak": "Keep each result's own timestamp. With two results in one loop, the frames were captured at different times. Never stamp every result with the loop's time. Never use the time you read it. A reading made in the loop is some tens of milliseconds after the capture. And a missing time-sync is a visible fault. If the coprocessor has not answered the robot's time-sync for five seconds, PhotonLib raises an alert and a Driver Station warning that names the coprocessor and says to check slash photonvision slash dot timesync slash for it. Treat that as a reason not to feed the estimator until it clears, which is lesson sixty point four."},
    {"screen": _bul("NetworkTables Under the Hood", ["Results travel over NetworkTables (Lesson 31.4) in a table named photonvision, one subtable per camera, named by its nickname", "One packed block of bytes under the key rawBytes, so everything is from the same frame", "PhotonLib reads the block and builds the objects", "Docs: the entries are for quick debugging, NOT designed for robot code. Use PhotonLib"]),
     "speak": "PhotonVision sends its results over NetworkTables, from lesson thirty-one point four, under a table named photonvision, with one subtable per camera named after its nickname. The result of a frame travels as one packed block of bytes under the key raw bytes, so that everything in the result is from the same frame. PhotonLib reads that block and builds the objects above. PhotonVision's documentation says plainly that its NetworkTables entries are for quick debugging and are not designed for robot code: use PhotonLib."},
    {"screen": _bul("No Data? The Docs' Checks, in Order", ["1. The version on the coprocessor (its Settings tab) and the PhotonLib version in your project's vendor dependency file match", "2. The team number is right", "3. Glass, connected to the robot, shows photonvision in its list of NetworkTables clients", "4. The camera name in the code is exactly the nickname, with data under the photonvision table for that name", "Works in the web interface but gives the code nothing: most often the name or the network"]),
     "speak": "Where the table helps is troubleshooting. If no data arrives, the docs' checks are, in order. One: the version on the coprocessor, in its Settings tab, and the PhotonLib version in your project's vendor dependency file match. Two: the team number is right. Three: Glass, W P I Lib's tool for NetworkTables, connected to the robot, shows photonvision in its list of NetworkTables clients. Four: the camera name in the code is exactly the nickname in the interface, with data appearing under the photonvision table for that name. A camera that works in the web interface but gives the code nothing is most often the name or the network. One last pair of calls, for completeness: set driver mode true switches the camera to driver mode, a picture for people and no processing, and set pipeline index switches the active pipeline. They write to the same tables, and they are not needed for AprilTag work."},
    {"screen": _code("Putting It Together: The Class", READER_A),
     "speak": "This is a small reader that follows every rule above. It is a class of your own, not a subsystem yet, lesson fifty-nine point four does that. Logger dot record output is lesson forty-seven point three's call. The class keeps a constant, max ambiguity, zero point two, which is PhotonVision's advice, and a private final camera, built in the constructor from the camera name."},
    {"screen": _code("Putting It Together: The Start of periodic", READER_B),
     "speak": "The periodic method is called once per loop. It first records whether the camera is connected, under Vision slash Connected. Then it calls get all unread results once and keeps the list, and records how many results came this loop, under Vision slash Results This Loop."},
    {"screen": _code("Putting It Together: The Loops", READER_C),
     "speak": "Then for each result it keeps the capture time, and for each target in that result's list it reads the ambiguity. A target is usable when the ambiguity is zero or more, and at most the maximum, so a minus one is rejected. The comment says to keep the capture time, the tag I D and the camera to target transform for the next stage, if usable. An empty frame does nothing in that loop, and an empty list does nothing in the outer one. Nothing here can crash on no target."},
    {"screen": _bul("Common Pitfalls (1)", ["A camera name that does not match the nickname", "Calling getAllUnreadResults() twice in one loop", "Using getLatestResult()", "Calling getBestTarget() without hasTargets()", "Accepting an ambiguity of -1"]),
     "speak": "Pitfalls. A camera name that does not match the nickname: nothing arrives and nothing complains, so copy the nickname from the interface. Calling get all unread results twice in one loop: the second call gets the leftovers, usually nothing, so call it once and keep the list. Using get latest result: it can miss frames or repeat one, and it is deprecated for removal. Calling get best target without has targets: it returns null when there is no target, and the next call on it throws, so loop over get targets instead. And accepting an ambiguity of minus one. The test ambiguity less than or equal to zero point two passes minus one, so test for zero or more as well."},
    {"screen": _bul("Common Pitfalls (2)", ["Stamping results with the current time", "Skipping isConnected()", "Reading the raw NetworkTables entries in robot code", "Trusting the yaw sign on paper", "Mixing PhotonLib and PhotonVision versions"]),
     "speak": "More pitfalls. Stamping results with the current time: each result has its capture time, so use it. Skipping is connected: a disconnected camera looks the same as an empty view unless you log the connection. Reading the raw NetworkTables entries in robot code: the docs say they are for debugging, so use PhotonLib. Trusting the yaw sign on paper: the docs disagree with each other, so check it on the robot. And mixing PhotonLib and PhotonVision versions. A coprocessor and a library from different releases can silently give no data, so check both versions."},
    {"screen": _bul("Key Takeaways", ["A PhotonCamera is built with the nickname; a wrong name silently gives nothing", "getAllUnreadResults() once per loop: every result since the last call, oldest first; often empty. getLatestResult() can miss or repeat and is deprecated", "A PhotonPipelineResult is one frame: hasTargets(), getTargets(), getTimestampSeconds(), an optional MultiTag result", "getBestTarget() returns null with no targets: check hasTargets() or loop over getTargets()", "A target: ID, yaw (positive left), pitch, area, ambiguity (0 to 1, -1 invalid), camera-to-tag transforms. Reject above 0.2, and reject -1", "Keep each result's own capture timestamp", "Results travel over NetworkTables under photonvision, but robot code uses PhotonLib; the table is for troubleshooting with Glass"]),
     "speak": "Takeaways. A PhotonCamera is built with the camera's nickname from the interface, and a wrong name silently gives nothing. Call get all unread results once per loop: it returns every result since the last call, oldest first, and the list is often empty. Get latest result can miss or repeat results and is deprecated. A PhotonPipelineResult is one frame: has targets, get targets, get timestamp seconds, the capture time in the robot's clock, and an optional MultiTag result. Get best target returns null with no targets, so check has targets or loop over get targets, so that no target is an ordinary case. A tracked target has an I D, yaw, positive left, pitch, area, a pose ambiguity from zero to one with minus one invalid, and the camera to tag transforms. Reject ambiguity above zero point two, and reject minus one as well. Keep each result's own capture timestamp with its measurement, and never use the time you read it. And results travel over NetworkTables under a photonvision table, but robot code uses PhotonLib, and the table is for troubleshooting with Glass."},
    {"screen": _bul("Try It Yourself (1)", ["In simulation, or with a mentor on the practice robot. Do not commit", "1. Ask a mentor whether the project already has PhotonLib. If not, STOP: adding a vendor library is a mentor's decision", "2. In a scratch class, build new PhotonCamera with the nickname from Lesson 59.2", "3. Add TagReader, call periodic() once per loop, run WPILib: Simulate Robot Code (Lesson 31.3). Expect Vision/Connected false, Vision/ResultsThisLoop 0, no crash"]),
     "speak": "The lesson page has steps to try, in simulation or with a mentor. They were not run when the lesson was written, so tell a mentor if a name differs on your version, and do not commit these changes. One: ask a mentor whether the practice robot project already has PhotonLib added. If it does not, stop: adding a vendor library is a decision for a mentor, and lesson fifty-nine point four's simulated camera needs it too. Two: in a scratch class, build a new PhotonCamera using the nickname you wrote down in lesson fifty-nine point two, not front, unless that is your nickname. Three: add the TagReader of this lesson, call its periodic once per loop, and run WPILib: Simulate Robot Code, from lesson thirty-one point three. With nothing sending data you should see Vision slash Connected false and Vision slash Results This Loop zero, and no crash."},
    {"screen": _bul("Try It Yourself (2)", ["4. Real camera, with a mentor: point it at a tag; watch Vision/ResultsThisLoop in AdvantageScope (Lesson 49.2). At 30 frames per second it switches between 0 and 1 (a loop is 20 ms, a frame about 33 ms)", "5. Change the camera name in the code to a wrong one; watch Vision/Connected and the results; change it back", "6. Cover the tag with your hand; the robot code keeps running", "7. Delete the scratch class"]),
     "speak": "Four: with a mentor and the real camera, point it at a tag and watch Vision slash Results This Loop in AdvantageScope, from lesson forty-nine point two. At thirty frames per second you should see it switch between zero and one from loop to loop, because a loop is twenty milliseconds and a frame about thirty-three. Five: change the camera name in the code to a wrong one and watch Vision slash Connected and the results. Change it back. Six: cover the tag with your hand and check that the robot code keeps running. And seven: delete the scratch class when you are done."},
]
