BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 50 &middot; AdvantageScope II: Custom 3D Assets</div>
      <h1>Best Practices and Troubleshooting</h1>
      <p class="scr-sub">Keep it working, keep it shared, and find the problem when the picture is wrong.</p>
    </div>''',
        "speak": "By now you can import a robot and make its parts move. This lesson is about keeping that working: a model small enough to run well, names and files a teammate can understand next season, assets stored under version control, and a method for finding the problem when the picture is wrong. It ends with a table of symptoms and causes.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Keep the model small</span></li>
      <li><span class="num">2</span><span>Names and order</span></li>
      <li><span class="num">3</span><span>Assets under version control</span></li>
      <li><span class="num">4</span><span>A method for when the picture is wrong, and the coordinate system trap</span></li>
      <li><span class="num">5</span><span>The troubleshooting table, and updates</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Keeping the model small. Names and order. Assets under version control. A method for when the picture is wrong, including one trap from the newer coordinate system. The troubleshooting table. And what to do after an advantage scope update.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Keep the Model Small</h2><ul>
      <li><span class="num">1</span><span>A model with every bolt and wire is heavy to draw 50 times a second, and heavy to share</span></li>
      <li><span class="num">2</span><span>Export STEP, not glTF straight from Onshape, then convert (Lesson 50.2)</span></li>
      <li><span class="num">3</span><span>In the converter, turn on Merge faces within the same part</span></li>
    </ul></div>''',
        "speak": "A model made from the whole cad, with every bolt, wire and bearing, can be heavy for a laptop to draw fifty times a second, and heavy to share. Exporting G L T F straight from on shape often produces very large files, so export step and convert it. And in the converter, turn on merge faces within the same part.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Simplification and Rendering Modes</h2><ul>
      <li><span class="num">1</span><span>AdvantageScope simplifies geometry by itself to keep drawing fast</span></li>
      <li><span class="num">2</span><span>Cinematic: shadows, lighting and high detail; needs a decent graphics card</span></li>
      <li><span class="num">3</span><span>Standard: the default, simplified models</span></li>
      <li><span class="num">4</span><span>Low Power: lower frame rate and detail, for weak laptops or battery</span></li>
      <li><span class="num">5</span><span>Set it in the preferences window; a separate 3D Mode (Battery) applies when unplugged</span></li>
    </ul></div>''',
        "speak": "Advantage scope simplifies the model's geometry by itself, and how much depends on the rendering mode. Cinematic has shadows, lighting and high detail, and needs a decent graphics card. Standard is the default. Low power gives a lower frame rate and detail, for weak laptops or battery life. A separate battery setting applies when unplugged. A good plan for a competition is a model that looks fine in standard.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Size Targets and Habits</h2><ul>
      <li><span class="num">1</span><span>The pages give no target file size: ask mentors what your laptops can handle, and watch the frame rate</span></li>
      <li><span class="num">2</span><span>Other guides suggest fewer triangles, plain materials and checking scale</span></li>
      <li><span class="num">3</span><span>Those are not in AdvantageScope's pages: treat them as questions for a CAD mentor</span></li>
      <li><span class="num">4</span><span>Habit: hide what nobody will see before exporting, like electronics and small fasteners</span></li>
    </ul></div>''',
        "speak": "The pages give no target for a file size, so ask your mentors what your team's laptops can handle, and watch the frame rate yourself. Other guides suggest fewer triangles, plain materials, and checking the scale. Those are reasonable, but treat them as questions for a cad mentor, not rules. A habit that needs no tool: before exporting, hide what nobody will see, like electronics and small fasteners.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When Simplification Gets in the Way</h2><ul>
      <li><span class="num">1</span><span>Simplification can remove or distort a thin arm or an intake tube</span></li>
      <li><span class="num">2</span><span>Put NOSIMPLIFY in the name of the mesh, in the CAD before export: that one mesh is left alone</span></li>
      <li><span class="num">3</span><span>Or set disableSimplification to true in config.json for the whole model</span></li>
      <li><span class="num">4</span><span>That is the heavy option: use it last</span></li>
    </ul></div>''',
        "speak": "Sometimes simplification removes or distorts a small part that matters, such as a thin arm or an intake tube. There are two ways to stop it. Put the string no simplify in the name of the mesh, in the cad before export, and advantage scope leaves that one mesh alone. Or set disable simplification to true in the config, which leaves the whole model alone. That is the heavy option, so use it last.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Names and Order (1)</h2><ul>
      <li><span class="num">1</span><span>Folder name starts with Robot_ and says which robot or year, such as Robot_ExampleBot2027</span></li>
      <li><span class="num">2</span><span>The name entry is what people see; it must be unique among robots</span></li>
      <li><span class="num">3</span><span>Use a name that tells versions apart, such as Example Robot (2027)</span></li>
      <li><span class="num">4</span><span>Your own folder wins over a bundled one of the same name</span></li>
    </ul></div>''',
        "speak": "Small habits make an asset folder understandable a year later. The folder name starts with the Robot prefix and says which robot or year. The name entry is what people see in the list, and it must be unique among robots, so use a name that tells two versions apart. Two assets with the same name leave only one, and your own folder wins over a bundled one.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Names and Order (2)</h2><ul>
      <li><span class="num">1</span><span>Write down the component order: 0 is the carriage, 1 is the arm, each zeroed with its sensor at 0.0</span></li>
      <li><span class="num">2</span><span>A README.md in the parent folder is safe: AdvantageScope ignores files that are not asset folders</span></li>
      <li><span class="num">3</span><span>Keep the CAD, the config and the code in step</span></li>
      <li><span class="num">4</span><span>The joint positions in ComponentPoses, the zeroedPosition lines and the CAD are three copies of one fact: change all three together</span></li>
    </ul></div>''',
        "speak": "Write down the component order. Model zero and model one mean nothing by themselves, so add a note saying zero is the carriage, one is the arm, each zeroed with its sensor at zero. A readme in the parent folder is safe. And keep the cad, the config and the code in step. The joint positions in the code, the zeroed position lines and the cad are three copies of the same fact, so change all three in one change.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Assets Under Version Control</h2><ul>
      <li><span class="num">1</span><span>Use Custom Assets Folder exists so assets can be stored under version control alongside robot code</span></li>
      <li><span class="num">2</span><span>1. Make a folder in the robot's repository, such as advantagescope-assets, with each asset in its own subfolder</span></li>
      <li><span class="num">3</span><span>2. Click Use Custom Assets Folder and choose that parent folder</span></li>
      <li><span class="num">4</span><span>3. Change assets like code (Lessons 29.3 and 29.4): branch, clear message, mentor merges the pull request</span></li>
      <li><span class="num">5</span><span>Your team may choose another folder or a separate repository: ask a mentor</span></li>
    </ul></div>''',
        "speak": "Advantage scope's pages say the custom assets folder option exists so assets can be stored under version control alongside robot code. That gives you history, review, and one shared copy. Make a folder in the robot's repository with each asset in its own subfolder. Choose that parent folder. And change assets the way you change code: on a branch, with a clear message, merged by a mentor through a pull request.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Committing a New Model (1)</div>
    <pre class="code"><code>git switch -c add-example-robot
git add advantagescope-assets/Robot_ExampleBot
git status -s</code></pre>
    <pre class="code"><code>A  advantagescope-assets/Robot_ExampleBot/config.json
A  advantagescope-assets/Robot_ExampleBot/model.glb</code></pre>''',
        "speak": "Committing a new model looks like this, in a scratch repository. The file here is a stand-in with random contents, not a real model. Switch to a new branch, add the asset folder, and check the status. The short status shows two files added: the config and the model.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Committing a New Model (2)</div>
    <pre class="code"><code>git commit -m "Add example robot model and config"
git push -u origin add-example-robot</code></pre>''',
        "speak": "Then commit with a message that says what you added, and push the branch, setting its upstream. After that, a mentor reviews the pull request as for any code change.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Binary Files Are Different</h2><ul>
      <li><span class="num">1</span><span>A .glb is binary: git diff prints only that the binary files differ</span></li>
      <li><span class="num">2</span><span>git log --stat shows only a size change such as Bin 40000 -&gt; 52000 bytes</span></li>
      <li><span class="num">3</span><span>The config.json next to it is text, and its changes show line by line</span></li>
      <li><span class="num">4</span><span>Keep the config small and the notes in words</span></li>
    </ul></div>''',
        "speak": "Some things are different about these files compared with code. A dot G L B is binary, so git cannot show what changed inside it. After a new export, git diff only says the binary files differ, and the log with stat shows a size change. The config next to it is text, and its changes show line by line. That is one more reason to keep the config small and the notes in words.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Good Habits for Model Commits</h2><ul>
      <li><span class="num">1</span><span>Describe the change in the commit message, since the diff cannot</span></li>
      <li><span class="num">2</span><span>Example: Lower elevator carriage by 2 cm in CAD, re-exported model_0.glb, updated zeroedPosition</span></li>
      <li><span class="num">3</span><span>Do not commit a new export every day: each commit stores another full copy</span></li>
      <li><span class="num">4</span><span>Keep the CAD itself in the CAD system: the .glb is a picture of the robot, not the design</span></li>
    </ul></div>''',
        "speak": "Describe the change in the commit message, since the diff cannot. For example, lower the elevator carriage by two centimeters in cad, re-exported model zero, updated the zeroed position. Do not commit a new export every day; each commit stores another full copy of a file that is hard to compare. And keep the cad itself in the cad system. The dot G L B is a picture of the robot, not the design.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When the Picture Is Wrong: a Method</h2><ul>
      <li><span class="num">1</span><span>1. The numbers: is the elevator height changing, in meters? Is the component array the right length?</span></li>
      <li><span class="num">2</span><span>2. The assets load: any Failed to load assets message? Is your robot in the Model list?</span></li>
      <li><span class="num">3</span><span>3. The base robot: on the Axes field with a zero pose, does it face +X at the origin?</span></li>
      <li><span class="num">4</span><span>4. Each component: with zero poses, is each joint on the origin? With real poses, does it move the right way?</span></li>
      <li><span class="num">5</span><span>5. The field: only now, is it on the right side, facing the right way?</span></li>
    </ul></div>''',
        "speak": "Most trouble is in one of five places, and they are quicker to rule out in this order, because each depends on the one before. One, the numbers: is the height changing, in meters, and is the array the right length? Two, do the assets load? Three, the base robot on the axes field. Four, each component, with zero poses and then real poses. Five, the field, and its coordinate system.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Coordinate System Mismatch (1)</h2><ul>
      <li><span class="num">1</span><span>Earlier-season fields default to the older Blue Wall system, for compatibility with pre-2027 WPILib</span></li>
      <li><span class="num">2</span><span>With 2027 code, a robot on an older field can appear on the opposite side, facing the wrong way</span></li>
      <li><span class="num">3</span><span>AdvantageScope shows a Legacy Coordinate System message about it</span></li>
    </ul></div>''',
        "speak": "The last step has one trap. Fields from earlier seasons are set up by default for the older blue wall system, for compatibility with older W P I lib. If your robot code uses the newer system, a robot drawn on an older field can appear on the opposite side of the field, facing the wrong way, and advantage scope shows a legacy coordinate system message.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Coordinate System Mismatch (2)</h2><ul>
      <li><span class="num">1</span><span>Fix: set the Coordinate System preference to Center/Red (Systemcore)</span></li>
      <li><span class="num">2</span><span>The default, Automatic, picks the system from the chosen field, so it keeps the older one on an older field</span></li>
      <li><span class="num">3</span><span>To read an old log from 2026 or earlier, choose the other way around</span></li>
      <li><span class="num">4</span><span>Poses on a dashboard do not say which system they use: remember which one your code used</span></li>
      <li><span class="num">5</span><span>For custom fields, the config's coordinateSystem entry sets the default (Lesson 50.1)</span></li>
    </ul></div>''',
        "speak": "The fix is the coordinate system option in the preferences window, set to center red, system core. The default, automatic, picks the system from the chosen field, so it keeps the older one on an older field. To read an old log, choose the other way around. Poses published to a dashboard do not say which system they use, so remember which one your code used.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Troubleshooting Table: Loading</h2><ul>
      <li><span class="num">1</span><span>Failed to load assets: bad JSON, no name, missing model.glb, or a missing model_N.glb. Check the prefix, validate the JSON, count files against components</span></li>
      <li><span class="num">2</span><span>Robot missing from the Model list: empty name, wrong folder, or a custom folder is on. Check name, folder and the Use Custom Assets Folder checkbox</span></li>
      <li><span class="num">3</span><span>A change does not show up: about five seconds delay, wrong folder or duplicate names. Wait, then check the setting</span></li>
    </ul></div>''',
        "speak": "Now the table, as sentences. Failed to load assets means a folder does not follow the format: bad jason, no name, a missing model, or a missing component file. Check the prefix, validate the jason, and count the files. A robot missing from the model list means an empty name, the wrong folder, or a custom folder switched on. A change that does not show up needs a few seconds, then check the folder setting and duplicate names.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Troubleshooting Table: Placement</h2><ul>
      <li><span class="num">1</span><span>Sideways or backwards: rotations are wrong. Adjust rotations before position, using the Axes field</span></li>
      <li><span class="num">2</span><span>Underground, floating or off to one side: position is wrong or the CAD origin is not the center on the floor</span></li>
      <li><span class="num">3</span><span>Tiny or enormous: different export units. Ask a CAD mentor; there is no scale setting</span></li>
      <li><span class="num">4</span><span>On the wrong side of the field: a coordinate system mismatch; check the Coordinate System preference</span></li>
    </ul></div>''',
        "speak": "Placement problems. The model faces sideways or backwards: the rotations are wrong, so adjust rotations before position on the axes field. Underground, floating or off to one side: the position is wrong, or the cad origin is not the robot's center on the floor. Tiny or enormous: the export used different units, so ask a cad mentor, because there is no scale setting. On the wrong side of the field: a coordinate system mismatch.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Troubleshooting Table: Parts (1)</h2><ul>
      <li><span class="num">1</span><span>A part never moves: poses not selected or not set to Component, or the array is empty or short. Check the type and the length</span></li>
      <li><span class="num">2</span><span>A part is drawn at its default place: fewer poses than parts, or the array is not attached to the robot</span></li>
      <li><span class="num">3</span><span>Parts are swapped: the array order differs from the files. Match model_N.glb, config entries and array</span></li>
      <li><span class="num">4</span><span>A part flies off across the field: a field pose was logged as a component pose. Use robot-relative poses</span></li>
    </ul></div>''',
        "speak": "Part problems. A part never moves: the component poses are not selected, not set to component, or the array is empty or too short. A part is drawn at its default place: fewer poses than parts, or the array is not attached to the robot. Parts are swapped: the array order differs from the files. A part flies off across the field: a field pose was logged as a component pose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Troubleshooting Table: Parts (2)</h2><ul>
      <li><span class="num">1</span><span>A part is offset by a constant: the code's joint position and the config's zeroedPosition disagree. Make them opposites of the CAD joint position</span></li>
      <li><span class="num">2</span><span>An arm moves backwards: pitch sign. Negate the angle</span></li>
      <li><span class="num">3</span><span>The arm does not follow the elevator: add the elevator's travel to the arm's Z</span></li>
      <li><span class="num">4</span><span>A thin part disappears or looks odd: simplification. NOSIMPLIFY or disableSimplification</span></li>
      <li><span class="num">5</span><span>The 3D view is slow: heavy model or demanding mode. Use Standard or Low Power, and trim the model</span></li>
    </ul></div>''',
        "speak": "More part problems. A part offset by a constant amount: the code's joint position and the config's zeroed position disagree, so make them opposites. An arm moves backwards: the pitch sign, so negate the angle. The arm does not follow the elevator: add the elevator's travel to its height. A thin part disappears: simplification, so use no simplify. And a slow view: use standard or low power, and trim the model.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">After an AdvantageScope Update</h2><ul>
      <li><span class="num">1</span><span>A new major version arrives every January, before the season</span></li>
      <li><span class="num">2</span><span>The asset format is documented for each version</span></li>
      <li><span class="num">3</span><span>After updating, open your robot in the 3D Field and run the method once</span></li>
      <li><span class="num">4</span><span>Keep your own copy of the assets in the repository</span></li>
      <li><span class="num">5</span><span>A new version may not read an old config the same way: some older field configs are no longer accepted</span></li>
    </ul></div>''',
        "speak": "Advantage scope gets a new major version every January, before the season starts, and the asset format is documented for each version. After you update, open your robot in the three D field and run the method above once. Keep your own copy of the assets in the repository, because a new version is not guaranteed to read an old config the same way.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Exporting everything: hide what no one sees before exporting</span></li>
      <li><span class="num">2</span><span>Trusting the picture before the numbers</span></li>
      <li><span class="num">3</span><span>Not recording the component order</span></li>
      <li><span class="num">4</span><span>Changing the CAD but not the config and the code: change all three in one commit</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Exporting everything; hide what no one will see. Trusting the picture before the numbers; if the logged values are wrong, no config will fix the drawing. Not recording the component order. And changing the cad but not the config and the code; the joint positions live in three places, so change all three in one commit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Expecting Git to show a model's changes: only the commit message can say</span></li>
      <li><span class="num">2</span><span>Committing every re-export</span></li>
      <li><span class="num">3</span><span>Using the wrong coordinate system for the log: a 2026 log needs the older one</span></li>
      <li><span class="num">4</span><span>Switching on disableSimplification for the whole robot first: try NOSIMPLIFY on one mesh</span></li>
      <li><span class="num">5</span><span>Forgetting to re-test after an update</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Expecting git to show a model's changes; only the commit message can say. Committing every re-export. Using the wrong coordinate system for the log, since an older log needs the older setting. Switching on disable simplification for the whole robot first; try no simplify on the one mesh that needs it. And forgetting to re-test after an update.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Export STEP, convert with Merge faces, hide small parts, test in Standard mode</span></li>
      <li><span class="num">2</span><span>Use NOSIMPLIFY in a mesh name for one part; disableSimplification only as a last resort</span></li>
      <li><span class="num">3</span><span>Robot_ prefix, a unique name, and a note of which component is which and its zero</span></li>
      <li><span class="num">4</span><span>Assets in a parent folder in the repository; commit messages describe binary changes</span></li>
      <li><span class="num">5</span><span>Debug in order: numbers, assets load, base robot, each component, then the field and its coordinate system</span></li>
    </ul></div>''',
        "speak": "Takeaways. Export step, convert with merge faces, hide small parts, and test in standard mode. Use no simplify to protect one part, and disable simplification only as a last resort. Use the Robot prefix, a unique name, and notes saying which component is which. Keep assets in a parent folder in the repository, and describe changes in the commit message. Debug in order: the numbers, the assets, the base robot, each component, then the field.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>git init a scratch folder; add advantagescope-assets/Robot_Practice with config.json and model.glb</span></li>
      <li><span class="num">2</span><span>git switch -c add-practice-robot, add, and git status -s: two lines starting with A</span></li>
      <li><span class="num">3</span><span>Commit, then git log --stat --oneline: config.json with + signs, model.glb with Bin 0 -&gt;</span></li>
      <li><span class="num">4</span><span>Replace model.glb and run git diff: Binary files differ; change the name and diff again</span></li>
      <li><span class="num">5</span><span>Use Custom Assets Folder on advantagescope-assets; break it three ways and find the table row for each</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist, and it uses a scratch repository, so it costs nothing and touches nothing of the team's. You make a scratch repository with a practice robot folder, create a branch, and commit. You see that a changed model shows only as binary files differing, while the config shows line by line. Then you point advantage scope at the folder, break it three ways, and use the table to find which row fits each.",
    },
]
