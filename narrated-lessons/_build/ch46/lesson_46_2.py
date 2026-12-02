BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 46 &middot; Field Constants</div>
      <h1>The AprilTag Field Layout</h1>
      <p class="scr-sub">What is in a field layout, how WPILib stores it, and how to read it.</p>
    </div>''',
        "speak": "April tags are black and white square codes stuck to the field walls, and every tag has an I D number. A camera on the robot can measure where a tag is relative to the camera. To turn that into where the robot is on the field, the code also needs to know where the tag really is. That is the field layout: a table from tag I D to the tag's pose on the field. This lesson is about the table.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>What a layout is, and how to read its numbers</span></li>
      <li><span class="num">2</span><span>The six tags of the made-up example field</span></li>
      <li><span class="num">3</span><span>The layout file, in JSON</span></li>
      <li><span class="num">4</span><span>WPILib's Field class, and three ways to load it</span></li>
      <li><span class="num">5</span><span>Reading one tag with getTagPose</span></li>
      <li><span class="num">6</span><span>The origin options, and why to leave the origin alone</span></li>
    </ul></div>''',
        "speak": "Here is the plan. What a layout is, and how to read its numbers. The six tags of the made-up example field. The layout file, in jason. W P I lib's field class and three ways to load it. Reading one tag. And the origin options, and why to leave the origin alone. The example field is the sixteen by eight one from lesson forty-six point one. Its tags are an example, not a real game's.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Layout Is</h2><ul>
      <li><span class="num">1</span><span>A list of tags: each entry has an ID and a 3D pose (Pose3d)</span></li>
      <li><span class="num">2</span><span>A position (x, y, z) in meters and a 3D rotation</span></li>
      <li><span class="num">3</span><span>The vision math that combines the tag with the camera belongs to a later chapter</span></li>
      <li><span class="num">4</span><span>This lesson is about the table</span></li>
    </ul></div>''',
        "speak": "A layout is a list of tags. Each entry has an I D and a three-D pose: a position, X, Y and Z, in meters, and a three-D rotation. The vision math that combines the camera's measurement with the layout belongs to a later chapter. This lesson is about the table itself.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Rules for Reading the Numbers</h2><ul>
      <li><span class="num">1</span><span>A tag's pose is the center of the tag</span></li>
      <li><span class="num">2</span><span>A zero rotation is an upright tag facing +X, toward the blue alliance wall</span></li>
      <li><span class="num">3</span><span>A positive yaw is counter-clockwise, seen from above</span></li>
      <li><span class="num">4</span><span>Blue-wall tags face -X: yaw 180. Red-wall tags face +X: yaw 0</span></li>
    </ul></div>''',
        "speak": "Three rules from W P I lib's field class tell you how to read the numbers. A tag's pose is the center of the tag. A zero rotation is an upright tag facing positive X, toward the blue wall. And a positive yaw, turning about the vertical axis, is counter-clockwise seen from above. So a tag on the blue wall faces into the field, which is negative X, and its yaw is one hundred eighty. A tag on the red wall has yaw zero.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Six Tags of the Example Field</h2><ul>
      <li><span class="num">1</span><span>Tag 1: (8, 2), 1.5 high, yaw 180: blue wall, upper half</span></li>
      <li><span class="num">2</span><span>Tag 2: (8, -2), 1.5 high, yaw 180: blue wall, lower half</span></li>
      <li><span class="num">3</span><span>Tag 3: (-8, 2), 1.5 high, yaw 0: red wall, upper half</span></li>
      <li><span class="num">4</span><span>Tag 4: (-8, -2), 1.5 high, yaw 0: red wall, lower half</span></li>
      <li><span class="num">5</span><span>Tag 5: (0, 4), 1.2 high, yaw -90: side wall at +Y, facing -Y</span></li>
      <li><span class="num">6</span><span>Tag 6: (0, -4), 1.2 high, yaw 90: side wall at -Y, facing +Y</span></li>
    </ul></div>''',
        "speak": 'Here are the six tags. Tag one is at eight, two, one and a half meters high, yaw one hundred eighty: the blue wall, upper half. Tag two is at eight, negative two, the blue wall, lower half. Tags three and four are on the red wall, at negative eight, with yaw zero. Tag five is on the side wall at positive Y, one point two meters high, facing negative Y, yaw negative ninety. Tag six is on the opposite side wall, yaw ninety.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Do Not Type an Official Layout by Hand</h2><ul>
      <li><span class="num">1</span><span>FIRST publishes the official tag positions, and WPILib ships them</span></li>
      <li><span class="num">2</span><span>Typing is only for a made-up field like ours</span></li>
      <li><span class="num">3</span><span>Or to understand what the file holds</span></li>
    </ul></div>''',
        "speak": 'For a real season you will not type a layout by hand. First publishes the official tag positions, and W P I lib ships them. Typing is only for a made-up field like ours, or to understand what the file holds.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Layout File</h2><ul>
      <li><span class="num">1</span><span>WPILib stores a field as a JSON file</span></li>
      <li><span class="num">2</span><span>The field's name, its length and width, and a list of tags</span></li>
      <li><span class="num">3</span><span>A tag's rotation is a quaternion: four numbers for a 3D rotation</span></li>
      <li><span class="num">4</span><span>Yaw 0: W 1, Z 0. Yaw 180: W 0, Z 1</span></li>
      <li><span class="num">5</span><span>Yaw 90 or -90: W 0.7071, Z 0.7071 or Z -0.7071</span></li>
      <li><span class="num">6</span><span>The numbers use the 2027 system from Lesson 46.1</span></li>
    </ul></div>''',
        "speak": "W P I lib stores a field as a jason file: the field's name, its length and width, and a list of tags. A tag's rotation is stored as a quaternion, four numbers that describe a three-D rotation. You never compute them by hand. For a tag that only turns about the vertical axis, yaw zero is W one, Z zero. Yaw one hundred eighty is W zero, Z one. And yaw ninety or negative ninety uses point seven oh seven one.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Example Field's Layout File</div>
    <pre class="code"><code>{
  "name": "Example Field",
  "season": "example",
  "game": "Example Game",
  "field-dimensions": { "length": 16.0, "width": 8.0 },
  "program": "frc",
  "field-tags": [
    { "ID": 1, "pose": { "translation": { "x": 8.0, "y": 2.0, "z": 1.5 }, "rotation": { "quaternion": { "W": 0.0, "X": 0.0, "Y": 0.0, "Z": 1.0 } } } },
    { "ID": 2, "pose": { "translation": { "x": 8.0, "y": -2.0, "z": 1.5 }, "rotation": { "quaternion": { "W": 0.0, "X": 0.0, "Y": 0.0, "Z": 1.0 } } } },
    { "ID": 3, "pose": { "translation": { "x": -8.0, "y": 2.0, "z": 1.5 }, "rotation": { "quaternion": { "W": 1.0, "X": 0.0, "Y": 0.0, "Z": 0.0 } } } },
    { "ID": 4, "pose": { "translation": { "x": -8.0, "y": -2.0, "z": 1.5 }, "rotation": { "quaternion": { "W": 1.0, "X": 0.0, "Y": 0.0, "Z": 0.0 } } } },
    { "ID": 5, "pose": { "translation": { "x": 0.0, "y": 4.0, "z": 1.2 }, "rotation": { "quaternion": { "W": 0.7071067811865476, "X": 0.0, "Y": 0.0, "Z": -0.7071067811865476 } } } },
    { "ID": 6, "pose": { "translation": { "x": 0.0, "y": -4.0, "z": 1.2 }, "rotation": { "quaternion": { "W": 0.7071067811865476, "X": 0.0, "Y": 0.0, "Z": 0.7071067811865476 } } } }
  ]
}</code></pre>''',
        "speak": "Here is the example field's file. The numbers use the twenty twenty-seven system from lesson forty-six point one, with the origin at the center of the field. A real field file also has an optional field image entry for dashboards, which our made-up field leaves out.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">WPILib's Field Class</h2><ul>
      <li><span class="num">1</span><span>org.wpilib.fields.Field holds one field: name, length, width, tag layout</span></li>
      <li><span class="num">2</span><span>Three ways to get a Field</span></li>
      <li><span class="num">3</span><span>The code in this lesson is text only: it needs WPILib's library</span></li>
      <li><span class="num">4</span><span>It was checked against WPILib's source, not run on the course's code checker</span></li>
    </ul></div>''',
        "speak": "The field class holds one field: its name, its length and width, and its tag layout. Because it needs W P I lib's library, the code in this lesson is text only. It is not something the course's code checker can run, so it was checked against W P I lib's source instead. There are three ways to get a field.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Three Ways to Get a Field</div>
    <pre class="code"><code>Field official = Field.loadField(Fields.DEFAULT_FIELD);

Field fromFile = Field.loadFromFile(Path.of("src/main/deploy/example-field.json"));

Field fromJar = Field.loadFromResource("/example-field.json");</code></pre>''',
        "speak": 'Load field loads one of the official fields. Load from file reads a jason file from disk. Load from resource reads a file packed inside the program itself.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Each Loader Does</h2><ul>
      <li><span class="num">1</span><span>loadField(Fields...): an official field that ships inside WPILib</span></li>
      <li><span class="num">2</span><span>Fields is an enum, with DEFAULT_FIELD as the default one</span></li>
      <li><span class="num">3</span><span>Some seasons have more than one field version: ask a mentor which your events use</span></li>
      <li><span class="num">4</span><span>loadFromFile(path): a JSON file on disk; src/main/deploy is copied on every deploy</span></li>
      <li><span class="num">5</span><span>loadFromResource(path): a file packed inside the program</span></li>
    </ul></div>''',
        "speak": "Load field takes an entry of the fields enum, one per official field. Some seasons come in more than one version of the field, with slightly different tag positions, so your team must pick the one that matches its events. Ask a mentor. Load from file reads from disk, and a file in the project's source main deploy folder is copied to the robot on every deploy. Load from resource reads a file inside the program.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Load the Layout Once</h2><ul>
      <li><span class="num">1</span><span>The file loaders throw an IOException if the file is missing or damaged</span></li>
      <li><span class="num">2</span><span>Load once, when the class is first used, into a static final field</span></li>
      <li><span class="num">3</span><span>Reading and parsing a file is slow</span></li>
      <li><span class="num">4</span><span>Never in a loop that runs 50 times a second</span></li>
    </ul></div>''',
        "speak": 'The file loaders throw an I O exception if the file is missing or damaged. A robot should load the layout once, when the class is first used, and keep it in a static final field. Reading and parsing a file is slow, and it must never happen in a loop that runs fifty times a second. Here is loading code for the example field.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The FieldLayout Class</div>
    <pre class="code"><code>import java.io.IOException;
import java.io.UncheckedIOException;
import org.wpilib.fields.Field;
import org.wpilib.system.Filesystem;

public final class FieldLayout
{
    private FieldLayout() {}

    public static final Field LAYOUT = load();

    private static Field load()
    {
        try
        {
            return Field.loadFromFile(
                Filesystem.getDeployDirectory().toPath().resolve("example-field.json"));
        }
        catch (IOException e)
        {
            throw new UncheckedIOException("Could not load the field layout", e);
        }
    }
}</code></pre>''',
        "speak": "The class has a private constructor and one public static final field, layout, set by a load method. The load method finds the deploy folder the way W P I lib's filesystem class does, resolves the example field file, and loads it. It catches the I O exception and rethrows it as an unchecked exception with a clear message.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Fail at Startup</h2><ul>
      <li><span class="num">1</span><span>If the file cannot be read, the program fails right at startup with a clear message</span></li>
      <li><span class="num">2</span><span>Far better than a robot that drives to the wrong place</span></li>
      <li><span class="num">3</span><span>getFieldLength() and getFieldWidth() are in meters</span></li>
      <li><span class="num">4</span><span>The dimensions come from the same file as the tags</span></li>
    </ul></div>''',
        "speak": 'If the file cannot be read, the robot program fails right at startup with a clear message, which is far better than a robot that drives to the wrong place. The class also gives you get field length and get field width, both in meters, so the dimensions come from the same file as the tags.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading One Tag</div>
    <pre class="code"><code>Optional&lt;Pose3d&gt; tag = FieldLayout.LAYOUT.getTagPose(5);

if (tag.isPresent())
{
    Pose2d onTheFloor = tag.get().toPose2d();
}</code></pre>''',
        "speak": 'Get tag pose looks up a tag by I D. It returns an optional pose three d, not a pose three d. If the tag is present, to pose two d flattens it to a pose on the floor.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Optional, and Why toPose2d</h2><ul>
      <li><span class="num">1</span><span>The ID might not exist: a camera can misread a shape as a tag, or see a tag from a different game</span></li>
      <li><span class="num">2</span><span>This is the Optional of Chapter 24: check isPresent() or use orElse; never call get() blindly</span></li>
      <li><span class="num">3</span><span>toPose2d() drops the height and keeps the floor position and the yaw</span></li>
      <li><span class="num">4</span><span>Use it when the rest of your code, like the pose estimator, works in 2D</span></li>
    </ul></div>''',
        "speak": 'It returns an optional because the I D might not exist. The camera can misread a shape as a tag, or see a tag from a different game. This is the optional of chapter twenty-four in a real W P I lib method: check is present, or use or else, and never call get blindly. To pose two d drops the height and keeps the floor position and the yaw. Use it when the rest of your code, such as the pose estimator, works in two dimensions.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">What Tag 5 Gives</div>
    <pre class="code"><code>Pose3d tag5 = new Pose3d(0.0, 4.0, 1.2, Rotation3d.fromDegrees(0.0, 0.0, -90.0));
Pose2d onTheFloor = tag5.toPose2d();

System.out.println(onTheFloor);
System.out.println(tag5.getZ());</code></pre>
    <pre class="code"><code>Pose2d(Translation2d(X: 0.00, Y: 4.00), Rotation2d(Rads: -1.57, Deg: -90.00))
1.2</code></pre>''',
        "speak": "Here is what get tag pose for tag five gives. The three-D pose is built by hand, because the field class cannot run in the course's code checker, but pose three d can. The floor pose is X zero, Y four, heading negative ninety degrees, and the height is one point two.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Result</h2><ul>
      <li><span class="num">1</span><span>The tag is on the side wall at y = 4</span></li>
      <li><span class="num">2</span><span>It faces -Y: heading -90 degrees</span></li>
      <li><span class="num">3</span><span>It is 1.2 meters off the floor</span></li>
    </ul></div>''',
        "speak": 'The tag is on the side wall at Y four, facing negative Y, which is heading negative ninety degrees, and it is one point two meters off the floor.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Origin Options</div>
    <pre class="code"><code>field.setOrigin(Field.OriginPosition.FIELD_CENTER);</code></pre>''',
        "speak": 'The field can hand tag poses back relative to a different origin, with set origin. This line sets it to field center.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Origin Options</h2><ul>
      <li><span class="num">1</span><span>FIELD_CENTER: the center of the field, +X toward the blue wall (the 2027 default)</span></li>
      <li><span class="num">2</span><span>BLUE_ALLIANCE_WALL_RIGHT_SIDE: right corner of the blue wall, facing into the field (2026 and earlier)</span></li>
      <li><span class="num">3</span><span>RED_ALLIANCE_WALL_RIGHT_SIDE: right corner of the red wall, facing into the field</span></li>
      <li><span class="num">4</span><span>getTagPose applies relativeTo(origin) to the stored pose (Lesson 33.3)</span></li>
    </ul></div>''',
        "speak": 'There are three origins. Field center is the center of the field, with positive X toward the blue wall: the twenty twenty-seven default. Blue alliance wall right side is the right corner of the blue wall, facing into the field: the system of twenty twenty-six and earlier. And red alliance wall right side is the right corner of the red wall. Get tag pose simply applies relative to, from lesson thirty-three point three, to the stored pose.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Same Tag, Three Origins</div>
    <pre class="code"><code>double length = 16.0;
double width = 8.0;
Pose2d blueRight = new Pose2d(length / 2.0, width / 2.0, Rotation2d.PI);
Pose2d redRight = new Pose2d(-length / 2.0, -width / 2.0, Rotation2d.ZERO);

System.out.println("Field center: " + onTheFloor);
System.out.println("Blue wall right: " + onTheFloor.relativeTo(blueRight));
System.out.println("Red wall right: " + onTheFloor.relativeTo(redRight));</code></pre>
    <pre class="code"><code>Field center: Pose2d(Translation2d(X: 0.00, Y: 4.00), Rotation2d(Rads: -1.57, Deg: -90.00))
Blue wall right: Pose2d(Translation2d(X: 8.00, Y: 0.00), Rotation2d(Rads: 1.57, Deg: 90.00))
Red wall right: Pose2d(Translation2d(X: 8.00, Y: 8.00), Rotation2d(Rads: -1.57, Deg: -90.00))</code></pre>''',
        "speak": "You can see what each origin does by doing the same thing to tag five with pose two d. The same tag has three different sets of numbers: X zero, Y four at the center, X eight, Y zero from the blue wall's right corner, and X eight, Y eight from the red wall's.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Leave the Origin at FIELD_CENTER</h2><ul>
      <li><span class="num">1</span><span>Everything in this chapter, and the rest of the course, assumes the center origin</span></li>
      <li><span class="num">2</span><span>Move one origin and forget another: a robot that is accurate and wrong</span></li>
      <li><span class="num">3</span><span>setOrigin changes the Field object itself: every later getTagPose, from every file, sees it</span></li>
      <li><span class="num">4</span><span>Need another system for one tool? Convert that one number (Lesson 46.1) and leave Field alone</span></li>
    </ul></div>''',
        "speak": 'The other origins exist so that a tool or an old program written for them can still read the layout. Leave the origin at field center. Everything else in this chapter assumes it, and a team that moves one origin and forgets another gets a robot that is accurate and wrong. Set origin changes the field object itself, so every later call, from every file, sees the new origin. If you need another system for one tool, convert that one number and leave the shared field alone.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 1</h2><ul>
      <li><span class="num">1</span><span>Calling get() on a missing tag: use isPresent() or orElse</span></li>
      <li><span class="num">2</span><span>Loading the layout every loop: load once into a static final field</span></li>
      <li><span class="num">3</span><span>Changing the origin and forgetting: it affects every later caller</span></li>
      <li><span class="num">4</span><span>Using last year's layout: IDs and positions change every season</span></li>
    </ul></div>''',
        "speak": "Common pitfalls. Calling get on a missing tag throws, so check is present or use or else. Loading the layout every loop: load it once into a static final field. Changing the origin and forgetting, because it affects every later caller. And using last year's layout, when tag I Ds and positions change every season.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 2</h2><ul>
      <li><span class="num">1</span><span>Typing an official layout by hand: one typo moves the robot's idea of where it is</span></li>
      <li><span class="num">2</span><span>Reading a tag pose as a place to stand: it is the tag's center, on the wall</span></li>
      <li><span class="num">3</span><span>Forgetting that a layout file has a coordinate system: compare one tag with the field drawing</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Typing an official layout by hand, where a typo in one tag moves the robot's whole idea of where it is. Reading a tag pose as a place to stand: it is the center of the tag, on the wall, facing out, and a robot scoring in front of a tag goes to a pose some distance in front of it. And forgetting that a layout file has a coordinate system. Compare one tag with the field drawing before trusting a file.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways, Part 1</h2><ul>
      <li><span class="num">1</span><span>A layout is a table from AprilTag ID to a Pose3d: the tag's center</span></li>
      <li><span class="num">2</span><span>Zero rotation is an upright tag facing +X; positive yaw is counter-clockwise</span></li>
      <li><span class="num">3</span><span>Blue-wall tags face -X (yaw 180); red-wall tags face +X (yaw 0)</span></li>
    </ul></div>''',
        "speak": "Key takeaways. A field layout is a table from april tag I D to a pose three d, the tag's center, where zero rotation means an upright tag facing positive X and positive yaw is counter-clockwise. A tag on the blue wall faces negative X, yaw one hundred eighty, and a tag on the red wall faces positive X, yaw zero.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways, Part 2</h2><ul>
      <li><span class="num">1</span><span>Field.loadField(Fields...) loads an official field; loadFromFile and loadFromResource load your own JSON; load once into a static final field</span></li>
      <li><span class="num">2</span><span>getTagPose(id) returns an Optional&lt;Pose3d&gt;, empty for an unknown ID; toPose2d() flattens it</span></li>
      <li><span class="num">3</span><span>Leave the origin at FIELD_CENTER</span></li>
      <li><span class="num">4</span><span>The Field class needs WPILib's library: it runs on the robot or in simulation, not in the course's code checker</span></li>
    </ul></div>''',
        "speak": "Load field loads an official field, and load from file or load from resource loads your own jason file. Load it once into a static final field. Get tag pose returns an optional, empty for an unknown I D, and to pose two d flattens it. The field returns tag poses relative to an origin; leave it at field center. And the field class needs W P I lib's library, so it runs on the robot or in simulation, not in the course's code checker.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Use the scratch GeometryPlay.java file again; do not commit it</span></li>
      <li><span class="num">2</span><span>Run the tag5 block, then the three-origin block, and check the second line against the Lesson 46.1 drawing</span></li>
      <li><span class="num">3</span><span>Create example-field.json in src/main/deploy and load it with Field.loadFromFile</span></li>
      <li><span class="num">4</span><span>getTagPose(5) holds a pose; getTagPose(7) is Optional.empty</span></li>
      <li><span class="num">5</span><span>Print getFieldLength() and getFieldWidth(): 16.0 and 8.0</span></li>
      <li><span class="num">6</span><span>Delete the scratch files, or keep them out of your commits</span></li>
    </ul></div>''',
        "speak": 'Now try it yourself. The lesson page has a checklist to try on your own laptop. Run the tag five block and the three-origin block in the scratch file. Then create the example field jason file in the deploy folder, load it, and read tag five. Tag seven should come back empty, because the example field has no tag seven. If the fields library is missing from your project, ask a mentor, because this lesson does not cover that setup.',
    },
]
