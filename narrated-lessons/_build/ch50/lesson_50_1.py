BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 50 &middot; AdvantageScope II: Custom 3D Assets</div>
      <h1>Why Custom Assets? and the Types of Assets</h1>
      <p class="scr-sub">Is it worth the work, and what exactly can you add?</p>
    </div>''',
        "speak": "Advantage scope can draw your robot on a three D field. Out of the box it draws a stand-in robot that is not yours, with no elevator that rises and no arm that swings. This chapter teaches how to give advantage scope your own models, called assets. This first lesson asks two questions: is it worth the work, and what exactly can you add?",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>What the three D field draws by default</span></li>
      <li><span class="num">2</span><span>Why add your own, and is it worth it</span></li>
      <li><span class="num">3</span><span>The four types of asset</span></li>
      <li><span class="num">4</span><span>Robot, field and joystick assets</span></li>
      <li><span class="num">5</span><span>Robot poses and component poses</span></li>
    </ul></div>''',
        "speak": "Here is the plan. What the field draws by default. Why you would add your own, and whether it is worth it. The four types of asset, and what is inside each one. And the difference between a robot pose and a component pose, which matters for the next three lessons.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Assumed From Earlier</h2><ul>
      <li><span class="num">1</span><span>The 3D Field tab and logging poses (AdvantageScope I)</span></li>
      <li><span class="num">2</span><span>The Elevator from Chapters 43 to 48</span></li>
      <li><span class="num">3</span><span>The field coordinate system from Lesson 46.1</span></li>
      <li><span class="num">4</span><span>All names, sizes and numbers for the robot here are made up</span></li>
    </ul></div>''',
        "speak": "The chapter assumes you have used the three D field tab and logged poses to it. It uses the elevator from chapters forty-three to forty-eight, and the field coordinate system from lesson forty-six point one. Every name, size and number for the example robot is made up. The real model belongs to your team's cad.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What the 3D Field Draws by Default</h2><ul>
      <li><span class="num">1</span><span>Simple assets, such as the Evergreen fields, are included in the installation</span></li>
      <li><span class="num">2</span><span>Detailed assets, such as the current game's field, download in the background</span></li>
      <li><span class="num">3</span><span>Check them: Asset Download Status in the App or AdvantageScope menu</span></li>
      <li><span class="num">4</span><span>Teams that download from the authors also get recent robot models from Team 6328</span></li>
      <li><span class="num">5</span><span>A sample robot called KitBot is always included</span></li>
    </ul></div>''',
        "speak": "Advantage scope arrives with a small set of assets, and gets more by itself. Simple ones, like the evergreen fields, are in the installation. Detailed ones, like this season's field, download in the background. The asset download status item in the menu shows how that is going. A sample robot called kit bot is always included.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Is an Asset?</h2><ul>
      <li><span class="num">1</span><span>A model or an image, plus a small text file</span></li>
      <li><span class="num">2</span><span>The text file tells AdvantageScope how to use it</span></li>
      <li><span class="num">3</span><span>The built-in assets and yours use the same folder format</span></li>
      <li><span class="num">4</span><span>That shared format is what makes adding your own possible</span></li>
    </ul></div>''',
        "speak": "Everything in that list is an asset: a model or an image, plus a small text file that tells advantage scope how to use it. The assets that come with the program and the ones you add use the same folder format. That is what makes adding your own possible.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Add Your Own? (1)</h2><ul>
      <li><span class="num">1</span><span>Does the arm hit the bumper at its lowest angle? The stand-in has no arm, and its size is not yours</span></li>
      <li><span class="num">2</span><span>Did the elevator reach full height before the robot drove away? There is no part to move</span></li>
      <li><span class="num">3</span><span>Where was the camera, and what could it see? A custom robot can carry fixed cameras</span></li>
    </ul></div>''',
        "speak": "A robot drawn as a box shows where the robot went. A model of your own robot shows what it did. Does the arm hit the bumper at its lowest angle? The stand-in has no arm. Did the elevator reach full height before driving away? There is no part to move. Where was the camera? A custom robot can carry fixed cameras at the real positions.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Add Your Own? (2)</h2><ul>
      <li><span class="num">1</span><span>Does the vision pose match where the robot sat against the wall? Right size and origin make a ten centimeter error visible</span></li>
      <li><span class="num">2</span><span>Strategy meetings and driver training: students recognize their own robot</span></li>
      <li><span class="num">3</span><span>An anomaly is easier to spot when the picture is the right shape</span></li>
    </ul></div>''',
        "speak": "Does the vision pose match where the robot really sat against the wall? A model of the right size, with its origin in the right place, makes an error of ten centimeters visible. Strategy meetings and driver training also benefit, because students recognize their own robot. If the logged height says one point two meters and the carriage goes through the top of the frame, the mistake jumps out.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Is It Worth It? Three Options</h2><ul>
      <li><span class="num">1</span><span>Default robot: nothing to add, a stand-in moved by a pose, no work</span></li>
      <li><span class="num">2</span><span>A 2D mechanism: a Mechanism2d from the robot code, flat boxes in the side or front view, code only</span></li>
      <li><span class="num">3</span><span>A custom robot model: model files, a config file and poses in the code, real parts moving in 3D</span></li>
    </ul></div>''',
        "speak": "Custom assets are not the only way to see a mechanism. The documentation itself warns that articulated components can be complex and time-consuming. From least work to most, you have three options. The default robot, with no work. A mechanism two D published from the robot code, which is code only. Or a custom robot model, which needs a cad export, file setup, and code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try the Middle Option First</h2><ul>
      <li><span class="num">1</span><span>The 2D mechanism needs no files at all</span></li>
      <li><span class="num">2</span><span>Lessons 44.4 and 47.3 already publish one</span></li>
      <li><span class="num">3</span><span>If a flat picture answers the question, stop there</span></li>
      <li><span class="num">4</span><span>Use a custom model for real shapes and real space: clearance, reach, camera views, a recognizable robot</span></li>
    </ul></div>''',
        "speak": "The middle option needs no files at all, and lessons forty-four point four and forty-seven point three already publish one. If a flat picture answers your question, such as whether the arm is in the right place at the right time, stop there. Reach for a custom model when the question is about real shapes and real space: clearance, reach, camera views, or a picture people recognize.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Four Types of Asset</h2><ul>
      <li><span class="num">1</span><span>Field2d_: a flat top-down field picture for the 2D Field tab (config.json, image.png)</span></li>
      <li><span class="num">2</span><span>Field3d_: a 3D field model (config.json, model.glb, one model_N.glb per game piece)</span></li>
      <li><span class="num">3</span><span>Robot_: a 3D robot model (config.json, model.glb, one model_N.glb per moving part)</span></li>
      <li><span class="num">4</span><span>Joystick_: a controller picture with buttons and sticks marked (config.json, image.png)</span></li>
    </ul></div>''',
        "speak": "Every asset is a folder, and the folder name starts with its type. Field two D is a flat, top-down field picture, with a config dot jason and an image. Field three D is a three D field model, with a model dot G L B and one more file per game piece. Robot is a three D robot model, with one more file per moving part. Joystick is a controller picture.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Rules to Remember</h2><ul>
      <li><span class="num">1</span><span>Examples: Field2d_2023Field, Joystick_OperatorButtons, Robot_Dozer; this chapter uses Robot_ExampleBot</span></li>
      <li><span class="num">2</span><span>The folder name is never shown: only the prefix is read</span></li>
      <li><span class="num">3</span><span>The dropdown name comes from the name entry in config.json, and must be unique for each type</span></li>
      <li><span class="num">4</span><span>config.json is required; locales can add translated names</span></li>
    </ul></div>''',
        "speak": "Two rules. First, the folder name is not shown anywhere. Advantage scope only reads the prefix. The name you see in the dropdown lists comes from the name entry inside config dot jason, and it must be unique among assets of the same type. Second, config dot jason is required. It always holds the display name, and the rest depends on the type.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Robot Folder</div>
    <pre class="code"><code>Robot_ExampleBot/
  config.json
  model.glb        the frame and bumpers, no moving parts
  model_0.glb      component 0: the elevator carriage
  model_1.glb      component 1: the arm</code></pre>''',
        "speak": "A robot asset comes in two layers. The base model, model dot G L B, is the robot with its moving parts left out: the frame, the bumpers, the drivetrain. Each moving part is exported as its own file, model zero, model one, and so on. This layout for the example robot, with an elevator carriage and an arm, is an example, not real files.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Robot Config Holds</h2><ul>
      <li><span class="num">1</span><span>The rotations and offset that put the model in place, facing the right way</span></li>
      <li><span class="num">2</span><span>Any fixed cameras</span></li>
      <li><span class="num">3</span><span>One entry for each moving part</span></li>
      <li><span class="num">4</span><span>Lessons 50.2 and 50.3 build all of it</span></li>
    </ul></div>''',
        "speak": "A robot's config file also holds the rotations and offset that put the model in the right place and facing the right way, any fixed cameras, and one entry for each moving part. Lessons fifty point two and fifty point three build all of that.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Field Models</h2><ul>
      <li><span class="num">1</span><span>Most teams never make one: the season's fields come with AdvantageScope</span></li>
      <li><span class="num">2</span><span>The config gives rotations (red alliance on the left), real size in inches, driver stations, game pieces and AprilTags</span></li>
      <li><span class="num">3</span><span>coordinateSystem: center-red for the 2027 system, wall-blue for 2023 to 2026</span></li>
      <li><span class="num">4</span><span>AprilTags are always placed using center/red</span></li>
    </ul></div>''',
        "speak": "Seasons' fields come with advantage scope, so most teams never make one. A field config describes rotations, so the red alliance ends up on the left, its real size, driver stations, game pieces and April tags. It also names a coordinate system: center red for the newer system, wall blue for the older one. April tags are always placed with center red, whatever the field uses.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Joysticks</h2><ul>
      <li><span class="num">1</span><span>An image with components drawn on it: buttons, a two-axis stick, single axes, a touchpad</span></li>
      <li><span class="num">2</span><span>Each has a pixel position and a number for the controller input it shows</span></li>
      <li><span class="num">3</span><span>Two kinds of binding: SDL for the current Driver Station, NI for the old one</span></li>
      <li><span class="num">4</span><span>All new joysticks should use SDL; a set of layouts comes with the program</span></li>
    </ul></div>''',
        "speak": "A joystick asset is an image with a list of components drawn on it: buttons, a two axis stick, single axes and a touchpad. Each has a pixel position and a number saying which controller input it shows. Bindings come in two kinds, S D L for the current driver station, and N I for the old one. New joysticks should use S D L.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Robot Pose vs. Component Poses</h2><ul>
      <li><span class="num">1</span><span>Robot pose: a Pose2d or Pose3d in field coordinates, where the whole robot is</span></li>
      <li><span class="num">2</span><span>Component poses: an array of Pose3d in robot coordinates, where each part is</span></li>
      <li><span class="num">3</span><span>The origin is the published robot pose point, usually on the floor, not at the bellypan</span></li>
      <li><span class="num">4</span><span>Robot axes: +X forward, +Y left, +Z up (Chapter 33)</span></li>
    </ul></div>''',
        "speak": "Advantage scope draws a robot from two kinds of data. The robot pose, a pose two D or pose three D in field coordinates, says where the whole robot is. Component poses, an array of pose three D in robot coordinates, say where each part is, measured from the robot's own origin, usually on the floor. The robot's axes are forward, left, and up.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why the Two Kinds Matter</h2><ul>
      <li><span class="num">1</span><span>The first kind moves the whole model around the field</span></li>
      <li><span class="num">2</span><span>The second kind moves the parts relative to the model</span></li>
      <li><span class="num">3</span><span>A component pose logged in field coordinates by mistake makes the part fly off across the field</span></li>
      <li><span class="num">4</span><span>That is one of the first mistakes in Lesson 50.4</span></li>
    </ul></div>''',
        "speak": "The first kind moves the whole model around the field. The second kind moves the parts relative to the model. If you log a component pose in field coordinates by mistake, the part flies off across the field. That is one of the first mistakes in lesson fifty point four.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Building a custom model when a Mechanism2d would do</span></li>
      <li><span class="num">2</span><span>Thinking the folder name is the display name; two folders with one name give one entry</span></li>
      <li><span class="num">3</span><span>Naming a folder without the prefix: it is reported as an asset that failed to load</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Building a custom model when a mechanism two D would do; the documentation recommends trying the two D one first. Thinking the folder name is the display name; two folders with the same name give one entry. And naming a folder without the prefix: only the four prefixes are read, and anything else is reported as failed to load.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Putting moving parts inside the base model: they stay with the frame</span></li>
      <li><span class="num">2</span><span>Mixing up field and robot coordinates</span></li>
      <li><span class="num">3</span><span>Assuming a new model appears in every program: assets live on your laptop until shared</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Putting moving parts inside the base model, where they stay stuck to the frame; export each moving part on its own. Mixing up field and robot coordinates. And assuming a new model appears in every program. Assets live on your laptop, and a teammate will not have them unless the files are shared.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Without assets, AdvantageScope draws a stand-in robot; simple assets ship with it, detailed ones download</span></li>
      <li><span class="num">2</span><span>Try a 2D mechanism first; add a custom model for real shapes</span></li>
      <li><span class="num">3</span><span>An asset is a folder named TYPE_NAME with a config.json; the display name comes from name</span></li>
      <li><span class="num">4</span><span>A robot is a base model.glb plus one model_N.glb per moving part</span></li>
      <li><span class="num">5</span><span>The robot pose is in field coordinates; component poses are in robot coordinates</span></li>
    </ul></div>''',
        "speak": "Takeaways. Without assets you get a stand-in robot. Try a two D mechanism first, and add a custom model when you need real shapes. An asset is a folder named type underscore name, with a config file; the display name comes from the name entry. A robot is a base model plus one file per moving part. The robot pose is in field coordinates; component poses are in robot coordinates.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Open Asset Download Status from the App or AdvantageScope menu</span></li>
      <li><span class="num">2</span><span>Click Show Assets Folder and read the README.txt</span></li>
      <li><span class="num">3</span><span>Add a 3D Field tab and pick a field</span></li>
      <li><span class="num">4</span><span>Click the ? icon and find Robot, Ghost, Component and Mechanism</span></li>
      <li><span class="num">5</span><span>Write down which robot models you can pick, and ask a mentor which looks like yours</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. It only looks; nothing is added or changed. You check the asset download status, open the assets folder, add a three D field tab, open the help window to see which objects are children, and list the robot models on your laptop. Then ask a mentor which one is meant to look like your robot.",
    },
]
