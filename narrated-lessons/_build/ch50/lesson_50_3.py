BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 50 &middot; AdvantageScope II: Custom 3D Assets</div>
      <h1>Articulated Components</h1>
      <p class="scr-sub">Make the parts move: a carriage that rises and an arm that swings.</p>
    </div>''',
        "speak": "The robot from lesson fifty point two is a solid statue that drives around the field. This lesson makes its parts move: an elevator carriage that rises, and an arm that swings, driven by the same numbers the real mechanisms report. The config file says where each part sits when its sensor reads zero. The robot code says where it is right now.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The idea: what AdvantageScope does for each part</span></li>
      <li><span class="num">2</span><span>Component poses, and which way is positive</span></li>
      <li><span class="num">3</span><span>The code, and logging the poses</span></li>
      <li><span class="num">4</span><span>The config side</span></li>
      <li><span class="num">5</span><span>The calibration process</span></li>
    </ul></div>''',
        "speak": "Here is the plan. What advantage scope does for each moving part. Component poses, and which way is positive. The code, and how to log the poses. The config file side. And the calibration process that checks the two halves against each other.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Example Robot</h2><ul>
      <li><span class="num">1</span><span>Two moving parts, both made up</span></li>
      <li><span class="num">2</span><span>An elevator carriage: the Elevator from Chapters 43 to 48, travel 0.0 to 1.2 meters</span></li>
      <li><span class="num">3</span><span>An arm mounted on the carriage, pivoting up from pointing forward</span></li>
      <li><span class="num">4</span><span>Every dimension is an example; your CAD has its own numbers</span></li>
    </ul></div>''',
        "speak": "The example robot has two moving parts, both made up. An elevator carriage, the elevator from chapters forty-three to forty-eight, which travels from zero to one point two meters. And an arm mounted on the carriage that pivots up from pointing forward. Every dimension is an example. Your mechanical mentors can read the real ones off the model.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Idea: Four Steps for Every Part</h2><ul>
      <li><span class="num">1</span><span>1. Load the part's own file: model_0.glb for component 0, model_1.glb for component 1</span></li>
      <li><span class="num">2</span><span>2. Apply the zeroed rotations and position from the config: the joint goes to the origin</span></li>
      <li><span class="num">3</span><span>3. Apply the component pose your code logged: the joint goes where it really is</span></li>
      <li><span class="num">4</span><span>4. Apply the robot pose: the whole robot goes onto the field</span></li>
    </ul></div>''',
        "speak": "Here is what advantage scope does for each part, every frame. One, it loads the part's own model file. Two, it applies the zeroed rotations and position from the config, a fixed correction that puts the part's joint on the robot's origin. Three, it applies the component pose your code logged, which moves the joint to where it really is. Four, it applies the robot pose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Config and Code Are Independent</h2><ul>
      <li><span class="num">1</span><span>The config answers: how do I move this part's joint to the origin?</span></li>
      <li><span class="num">2</span><span>The code answers: where is the joint now?</span></li>
      <li><span class="num">3</span><span>The two are independent</span></li>
      <li><span class="num">4</span><span>That independence makes the calibration process possible</span></li>
    </ul></div>''',
        "speak": "So the config answers how to move this part's joint to the origin, and the code answers where the joint is now. The two are independent, and that is what makes the calibration process in this lesson possible.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Component Poses</h2><ul>
      <li><span class="num">1</span><span>One array of Pose3d, matched to parts by position in the array</span></li>
      <li><span class="num">2</span><span>First pose is for model_0.glb, second for model_1.glb</span></li>
      <li><span class="num">3</span><span>Poses are robot-relative: origin on the floor at the robot pose; +X forward, +Y left, +Z up</span></li>
      <li><span class="num">4</span><span>Elevator is 0.0 at the bottom; the arm is 0.0 pointing straight forward</span></li>
    </ul></div>''',
        "speak": "Your code logs the component poses as one array of pose three D. Advantage scope matches them to the parts by position in the array: the first pose is for model zero, the second for model one. The poses are robot-relative, with their origin on the floor. The elevator reads zero at the bottom, and the arm reads zero when it points straight forward.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where the Joints Sit (Made Up)</h2><ul>
      <li><span class="num">1</span><span>Carriage joint: 0.25 m above the floor at the bottom of travel</span></li>
      <li><span class="num">2</span><span>Arm pivot: 0.30 m ahead of the origin and 0.55 m up, with the elevator at the bottom</span></li>
      <li><span class="num">3</span><span>Carriage pose: X 0.0, Y 0.0, Z 0.25 plus the elevator height; no rotation</span></li>
      <li><span class="num">4</span><span>Arm pose: X 0.30, Y 0.0, Z 0.55 plus the elevator height; rotated about Y by the arm angle</span></li>
    </ul></div>''',
        "speak": "The carriage joint sits point two five meters above the floor at the bottom of travel. The arm's pivot is point three meters ahead of the origin and point five five meters up, also with the elevator at the bottom. So the carriage pose is point two five plus the elevator height, with no rotation. The arm pose is point five five plus the elevator height, rotated about Y by the arm's angle.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Arm Rides the Elevator</h2><ul>
      <li><span class="num">1</span><span>The arm's height includes the elevator's height</span></li>
      <li><span class="num">2</span><span>Component poses are measured from the robot, not from the part a mechanism rides on</span></li>
      <li><span class="num">3</span><span>A part on a moving mechanism must add that motion itself</span></li>
      <li><span class="num">4</span><span>AdvantageScope does not know the arm is attached to the carriage</span></li>
    </ul></div>''',
        "speak": "Notice that the arm's height includes the elevator's height. Component poses are measured from the robot, not from the part the arm rides on. So a part that sits on a moving mechanism must add that mechanism's motion itself. Advantage scope does not know that the arm is attached to the carriage.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Rotation: Which Way Is Positive?</h2><ul>
      <li><span class="num">1</span><span>A Pose3d carries a Rotation3d: roll about X, pitch about Y, yaw about Z</span></li>
      <li><span class="num">2</span><span>Positive angles follow the right-hand rule</span></li>
      <li><span class="num">3</span><span>The surprise is pitch: a positive rotation about +Y tips the front of a part down</span></li>
      <li><span class="num">4</span><span>An arm that rises 30 degrees needs a pitch of minus 30 degrees</span></li>
    </ul></div>''',
        "speak": "A pose three D carries a rotation three D with three angles: roll about X, pitch about Y, and yaw about Z. Positive angles follow the right-hand rule. The surprise is the pitch. A positive rotation about the Y axis tips the front of a part down. So an arm that should rise by thirty degrees needs a pitch of minus thirty degrees.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checking the Pitch Sign</h2><ul>
      <li><span class="num">1</span><span>Arm pivot at (0.30, 0, 0.50), length 0.6 m</span></li>
      <li><span class="num">2</span><span>Pitch +30 degrees: tip at x = 0.8196, z = 0.2000: pointing down</span></li>
      <li><span class="num">3</span><span>Pitch -30 degrees: tip at x = 0.8196, z = 0.8000: raised</span></li>
      <li><span class="num">4</span><span>The sign depends on how the CAD and the sensor were zeroed: check against the real arm</span></li>
    </ul></div>''',
        "speak": "Checked with the course's code checker, using an arm with its pivot at point three, zero, point five, and a length of point six meters. With a pitch of plus thirty degrees, the tip ends at height point two, so the arm points down. With minus thirty, it ends at point eight, raised. The sign depends on how the cad and the sensor were zeroed, so check against the real arm.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Class, Part 1</div>
    <pre class="code"><code>public final class ComponentPoses
{
    // Where each joint sits in the CAD with its sensor at zero (meters, robot coordinates).
    // These are example numbers: read the real ones from your team's CAD.
    private static final double CARRIAGE_X = 0.0;
    private static final double CARRIAGE_Z = 0.25;
    private static final double ARM_PIVOT_X = 0.30;
    private static final double ARM_PIVOT_Z = 0.55;

    private ComponentPoses()
    {
    }

    // The order of this array must match model_0.glb, model_1.glb, ... in the robot folder
    public static Pose3d[] compute(double elevatorMeters, double armRaisedRadians)
    {
        Pose3d carriage = new Pose3d(CARRIAGE_X, 0.0, CARRIAGE_Z + elevatorMeters, Rotation3d.ZERO);

        // Positive pitch tips the front down, so "raised" is a negative pitch.
        // The arm rides on the carriage, so it adds the elevator height itself.
        Pose3d arm = new Pose3d(ARM_PIVOT_X, 0.0, ARM_PIVOT_Z + elevatorMeters,
            new Rotation3d(0.0, -armRaisedRadians, 0.0));

        return new Pose3d[] {carriage, arm};
    }
}</code></pre>''',
        "speak": "Here is the class for the example robot. It is plain Java with W P I lib's geometry classes, so it can be tested on any computer, and it has no advantage kit calls inside. It keeps the joint positions as constants, from the cad with the sensors at zero. The compute method takes the elevator height and the arm angle, and returns the array. The order must match the model files.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Imports</div>
    <pre class="code"><code>import org.wpilib.math.geometry.Pose3d;
import org.wpilib.math.geometry.Rotation3d;</code></pre>''',
        "speak": "It needs these two imports, pose three D and rotation three D, from the geometry package.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Three Test Cases</h2><ul>
      <li><span class="num">1</span><span>Elevator 0.00 m, arm 0 degrees: carriage Z 0.2500; arm at 0.3000, 0.0000, 0.5500; pitch 0</span></li>
      <li><span class="num">2</span><span>Elevator 0.60 m, arm 30 degrees: carriage Z 0.8500; arm Z 1.1500; pitch -30</span></li>
      <li><span class="num">3</span><span>Elevator 1.15 m, arm 90 degrees: carriage Z 1.4000; arm Z 1.7000; pitch -90</span></li>
      <li><span class="num">4</span><span>At 0.60 m and 30 degrees the arm tip is at x = 0.8196, z = 1.4500</span></li>
    </ul></div>''',
        "speak": "Running it on the course's code checker for three situations gives these poses. Elevator at zero, arm at zero: carriage height point two five, arm height point five five. Elevator at point six, arm at thirty degrees: carriage point eight five, arm one point one five, pitch minus thirty. Elevator at one point one five, arm at ninety: carriage one point four, arm one point seven. Check these numbers first, without advantage scope.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Logging the Poses</div>
    <pre class="code"><code>// In the Robot constructor, after the subsystems exist
Scheduler.getDefault().addPeriodic(() -&gt; Logger.recordOutput("Robot/ComponentPoses",
    ComponentPoses.compute(elevator.getPositionMeters(), arm.getAngleRadians())));</code></pre>''',
        "speak": "The poses are logged like any other output, as in lesson forty-seven point three. With advantage kit, a side job on the scheduler logs them every loop, with record output. Arm stands for an arm subsystem with a get angle method, which this course has not built, so the line is an example.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Logging Notes</h2><ul>
      <li><span class="num">1</span><span>Publish real Pose3d values, a struct array, not numbers you flatten yourself</span></li>
      <li><span class="num">2</span><span>Logger.recordOutput accepts an array of Pose3d directly; @AutoLogOutput works on a method that returns one</span></li>
      <li><span class="num">3</span><span>With WPILib's Telemetry the call has the same shape</span></li>
      <li><span class="num">4</span><span>The robot pose uses the same habit; a 2D pose is enough</span></li>
      <li><span class="num">5</span><span>A mechanism's position comes from an input, so a replay draws what the sensor read</span></li>
    </ul></div>''',
        "speak": "Advantage scope's pages recommend publishing geometry as real pose three D values, a struct array, not numbers you flatten yourself. Record output accepts an array of pose three D directly. If a project logs with W P I lib's telemetry, the call has the same shape. A mechanism's position comes from an input, the encoder, so in a replay what you draw is what the sensor read in the match.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Config File Side</h2><ul>
      <li><span class="num">1</span><span>One entry in components for each part, in the same order as the pose array and the files</span></li>
      <li><span class="num">2</span><span>Each entry has zeroedRotations (a list of turns) and zeroedPosition (meters, after them)</span></li>
      <li><span class="num">3</span><span>The folder needs model.glb, model_0.glb and model_1.glb</span></li>
    </ul></div>''',
        "speak": "The robot's config gets one entry in components for each part, in the same order as the pose array and the files. Each entry holds two things: zeroed rotations, a list of turns like rotations, and zeroed position, in meters, applied after them. The folder then needs model dot G L B, model zero, and model one.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Config With Components</div>
    <pre class="code"><code>{
  "name": "Example Robot",
  "rotations": [],
  "position": [0.0, 0.0, 0.0],
  "cameras": [],
  "components": [
    { "zeroedRotations": [], "zeroedPosition": [0.0, 0.0, -0.25] },
    { "zeroedRotations": [], "zeroedPosition": [-0.30, 0.0, -0.55] }
  ]
}</code></pre>''',
        "speak": "Here is the config for the example robot, with the two component entries added. The rotations are empty, and each zeroed position has a minus sign on its numbers. Compare them with the joint positions in the code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Zeroed Lines</h2><ul>
      <li><span class="num">1</span><span>Each zeroedPosition is the opposite of its part's joint position</span></li>
      <li><span class="num">2</span><span>The carriage joint is 0.25 m up, so the correction moves it 0.25 m down, to the origin</span></li>
      <li><span class="num">3</span><span>The code then moves it back up by 0.25 plus the elevator height</span></li>
      <li><span class="num">4</span><span>If the halves disagree about the joint, the part is drawn offset by exactly the difference</span></li>
    </ul></div>''',
        "speak": "Read the two zeroed position lines against the formulas. Each one is the opposite of its part's joint position. The carriage joint is point two five meters up in the cad, so the correction moves it down by that much, to the origin. The code then moves it back up by point two five plus the elevator height. If the two halves disagree, the part is drawn offset by exactly the difference.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Zeroed Rotations</h2><ul>
      <li><span class="num">1</span><span>AdvantageScope: the pivot is at the origin while pointed forward along the X axis</span></li>
      <li><span class="num">2</span><span>zeroedRotations handle a part whose CAD does not point forward by default</span></li>
      <li><span class="num">3</span><span>Copy the robot's rotations into each component's zeroedRotations as a starting point, then adjust</span></li>
      <li><span class="num">4</span><span>No component poses at all: parts are drawn with the robot's own rotations and position</span></li>
      <li><span class="num">5</span><span>Fewer poses than parts: the parts without a pose are drawn in their default positions</span></li>
    </ul></div>''',
        "speak": "The pages describe the same idea for an arm segment: the pivot is at the origin while pointed forward along the X axis. Zeroed rotations handle a part whose cad is not pointing forward by default. When the whole robot needed rotations in lesson fifty point two, the parts usually need the same ones, so copy them in as a starting point. If a part is drawn in its default place, the pose array is missing or shorter than the part list.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Calibration Process (1)</h2><ul>
      <li><span class="num">1</span><span>1. Export the base model and every part in default positions; list the parts in the config with empty zeroed values</span></li>
      <li><span class="num">2</span><span>2. Publish a zero robot pose (new Pose2d()) and select it; switch to the Axes field</span></li>
      <li><span class="num">3</span><span>3. Fix the whole robot first: rotations, then position, until the base faces +X and sits on the origin</span></li>
    </ul></div>''',
        "speak": "Working out the zeroed numbers by hand is slow, so the pages give a procedure. It was not run when this lesson was written, so follow it with your real model. One, export the base and every part, and list the parts in the config with empty zeroed values. Two, publish a zero robot pose, select it, and switch to the axes field, which shows only the axes at the origin. Three, fix the whole robot first, until the base faces forward and sits on the origin.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Calibration Process (2)</h2><ul>
      <li><span class="num">1</span><span>4. Publish an array of zero poses, one new Pose3d() per part, and select it as the component poses</span></li>
      <li><span class="num">2</span><span>5. Fix each part: zeroedRotations, then zeroedPosition, until its pivot is on the origin pointing forward along X</span></li>
      <li><span class="num">3</span><span>6. Publish the real poses, computed from the real joint positions, as ComponentPoses does</span></li>
    </ul></div>''',
        "speak": "Four, publish an array of zero poses, one for each part, and select it as the component poses. Five, fix each part, adjusting its zeroed rotations and then its zeroed position, until the pivot sits on the origin, pointing forward. Six, publish the real poses, computed from the real joint positions, as the component poses class does.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Temporary Calibration Lines</div>
    <pre class="code"><code>// Temporary, for calibration only: zero poses for the Axes field
Logger.recordOutput("Robot/ZeroPose", new Pose2d());
Logger.recordOutput("Robot/ZeroComponentPoses", new Pose3d[] {new Pose3d(), new Pose3d()});</code></pre>''',
        "speak": "The temporary lines for steps two and four are only a few lines in the same side job. A zero robot pose, and an array with one zero pose for each of the two parts.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">After Calibration</h2><ul>
      <li><span class="num">1</span><span>Remove the temporary lines when step 6 works</span></li>
      <li><span class="num">2</span><span>Best check: drive the numbers by hand</span></li>
      <li><span class="num">3</span><span>Simulate the elevator to its top</span></li>
      <li><span class="num">4</span><span>The carriage should reach the top of the frame exactly when the logged height reads 1.2</span></li>
    </ul></div>''',
        "speak": "Remove the temporary lines when step six works. The most useful check afterwards is to drive the numbers by hand. Simulate the elevator to its top, and check that the carriage in advantage scope reaches the top of the frame at the same moment that the logged height reads one point two.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>An arm that moves backwards: positive pitch tips the front down</span></li>
      <li><span class="num">2</span><span>Parts in the wrong order: swapping two array entries swaps the parts</span></li>
      <li><span class="num">3</span><span>Forgetting that a pose is relative to the robot</span></li>
      <li><span class="num">4</span><span>A zero that does not match the CAD, such as re-zeroing the encoder (Lesson 41.4)</span></li>
    </ul></div>''',
        "speak": "Pitfalls. An arm that moves backwards; positive pitch tips the front down. Parts in the wrong order; swapping two entries swaps the parts. Forgetting that a pose is relative to the robot. And a zero that does not match the cad: the code's zero must be the cad's default position, so zeroing the encoder somewhere else shifts the picture.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Field coordinates in the component array: the parts go across the field</span></li>
      <li><span class="num">2</span><span>Calibrating the parts before the base</span></li>
      <li><span class="num">3</span><span>Adjusting position before rotation</span></li>
      <li><span class="num">4</span><span>Units: poses are in meters and radians, not centimeters or degrees</span></li>
      <li><span class="num">5</span><span>Recording the poses only sometimes: log the array every loop</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Field coordinates in the component array, which sends the parts across the field. Calibrating the parts before the base. Adjusting position before rotation. Units: poses are in meters and radians, and centimeters or degrees make a part vanish or spin. And recording the poses only sometimes; log the array every loop, so the parts follow the robot in a log and in a replay.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Each part: the zeroed config correction, then the logged component pose, then the robot pose</span></li>
      <li><span class="num">2</span><span>Component poses: one robot-relative array of Pose3d, in the order of the files and config entries</span></li>
      <li><span class="num">3</span><span>The code's joint position is the CAD joint position plus the mechanism's travel; a riding part adds the other mechanism's motion</span></li>
      <li><span class="num">4</span><span>Positive pitch about +Y tips the front down: a raised arm is negative; check the real mechanism</span></li>
      <li><span class="num">5</span><span>Calibrate on the Axes field: base first, then each part, then real poses</span></li>
    </ul></div>''',
        "speak": "Takeaways. Each part gets the zeroed correction, then the logged component pose, then the robot pose. Component poses are one robot-relative array, in the order of the files. A part that rides on another mechanism adds that mechanism's motion itself. A positive pitch tips the front down, so a raised arm is negative. Calibrate with zero poses on the axes field, base first, then each part. And try the mechanism two D first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Predict: elevator 0.9 m and arm 45 degrees give carriage Z 1.15, arm X 0.30, arm Z 1.45, pitch -45</span></li>
      <li><span class="num">2</span><span>Put ComponentPoses in a practice project and print the case</span></li>
      <li><span class="num">3</span><span>Add the zero-pose lines, run the simulation, choose the Axes field</span></li>
      <li><span class="num">4</span><span>Adjust rotations, then position, then each part's zeroed values</span></li>
      <li><span class="num">5</span><span>Switch to real poses, command the elevator up, and check the arm direction</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist, and it belongs to a team that has exported a robot with components. Predict the poses for an elevator at point nine meters and an arm raised forty-five degrees, then print them from the class. Add the zero pose lines, run the simulation, and calibrate the base and each part. Then switch to the real poses, command the elevator up, and check the arm direction against the real arm.",
    },
]
