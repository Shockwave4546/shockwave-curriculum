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


IO_A = """public interface VisionIO
{
    // One tag seen in one frame, as the camera sees it
    record TagObservation(double timestampSeconds, int tagId, double ambiguity, Pose3d cameraToTag) {}

    // One MultiTag solution for one frame: where the camera is on the field (Lesson 59.2)
    record MultiTagObservation(double timestampSeconds, Pose3d fieldToCamera, int tagCount) {}"""

IO_B = """    @AutoLog
    public static class VisionIOInputs
    {
        public boolean connected = false;
        public double[] frameTimestampsSeconds = new double[0];            // one per frame, even an empty one
        public TagObservation[] tagObservations = new TagObservation[0];
        public MultiTagObservation[] multiTagObservations = new MultiTagObservation[0];
    }

    void updateInputs(VisionIOInputs inputs);
}"""

REAL_A = """public class VisionIOPhotonVision implements VisionIO
{
    protected final PhotonCamera camera;

    public VisionIOPhotonVision(String cameraName)          // the nickname (Lesson 59.2)
    {
        camera = new PhotonCamera(cameraName);
    }

    // The same numbers as the transform, in a type AdvantageKit documents
    protected static Pose3d asPose(Transform3d transform)
    {
        return new Pose3d(transform.getTranslation(), transform.getRotation());
    }"""

REAL_B = """    @Override
    public void updateInputs(VisionIOInputs inputs)
    {
        inputs.connected = camera.isConnected();

        List<PhotonPipelineResult> results = camera.getAllUnreadResults();     // once per loop
        double[] frameTimes = new double[results.size()];
        List<TagObservation> tags = new ArrayList<>();
        List<MultiTagObservation> multiTags = new ArrayList<>();"""

REAL_C = """        for (int i = 0; i < results.size(); i++)
        {
            PhotonPipelineResult result = results.get(i);
            double timestamp = result.getTimestampSeconds();
            frameTimes[i] = timestamp;

            for (PhotonTrackedTarget target : result.getTargets())
            {
                if (target.getFiducialId() >= 0)
                {
                    tags.add(new TagObservation(timestamp, target.getFiducialId(),
                        target.getPoseAmbiguity(), asPose(target.getBestCameraToTarget())));
                }
            }

            result.getMultiTagResult().ifPresent(multi ->
                multiTags.add(new MultiTagObservation(timestamp,
                    asPose(multi.estimatedPose.best), multi.fiducialIDsUsed.size())));
        }

        inputs.frameTimestampsSeconds = frameTimes;
        inputs.tagObservations = tags.toArray(new TagObservation[0]);
        inputs.multiTagObservations = multiTags.toArray(new MultiTagObservation[0]);
    }
}"""

SIM_A = """public class VisionIOPhotonVisionSim extends VisionIOPhotonVision
{
    private static VisionSystemSim visionSim;             // one world, shared by every camera

    private final Supplier<Pose2d> truePose;

    public VisionIOPhotonVisionSim(String cameraName, Transform3d robotToCamera, Field layout,
        Supplier<Pose2d> truePose)
    {
        super(cameraName);
        this.truePose = truePose;

        if (visionSim == null)
        {
            visionSim = new VisionSystemSim("main");
            visionSim.addAprilTags(layout);
        }"""

SIM_B = """        SimCameraProperties properties = new SimCameraProperties();
        properties.setCalibration(1280, 800, Rotation2d.fromDegrees(100.0));   // diagonal field of view
        properties.setCalibError(0.25, 0.08);
        properties.setFPS(30.0);
        properties.setAvgLatencyMs(35.0);
        properties.setLatencyStdDevMs(5.0);

        PhotonCameraSim cameraSim = new PhotonCameraSim(camera, properties, layout);
        visionSim.addCamera(cameraSim, robotToCamera);
    }

    @Override
    public void updateInputs(VisionIOInputs inputs)
    {
        visionSim.update(truePose.get());
        super.updateInputs(inputs);
    }
}"""

VIS_A = """public class Vision
{
    private final VisionIO io;
    private final VisionIOInputsAutoLogged inputs = new VisionIOInputsAutoLogged();
    private final Alert disconnectedAlert;

    public Vision(VisionIO io, String name)
    {
        this.io = io;
        this.disconnectedAlert = new Alert("Vision", name + " camera disconnected", Alert.Level.MEDIUM);"""

VIS_B = """        Scheduler.getDefault().addPeriodic(() -> {
            io.updateInputs(inputs);
            Logger.processInputs("Vision/" + name, inputs);
            disconnectedAlert.set(!inputs.connected);
            Logger.recordOutput("Vision/" + name + "/FramesThisLoop", inputs.frameTimestampsSeconds.length);
            Logger.recordOutput("Vision/" + name + "/TagsThisLoop", inputs.tagObservations.length);
        });
    }
}"""

BEATS = [
    {"screen": _title("The Vision IO Layer and Simulation", "A camera is a sensor like any other"),
     "speak": "Lesson fifty-nine point three read results straight from a PhotonCamera. That works on a bench, but it breaks the habit every other sensor in this course follows, from lessons forty-three point two and forty-seven point two: everything that comes from hardware goes through an I O interface, so it can be recorded in the log, replaced in simulation, and replayed later, which is Chapter forty-eight. A camera is a sensor like any other. This lesson builds Vision I O."},
    {"screen": _bul("The Road Ahead", ["The inputs it reports", "A real implementation on PhotonLib", "A simulated implementation with a simulated camera", "Frames and loops", "The small class that logs it"]),
     "speak": "Here is the plan. The inputs Vision I O reports. A real implementation on PhotonLib. A simulated implementation with a simulated camera. How frames and loops line up. And the small class that logs it. The lesson stops at the camera's raw results. Turning them into a robot pose and handing it to the estimator of lesson fifty-eight point two is the work of the next chapter, AprilTags and Pose. All the code in this lesson is text only. It needs PhotonLib, AdvantageKit and W P I Lib's native libraries, and it was checked against their source, not run. The camera name, mounting and numbers are examples."},
    {"screen": _bul("What the Inputs Hold", ["Lesson 43.2's habits: report what really happened, name the units, start with connected false", "For a camera: a list of frames, each with a capture time and zero or more tags", "AdvantageKit logs small Java records (Lesson 47.2); lists are the natural fit"]),
     "speak": "The inputs follow lesson forty-three point two's habits: report what really happened, name the units, and start with connected false. For a camera, what really happened is a list of frames, each with a capture time and zero or more tags in it. AdvantageKit can log small Java records, from lesson forty-seven point two, and the lists are the natural fit."},
    {"screen": _bul("Three AdvantageKit Rules", ["Record fields may be numbers, enums, WPILib types such as Pose3d, or other records, but NOT arrays. So: several top-level arrays, each of one kind of record, every record carrying its frame's timestamp", "Every record class needs a UNIQUE name among everything logged", "The first time a record type is logged, it can take more than 100 ms: log each type for the first time while DISABLED. A first sighting while enabled can cost a loop overrun (Lesson 51.4)"]),
     "speak": "Three of AdvantageKit's rules shape the code, from its supported types page. First, the fields of a record may be numbers, enums, W P I Lib types such as Pose three D, or other records, but not arrays. So a frame's tags are not stored as an array inside a frame record. Instead there are several top-level arrays, each of one kind of record, and every record carries its frame's timestamp. Second, every record class needs a unique name among everything logged. Third, the first time a record type is logged, it can take more than one hundred milliseconds. AdvantageKit says to log each record type for the first time while the robot is disabled, which in practice means you do not log your first observation in the middle of a match. A camera that first sees a tag while enabled can cost a loop overrun, from lesson fifty-one point four."},
    {"screen": _code("VisionIO: The Records", IO_A),
     "speak": "Here is the interface. A Transform three D is not one of the types the AdvantageKit documentation names, so the transforms are kept as a Pose three D of the same numbers, the same translation and rotation, which is a named type. The first record, Tag Observation, is one tag seen in one frame, as the camera sees it: a timestamp in seconds, the tag I D, the ambiguity, and the camera to tag pose. The second, Multi Tag Observation, is one MultiTag solution for one frame: where the camera is on the field, with the number of tags used."},
    {"screen": _code("VisionIO: The Inputs", IO_B),
     "speak": "The inputs class is marked at auto log. It has connected, starting false, then frame timestamps seconds, one per frame, even an empty one, then the array of tag observations, and the array of multi tag observations. The interface has one method, update inputs."},
    {"screen": _bul("Look at What Is In and Out (1)", ["frameTimestampsSeconds has an entry for EVERY frame, including frames with no tags", "Without it, \"saw nothing\" and \"sent nothing\" are the same in the log", "With it, a replay shows 30 frames a second delivered and the tags missing, or 5 delivered and the network at fault"]),
     "speak": "Look at what is in and what is out. Frame timestamps seconds has an entry for every frame, including frames with no tags. Without it, the camera saw nothing and the camera sent nothing are the same in the log. With it, a replay can show that the coprocessor delivered thirty frames a second and the tags were simply missing, or that it delivered five and the network was the problem."},
    {"screen": _bul("Look at What Is In and Out (2)", ["Every observation has its own timestamp: the capture time of Lesson 59.3", "The camera-to-tag transform is the camera's own measurement; the mounting transform belongs to the next chapter (\"Where the Camera Is\")", "No setPipelineIndex or driver-mode method: nothing in this chapter needs one"]),
     "speak": "Every observation has its own timestamp, the capture time of lesson fifty-nine point three, so nothing downstream needs the time it was read. The camera to tag transform is the camera's own measurement. It does not know where the camera is on the robot. That mounting transform belongs to the next chapter, in the lesson Where the Camera Is, which is why it is not in this interface. And there is no set pipeline index or driver mode method. Nothing in this chapter needs one."},
    {"screen": _code("The Real Implementation: Setup", REAL_A),
     "speak": "The real class owns the PhotonCamera and does lesson fifty-nine point three's loop. Everything the interface reports is copied out of the results here, and nothing else in the robot code touches the camera. The constructor takes the nickname, from lesson fifty-nine point two. A small helper, as pose, builds a Pose three D from the same translation and rotation as the transform: the same numbers, in a type AdvantageKit documents."},
    {"screen": _code("The Real Implementation: Start of updateInputs", REAL_B),
     "speak": "Update inputs first copies whether the camera is connected. Then it reads the unread results, once per loop, and makes an array for the frame times and two lists, one for tags and one for multi tag solutions."},
    {"screen": _code("The Real Implementation: The Loop", REAL_C),
     "speak": "For each result, it keeps the capture time and stores it in the frame times array, so even an empty frame gets an entry. For each target in the result, if the fiducial I D is zero or more, meaning it is a tag, it adds a tag observation with the timestamp, the I D, the ambiguity and the best camera to target as a pose. Then if the result has a MultiTag solution, it adds a multi tag observation with the timestamp, the estimated pose, and the number of tag I Ds used. At the end the arrays are copied into the inputs."},
    {"screen": _bul("What the Real Implementation Does Not Do", ["An empty loop gives empty arrays and connected as it is; nothing can throw on \"no target\"", "The -1 ambiguity of Lesson 59.3 is passed on unchanged", "Filtering belongs one level up, where rules can be changed and replayed; the IO records what happened", "A non-tag target (ID -1) is left out: this interface is about tags"]),
     "speak": "An empty loop gives empty arrays and connected as it is, and nothing can throw on no target. The minus one ambiguity of lesson fifty-nine point three is passed on unchanged. Filtering belongs one level up, where the rules can be changed and replayed, while the I O's job is to record what happened. A non-tag target, whose I D is minus one, is left out because this interface is about tags."},
    {"screen": _bul("The Simulated Camera", ["VisionSystemSim: a small world holding the field's tags and the cameras", "Each loop it is told where the robot REALLY is", "For each simulated camera it works out which tags could be seen, adds noise and delay, and publishes to NetworkTables where a real coprocessor would", "The PhotonCamera in your code reads it without knowing the difference", "Lesson 43.3's vendor-independence trick, for a camera"]),
     "speak": "PhotonLib can simulate a camera. A Vision System Sim is a small world holding the field's tags and the cameras. Each loop it is told where the robot really is, and for each simulated camera it works out which tags that camera could see, adds noise and delay, and publishes the result to NetworkTables exactly where a real coprocessor would. The PhotonCamera in your code then reads it without knowing the difference. That is the whole point of putting PhotonCamera inside one I O class and the simulation inside another: lesson forty-three point three's vendor-independence trick, for a camera."},
    {"screen": _bul("SimCameraProperties", ["Defaults: 960 by 720 picture, 90 degree DIAGONAL field of view, no noise, distortion or delay", "setCalibration(width, height, diagonalFov): picture size and the diagonal FOV", "setCalibError(averagePixels, stdDevPixels): noise in detected corners, in pixels", "setFPS(fps): the frame rate, limited by the robot loop rate", "setAvgLatencyMs(ms) and setLatencyStdDevMs(ms): average and spread of the delay", "All example numbers, not the team's camera"]),
     "speak": "The simulated camera is described by Sim Camera Properties. The defaults are a nine hundred sixty by seven hundred twenty picture, a ninety degree diagonal field of view, and no noise, distortion or delay, and you set the rest to mimic your real camera. These are the calls, all example numbers, not the team's camera. Set calibration takes the picture width and height and the diagonal field of view. Set calib error sets noise in the detected corners, an average and a standard deviation in pixels. Set F P S sets the frame rate, limited by the robot loop rate. And set average latency milliseconds and set latency standard deviation milliseconds set the delay between the frame and the result, average and spread."},
    {"screen": _bul("Diagonal Versus Horizontal", ["setCalibration takes the DIAGONAL field of view", "Lesson 59.1's example camera was described by its HORIZONTAL field of view", "A datasheet giving a different one needs converting", "For a 1280 by 800 picture, a 100 degree diagonal is about 90 degrees across"]),
     "speak": "Notice that set calibration takes the diagonal field of view, while the example camera of lesson fifty-nine point one was described by its horizontal field of view. A camera whose datasheet gives a different one needs converting. For a twelve eighty by eight hundred picture, a one hundred degree diagonal is about ninety degrees across."},
    {"screen": _code("The Simulated Implementation: Setup", SIM_A),
     "speak": "Here is the simulated implementation. It extends the real one, so the reading code is the same, and adds the world. It holds one static Vision System Sim, one world shared by every camera, and a supplier of the true pose. The constructor takes the camera name, the robot to camera transform, the field layout, and the true pose supplier. It calls the parent constructor, and the first time through it creates the world and adds the AprilTags from the layout."},
    {"screen": _code("The Simulated Implementation: Camera and Update", SIM_B),
     "speak": "Then it sets up the camera properties: a calibration of twelve eighty by eight hundred with a one hundred degree diagonal field of view, calibration error of zero point two five average and zero point zero eight standard deviation, thirty frames per second, an average latency of thirty-five milliseconds and a latency spread of five. It makes a Photon Camera Sim from the camera, the properties and the layout, and adds it to the world with the robot to camera transform. Update inputs overrides the real one: it first updates the world with the true pose, and then calls the real update inputs."},
    {"screen": _bul("Five Easy-to-Miss Details (1)", ["Give the simulated camera the SAME layout as the world: the shorter PhotonCameraSim constructors load the library's default official field for MultiTag, so with a made-up field the simulation gives poses that look fine and are wrong", "update takes the TRUE pose, not the estimator's: otherwise the camera sees from where the robot is BELIEVED to be, and confirms any drift. The docs say keep them separate"]),
     "speak": "Five details are easy to get wrong. One: give the simulated camera the same layout as the world. The shorter Photon Camera Sim constructors load the library's default official field for their MultiTag solutions; the PhotonLib source shows it. With this course's made-up field, a camera built without the layout would solve MultiTag against the wrong tags, and the simulation would give poses that look fine and are wrong. Pass the layout, as above. Two: update takes the true pose, not the estimator's pose. The simulation must be fed where the simulated robot really is, for example the pose the simulated drivetrain computes from its own motion, never the pose estimator's answer. If it were fed the estimate, the simulated camera would see tags from where the robot is believed to be, and a drifted estimate would be confirmed by the camera. PhotonVision's docs state that the two poses must be kept separate."},
    {"screen": _bul("Five Easy-to-Miss Details (2)", ["The mounting transform is real: addCamera takes the robot-to-camera transform. Its meaning is the next chapter's \"Where the Camera Is\"; until then use a mentor's number", "Alliance origin: addAprilTags copies the layout's poses with its current origin; if the origin changes, clear and add the tags again (Lesson 46.2: leave the origin alone)", "Choose the implementation ONCE, in Robot, as in Lesson 43.4: RobotBase.isReal() picks the class, and nothing else asks"]),
     "speak": "Three: the mounting transform is real. Add camera takes the robot to camera transform, so the simulated camera sits where the real one would. Its meaning and how to measure it are the next chapter's lesson Where the Camera Is; until then use a mentor's number. Four: alliance origin. Add April tags copies the layout's poses with the layout's current origin. If the origin is changed afterward, the tags must be cleared and added again. Lesson forty-six point two says to leave the origin alone. Five: choose the implementation once, in Robot, as in lesson forty-three point four. Robot base is real picks Vision I O Photon Vision or the simulated class, and nothing else asks."},
    {"screen": _bul("What the Simulation Does Not Do", ["The docs list: the camera's real picture and the physical world", "Image thresholding: gain and brightness are not simulated", "Pipeline switching and snapshots", "It cannot tell you whether the real exposure is right or the real calibration is good", "It checks your CODE: results read once per loop, empty loops survived, timestamps kept, a pose landing where the robot really was"]),
     "speak": "What the simulation does not do matters as much. The docs list: the camera's real picture and the physical world, the image thresholding, so gain and brightness are not simulated, pipeline switching and snapshots. It cannot tell you whether the real exposure is right or whether the real calibration is good. It checks your code: that results are read once per loop, that empty loops are survived, that timestamps are kept, and that a pose computed from them lands where the robot really was."},
    {"screen": _bul("Frames and Loops", ["30 frames per second: a result about every 33 ms; the loop runs every 20 ms", "Over five loops (100 ms): 3 frames, so some loops get none and some get one", "60 frames per second: a loop gets 1 or 2", "100 frames per second: always 2", "Handle an empty list, one result, and several; call getAllUnreadResults() once and walk the whole list", "The Coding exercise counts results per loop for a frame rate"]),
     "speak": "A simulated camera set to thirty frames per second delivers a result about every thirty-three milliseconds, and the robot loop runs every twenty. Over five loops, a hundred milliseconds, the camera makes three frames, so some loops get none and some get one. At sixty frames per second a loop gets one or two. At a hundred it always gets two. That is why lesson fifty-nine point three's rule matters: the loop must handle an empty list, one result, and several, and it must call get all unread results once and walk through the whole list. The Coding exercise of this lesson counts the results each loop receives for a given frame rate."},
    {"screen": _bul("Latency in the Simulation", ["35 ms of average latency: the frame arrives about two loops after the shutter", "The result's timestamp is about 35 ms behind the loop that reads it", "Print the robot's clock minus frameTimestampsSeconds in the log: the latency of Lesson 59.1, visible"]),
     "speak": "Latency does the rest. A simulated camera with thirty-five milliseconds of average latency delivers the frame about two loops after the shutter, so the result's timestamp is about thirty-five milliseconds behind the loop that reads it. Print the difference between the robot's clock and frame timestamps seconds in the log and you can see the latency of lesson fifty-nine point one for yourself."},
    {"screen": _bul("The Class That Logs It", ["Follows Lesson 43.4: the side job reads the IO once per loop, the log records the inputs, nothing else touches the camera", "Not a mechanism: nothing on the robot moves because of a camera"]),
     "speak": "The class around the I O follows lesson forty-three point four: the side job reads the I O once per loop, the log records the inputs, and nothing else touches the camera. It is not a mechanism, because nothing on the robot moves because of a camera."},
    {"screen": _code("The Vision Class: Setup", VIS_A),
     "speak": "The Vision class holds the I O, an auto logged inputs object, and an Alert. The constructor takes the I O and a name, and builds the alert with the group name Vision, a message saying the camera is disconnected, and a medium level."},
    {"screen": _code("The Vision Class: The Side Job", VIS_B),
     "speak": "Then it adds a periodic job to the default scheduler. Each loop it updates the inputs from the I O, processes them into the log under Vision slash name, sets the alert when the camera is not connected, and records two numbers: frames this loop and tags this loop."},
    {"screen": _bul("What the Class Gives You", ["Logger.processInputs records under Vision/<name> (Lesson 47.2): Vision/Front/Connected, the frame timestamps, the observations", "The two recordOutput lines are line graphs in AdvantageScope (Lesson 49.2): frames per loop and tags per loop", "A dropped camera is a flat zero, and the alert says so on the dashboard", "Alert: the class of Lesson 51.3 (group name, message, level)"]),
     "speak": "Logger dot process inputs records the inputs under Vision slash name, from lesson forty-seven point two, so the log has Vision slash Front slash Connected, the frame timestamps and the observations. The two record output lines are cheap numbers that show up as a line graph in AdvantageScope, from lesson forty-nine point two: frames per loop and tags per loop. A dropped camera shows as a flat zero, and the alert says so on the dashboard. The Alert is the class of lesson fifty-one point three: a group name, a message and a level."},
    {"screen": _bul("Replay and the Second-Camera Fault", ["The observations are INPUTS: a replay (Chapter 48) feeds the recorded ones back", "The code that turns them into a pose (next chapter) can be changed and re-run on a real match without a camera", "Nothing is replayable if the code read the camera some other way", "Common fault: a second class building its own PhotonCamera \"just to check the connection\". In a replay it reads a real camera that is not there"]),
     "speak": "Because the observations are inputs, a replay, from Chapter forty-eight, feeds the recorded ones back, and the code that turns them into a pose, written in the next chapter, can be changed and re-run on a real match without a camera. Nothing is replayable if the code read the camera some other way. A common fault is a second class that builds its own PhotonCamera just to check the connection. It works on the robot, and in a replay it reads a real camera that is not there."},
    {"screen": _bul("Common Pitfalls (1)", ["Building a PhotonCamera outside the IO", "Putting an array inside a record", "Logging the first record while enabled", "Reusing a record name", "Dropping empty frames from the log"]),
     "speak": "Pitfalls. Building a PhotonCamera outside the I O: anything the code reads from the camera some other way is invisible to the log and cannot be replayed. Putting an array inside a record: AdvantageKit rejects it, so use several top-level arrays of records, each record carrying its frame's timestamp. Logging the first record while enabled: the first time a record type is logged it can take over a hundred milliseconds, so do it while disabled. Reusing a record name: record classes must have unique names across the whole project. And dropping empty frames from the log. Without a frame list, saw nothing and got nothing look the same."},
    {"screen": _bul("Common Pitfalls (2)", ["Filtering inside the IO", "Feeding the estimator's pose to the simulation", "Forgetting the layout in the simulated camera", "Mixing up the fields of view", "Expecting the simulation to prove the real setup works"]),
     "speak": "More pitfalls. Filtering inside the I O: the I O records what happened, and rejecting ambiguous or distant tags belongs in code that can be changed and replayed, which is lesson sixty point four. Feeding the estimator's pose to the simulation: the simulated camera must see from the true pose, or it will agree with any drift. Forgetting the layout in the simulated camera: the short constructors use the library's default field for MultiTag, so pass the layout you use everywhere else. Mixing up the fields of view: set calibration takes the diagonal angle, and a horizontal angle typed there makes the simulated camera see too little. And expecting the simulation to prove the real setup works. It cannot test exposure, calibration or lighting. Those are tested with the real camera."},
    {"screen": _bul("Key Takeaways", ["A camera is a sensor behind an IO interface: connection, one timestamp per frame, tag observations; nothing else touches the PhotonCamera", "AdvantageKit records: numbers, Pose3d, nested records, no arrays inside; top-level arrays with unique names, each record carrying its timestamp; first log while disabled", "Every frame gets an entry in the frame list, even an empty one", "The real IO calls getAllUnreadResults() once per loop and copies out time, ID, ambiguity, transform and MultiTag; filtering happens above it", "VisionSystemSim: tags, SimCameraProperties (diagonal FOV, noise, frame rate, latency), the same layout, the TRUE pose each loop", "Slower than the loop: some loops get none; faster: some get two", "The simulation checks the code, not the real exposure, calibration or lighting"]),
     "speak": "Takeaways. A camera is a sensor behind an I O interface: the inputs hold the connection, one timestamp per frame, and the tag observations, and nothing else in the code touches the PhotonCamera. AdvantageKit logs records with numbers, Pose three D and nested records, but not arrays inside them, so use top-level arrays of records with unique names, each record carrying its timestamp, and log the first one while disabled. Every frame gets an entry in the frame list, even an empty one, so a replay can tell no tags from no data. The real implementation calls get all unread results once per loop and copies out the capture time, the tag I D, the ambiguity and the camera to tag transform, and the MultiTag solution, and filtering happens above it. Vision System Sim simulates cameras: give it the field's tags, a properties object with picture size and diagonal field of view, noise, frame rate and latency, the same layout, and the robot's true pose every loop. A camera slower than the loop gives some loops no result and a faster one gives some loops two, so the code must handle empty and multiple results. And the simulation checks the code, not the real camera's exposure, calibration or lighting."},
    {"screen": _bul("Try It Yourself (1)", ["On your laptop in simulation. Do not commit", "1. Ask a mentor whether PhotonLib is in the project. If not, STOP: a mentor's decision", "2. Add VisionIO, VisionIOPhotonVision, VisionIOPhotonVisionSim (mentor's mounting and a field layout) and Vision to a scratch package; pick the class in Robot with RobotBase.isReal()", "3. Run WPILib: Simulate Robot Code (Lesson 31.3); find Vision/&lt;name&gt;/FramesThisLoop. At 30 fps it switches between 0 and 1; setFPS to 60: 1 and 2"]),
     "speak": "The lesson page has steps to try, in simulation. They were not run when the lesson was written, so tell a mentor if a name differs, and do not commit these changes. One: ask a mentor whether PhotonLib is in the practice robot's project. If it is not, stop: adding a vendor library is a mentor's decision. Two: add Vision I O and Vision I O Photon Vision to a scratch package, and Vision I O Photon Vision Sim with the mentor's camera mounting and a field layout, and the Vision class. Pick the simulated or real class in Robot with Robot base is real. Three: run WPILib: Simulate Robot Code, from lesson thirty-one point three. Find Vision slash name slash Frames This Loop in the log or in AdvantageScope. With the simulated camera at thirty frames per second you should see it switch between zero and one. Change set F P S to sixty and run again: it should switch between one and two."},
    {"screen": _bul("Try It Yourself (2)", ["4. Drive or place the simulated robot so a tag is in view: Vision/&lt;name&gt;/TagsThisLoop becomes 1 or more. Turn away: back to 0, and the code keeps running", "5. Find the observations' timestamps; subtract the newest from the robot's clock: near your setAvgLatencyMs", "6. Delete the scratch changes"]),
     "speak": "Four: drive the simulated robot, or place it, so a tag is in view. Vision slash name slash Tags This Loop should become one or more. Turn the simulated robot away: it should return to zero, and the robot code should keep running. Five: open the log and find the observations' timestamps. Subtract the newest from the robot's clock to see the simulated latency. It should be near the set average latency milliseconds you gave. And six: delete the scratch changes when you are done."},
]
