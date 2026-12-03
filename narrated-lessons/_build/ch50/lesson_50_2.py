BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 50 &middot; AdvantageScope II: Custom 3D Assets</div>
      <h1>Importing Your Robot</h1>
      <p class="scr-sub">From your team's cad to a robot you can pick in the 3D Field tab.</p>
    </div>''',
        "speak": "Lesson fifty point one said what an asset is. This lesson gets one into advantage scope: from your team's cad, to a dot G L B file, to a folder with a config dot jason, to a robot you can pick in the three D field tab. It stops before the moving parts. For now the robot is one solid model, placed correctly on the field.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The whole journey, from CAD to config</span></li>
      <li><span class="num">2</span><span>Prepare the CAD, export STEP, convert to .glb</span></li>
      <li><span class="num">3</span><span>Make the folder and config.json: rotations, position, cameras</span></li>
      <li><span class="num">4</span><span>Pick the model, and what to do when an asset does not load</span></li>
      <li><span class="num">5</span><span>Sharing the folder, and AdvantageScope Lite</span></li>
    </ul></div>''',
        "speak": "Here is the plan. The whole journey. Preparing the cad, exporting step, and converting to dot G L B. Making the folder and the config file, with rotations, position and cameras. Picking the model, and what to do when an asset does not load. Then sharing the folder with the team, and advantage scope lite.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Not Run, So Every Step Has a Check</h2><ul>
      <li><span class="num">1</span><span>Nothing that touches CAD or files was run when the lesson was written</span></li>
      <li><span class="num">2</span><span>Each step comes with a check that tells you it worked</span></li>
      <li><span class="num">3</span><span>Robot_ExampleBot, every size and every number are made up</span></li>
    </ul></div>''',
        "speak": "A note on honesty. Every step that touches cad or files was not run when this lesson was written, because no model was made or converted. So each step comes with a check that tells you it worked. The names in the examples, and every size and number, are made up.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Whole Journey</div>
    <pre class="code"><code>Team CAD (Onshape)  -&gt;  STEP file  -&gt;  .glb file  -&gt;  Robot_ExampleBot folder  -&gt;  config.json  -&gt;  pick the model</code></pre>''',
        "speak": "Here is the whole journey in one line. Team cad in on shape, to a step file, to a dot G L B file, to a Robot underscore example bot folder, to a config dot jason, and finally you pick the model. Whether your team's cad lives in on shape, and who may export it, is a team decision, so ask a mentor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Who Does Each Step</h2><ul>
      <li><span class="num">1</span><span>1. Prepare the CAD: the CAD owner with a mechanical mentor; an assembly showing the base robot and each moving part in its default position</span></li>
      <li><span class="num">2</span><span>2. Export to STEP: same people; a .step file or files</span></li>
      <li><span class="num">3</span><span>3. Convert to binary glTF: same, or you; .glb files</span></li>
      <li><span class="num">4</span><span>4. Make the folder and config: you; Robot_ExampleBot with model.glb and config.json</span></li>
      <li><span class="num">5</span><span>5. Adjust rotation and position: you, with AdvantageScope open; a robot facing forward at the origin</span></li>
    </ul></div>''',
        "speak": "Five steps. One, prepare the cad, usually by the student who owns it with a mechanical mentor. Two, export to step. Three, convert to binary G L T F, giving dot G L B files. Four, you make the folder and the config. Five, you adjust rotation and position with advantage scope open, until the robot faces forward and sits at the origin.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 1: Prepare the CAD</h2><ul>
      <li><span class="num">1</span><span>Plan two layers: a base model with no moving parts, and one file per moving part</span></li>
      <li><span class="num">2</span><span>Export everything in default positions: elevator down, arm forward</span></li>
      <li><span class="num">3</span><span>Keep every export in the same CAD coordinate frame, from the same assembly, without moving the origin</span></li>
      <li><span class="num">4</span><span>A model with every bolt makes a large file; Lesson 50.4 returns to size</span></li>
    </ul></div>''',
        "speak": "Advantage scope wants the robot in two layers, a base model and one file per moving part. Plan the split before exporting. Export the base and every part in their default positions, like an elevator down and an arm forward. Keep every export in the same cad frame, so the pieces line up. And remember that a model with every bolt makes a large file.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 2: Export from Onshape to STEP</h2><ul>
      <li><span class="num">1</span><span>Onshape can export glTF directly, but the files are often very large and hard to manage</span></li>
      <li><span class="num">2</span><span>So export STEP and convert afterwards</span></li>
      <li><span class="num">3</span><span>1. Right-click the main assembly and choose Export</span></li>
      <li><span class="num">4</span><span>2. Make sure the format is STEP and click Export</span></li>
      <li><span class="num">5</span><span>3. Wait for the file to convert and download; it may take a few minutes</span></li>
    </ul></div>''',
        "speak": "On shape can export G L T F directly, but advantage scope's pages say this often produces very large files that are difficult to manage. They recommend exporting to step and converting afterwards. Right-click the main assembly and choose export. Make sure the format is step, and click export. Then wait; it may take a few minutes.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 3: Convert STEP to .glb (1)</h2><ul>
      <li><span class="num">1</span><span>AdvantageScope reads only binary glTF, the .glb format: all of a model's data in one file</span></li>
      <li><span class="num">2</span><span>The text form, .gltf, is not accepted</span></li>
      <li><span class="num">3</span><span>The pages use a free app called CAD Assistant</span></li>
      <li><span class="num">4</span><span>It is third-party software: ask a mentor before you install it</span></li>
    </ul></div>''',
        "speak": "Advantage scope reads only binary G L T F, the dot G L B format, which holds all of a model's data in one file. The text form, dot G L T F, is not accepted. The pages use a free application called cad assistant for the conversion. It is third-party software, so ask a mentor before you install it, as with anything new on a team laptop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 3: Convert STEP to .glb (2)</h2><ul>
      <li><span class="num">1</span><span>1. Open CAD Assistant and open the STEP file; wait for the import</span></li>
      <li><span class="num">2</span><span>2. Click the Save icon</span></li>
      <li><span class="num">3</span><span>3. Choose a location, and pick glb in the format drop-down</span></li>
      <li><span class="num">4</span><span>4. Click the gear icon and turn on Merge faces within the same part</span></li>
      <li><span class="num">5</span><span>5. Click Save again and wait; then rename the file model.glb</span></li>
    </ul></div>''',
        "speak": "In cad assistant, open the step file and wait for it to import. Click the save icon. Choose where to save, and pick G L B in the format drop-down. Click the gear icon and turn on merge faces within the same part. Click save again, wait for the export, and rename the file model dot G L B.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Check the Conversion</h2><ul>
      <li><span class="num">1</span><span>You have a file named model.glb</span></li>
      <li><span class="num">2</span><span>It is far smaller than the STEP file it came from</span></li>
      <li><span class="num">3</span><span>No CAD Assistant or Onshape? Ask a mentor for a .glb of the robot</span></li>
      <li><span class="num">4</span><span>Do not convert it some other way</span></li>
    </ul></div>''',
        "speak": "The check: you have a file named model dot G L B, and it is far smaller than the step file it came from. If you do not have cad assistant or on shape, ask a mentor for a dot G L B of the robot, rather than trying to convert it some other way.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 4: Make the Folder</h2><ul>
      <li><span class="num">1</span><span>In the App or AdvantageScope menu, click Show Assets Folder</span></li>
      <li><span class="num">2</span><span>Create Robot_ExampleBot inside it: the Robot_ prefix is what matters</span></li>
      <li><span class="num">3</span><span>Put model.glb in it</span></li>
      <li><span class="num">4</span><span>Create a text file named config.json next to it</span></li>
    </ul></div>''',
        "speak": "Open the user assets folder with the show assets folder menu item. Create a new folder inside it named Robot underscore example bot. The prefix is what matters; the rest is up to you. Put model dot G L B in it, and create a text file named config dot jason next to it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Complete Config, No Moving Parts Yet</div>
    <pre class="code"><code>{
  "name": "Example Robot",
  "rotations": [],
  "position": [0.0, 0.0, 0.0],
  "cameras": []
}</code></pre>''',
        "speak": "Here is a complete config for the example robot, with no moving parts yet. A name, an empty list of rotations, a position of zero, zero, zero, and an empty list of cameras.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Each Entry Does (1)</h2><ul>
      <li><span class="num">1</span><span>name: shown in the lists; required, and unique among robots</span></li>
      <li><span class="num">2</span><span>rotations: turns that point the model forward, each with an axis x, y or z and degrees</span></li>
      <li><span class="num">3</span><span>position: a shift in meters, [x, y, z], applied after the rotations</span></li>
      <li><span class="num">4</span><span>cameras: fixed camera positions; may be an empty list</span></li>
    </ul></div>''',
        "speak": "What each entry does. Name is shown in the lists. It is required, and unique among robots. Rotations is a list of turns that point the model forward, each with an axis, X, Y or Z, and a number of degrees. Position is a shift in meters, applied after the rotations. Cameras are fixed camera positions, and may be an empty list.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Each Entry Does (2)</h2><ul>
      <li><span class="num">1</span><span>components: one entry for each moving part (Lesson 50.3)</span></li>
      <li><span class="num">2</span><span>disableSimplification: true stops AdvantageScope simplifying the model (Lesson 50.4); optional</span></li>
      <li><span class="num">3</span><span>isFTC: true for an FTC field; leave it out for FRC</span></li>
    </ul></div>''',
        "speak": "Components holds one entry for each moving part, and lesson fifty point three covers it. Disable simplification, set to true, stops advantage scope from simplifying the model; that is optional, and lesson fifty point four covers it. And is F T C is only for F T C robots. Leave it out for F R C.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Points About the File</h2><ul>
      <li><span class="num">1</span><span>It must be valid JSON: no comments, so a // stops it from loading</span></li>
      <li><span class="num">2</span><span>The documentation's listing is a description, not a file</span></li>
      <li><span class="num">3</span><span>A wrong entry is silently replaced by its default: wrong type, or a misspelled name like rotation</span></li>
      <li><span class="num">4</span><span>Only name can make a config fail, if it is missing or empty</span></li>
      <li><span class="num">5</span><span>So when the model does something odd, check your spelling first</span></li>
    </ul></div>''',
        "speak": "Two points cause most first failures. The file must be valid jason. Advantage scope's page shows the format with notes after double slashes, but that listing is a description, not a file, and jason has no comments. And a wrong entry is silently replaced by its default. Only the name can make a config fail. So when the model does something you did not ask for, check spelling first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Rotations and Position</h2><ul>
      <li><span class="num">1</span><span>The CAD frame is not yet +X forward, +Y left, +Z up (Lesson 33.1)</span></li>
      <li><span class="num">2</span><span>rotations fix that; position then puts the origin at the center of the robot, on the floor</span></li>
      <li><span class="num">3</span><span>Rotations apply one after another, in the order listed, about the fixed X, Y or Z axis</span></li>
      <li><span class="num">4</span><span>KitBot is turned 90 degrees about z and shifted, because its model came from a different frame</span></li>
      <li><span class="num">5</span><span>Method: trial and error, rotations first, then position</span></li>
    </ul></div>''',
        "speak": "The cad file was drawn in whatever frame its author chose. Rotations fix that so the model faces forward, and position then moves it so the origin is at the center of the robot, on the floor. Rotations apply one after another, in the order listed, about the fixed axes, so order matters. The recommended method is trial and error: rotations first, then position.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Fixed Camera</div>
    <pre class="code"><code>{
  "name": "Front Camera",
  "rotations": [{ "axis": "y", "degrees": 20 }],
  "position": [0.2, 0.0, 0.8],
  "resolution": [960, 720],
  "fov": 100
}</code></pre>''',
        "speak": "If your robot has a vision camera or a driver camera, the cameras list lets advantage scope show the field from its point of view. One entry looks like this, with made-up numbers: a name, rotations, a position, a resolution, and a field of view.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Camera Details</h2><ul>
      <li><span class="num">1</span><span>position is in meters, relative to the robot; rotations apply first</span></li>
      <li><span class="num">2</span><span>resolution only sets the shape of the picture</span></li>
      <li><span class="num">3</span><span>fov is the horizontal field of view, in degrees</span></li>
      <li><span class="num">4</span><span>Every camera needs a non-empty name</span></li>
      <li><span class="num">5</span><span>To use one, right-click the 3D view and choose the fixed camera mode</span></li>
    </ul></div>''',
        "speak": "The position is in meters, relative to the robot, and the rotations apply first, as for the model. The resolution only sets the shape of the picture. The field of view is horizontal, in degrees. Every camera needs a name that is not empty. To use one, right-click the three D view and choose the fixed camera mode.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 5: Pick the Model</h2><ul>
      <li><span class="num">1</span><span>AdvantageScope looks for new assets about every five seconds, so no restart is needed</span></li>
      <li><span class="num">2</span><span>Drag a robot pose onto the Poses section</span></li>
      <li><span class="num">3</span><span>Right-click the object's name, or click its colored icon, and choose the Model option</span></li>
      <li><span class="num">4</span><span>The list shows the name from each config: look for Example Robot</span></li>
      <li><span class="num">5</span><span>Check: the model appears at the robot's pose</span></li>
    </ul></div>''',
        "speak": "Advantage scope looks for new assets about every five seconds, so you should not need to restart. In the three D field tab, drag a robot pose onto the poses section. Right-click the object's name, or click its colored icon, and choose your robot with the model option. The list shows the name from each config. The check: the model appears at the robot's pose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When an Asset Does Not Load</h2><ul>
      <li><span class="num">1</span><span>The error is titled Failed to load assets; the developer console lists the folders</span></li>
      <li><span class="num">2</span><span>The folder name starts with Robot_ (or another prefix) and holds config.json</span></li>
      <li><span class="num">3</span><span>The config is valid JSON with a non-empty name, and a name for every camera</span></li>
      <li><span class="num">4</span><span>The folder holds model.glb, and a model_N.glb for every entry in components</span></li>
    </ul></div>''',
        "speak": "If a folder cannot be used, advantage scope shows an error titled failed to load assets, and the developer console lists the folders that failed. A robot loads only when all of these are true. The folder name starts with the Robot prefix and holds config dot jason. The config is valid jason with a name. The folder holds model dot G L B, and a file for every component entry.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Duplicates and Priority</h2><ul>
      <li><span class="num">1</span><span>A folder that does not follow the naming convention counts as a failure</span></li>
      <li><span class="num">2</span><span>If two assets of one type share a name, only one is kept</span></li>
      <li><span class="num">3</span><span>Your user assets folder wins over a downloaded or bundled asset of the same name</span></li>
      <li><span class="num">4</span><span>Useful to replace a built-in model; surprising if you did not mean it</span></li>
    </ul></div>''',
        "speak": "A folder that does not follow the naming convention at all also counts as a failure. If two assets of one type share a name, only one is kept, and the one in your user assets folder wins over a downloaded or bundled asset of the same name. That is useful if you want to replace a built-in model, and surprising if you did not mean to.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Sharing the Folder with the Team</h2><ul>
      <li><span class="num">1</span><span>The user assets folder lives on one laptop</span></li>
      <li><span class="num">2</span><span>Click Use Custom Assets Folder and choose the parent folder holding your asset folders</span></li>
      <li><span class="num">3</span><span>Each asset sits in its own subfolder</span></li>
      <li><span class="num">4</span><span>While it is on, AdvantageScope reads that folder instead of the default one</span></li>
      <li><span class="num">5</span><span>Click the item again to switch back</span></li>
    </ul></div>''',
        "speak": "The user assets folder lives on one laptop. To keep your team's assets in one shared place, such as the robot's git repository, click use custom assets folder and choose the parent folder that holds your asset folders, each in its own subfolder. While that option is on, advantage scope reads that folder instead of the default one. Click the item again to switch back.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">AdvantageScope Lite</h2><ul>
      <li><span class="num">1</span><span>Runs in a web browser, from the Driver Station or the Systemcore web interface</span></li>
      <li><span class="num">2</span><span>In the Driver Station, nothing to install: open http://localhost:6768/ascope</span></li>
      <li><span class="num">3</span><span>Add assets by upload: File, then Upload Asset</span></li>
      <li><span class="num">4</span><span>Pick one zip for a single asset, or one zip holding several asset zips</span></li>
    </ul></div>''',
        "speak": "Advantage scope lite runs in a web browser, from the driver station or the system core web interface, with most of the desktop app's features. In the driver station nothing needs installing. In lite, assets are added by upload: choose file, then upload asset, and pick a zip, either one zip for a single asset, or one zip that contains several.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Lite Details</h2><ul>
      <li><span class="num">1</span><span>The pages offer zip files of the default assets as a starting point</span></li>
      <li><span class="num">2</span><span>Robot-side Lite on Systemcore is a different download and an Add Package card; ask a mentor</span></li>
      <li><span class="num">3</span><span>How a zip is laid out inside is not spelled out: ask a mentor, or test with a small asset</span></li>
    </ul></div>''',
        "speak": "The pages offer zip files of the default assets, so lite has something to start from. The robot-side lite on system core is a different download, with an add package card on the web interface; ask a mentor if your team uses it. How a zip should be laid out inside is not spelled out, so ask a mentor, or test with a small asset.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Exporting .gltf instead of .glb: the binary form is needed</span></li>
      <li><span class="num">2</span><span>Exporting glTF directly from Onshape: very large; export STEP and convert</span></li>
      <li><span class="num">3</span><span>Leaving // comments in config.json</span></li>
      <li><span class="num">4</span><span>Misspelling an entry or giving it the wrong shape: ignored without any error</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Exporting dot G L T F instead of dot G L B; the binary form is needed. Exporting G L T F directly from on shape, which is very large. Leaving double slash comments in the config file. And misspelling an entry or giving it the wrong shape, which is ignored without any error.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Forgetting name: the folder fails to load, and two robots with one name leave only one</span></li>
      <li><span class="num">2</span><span>A folder name that does not start with Robot_</span></li>
      <li><span class="num">3</span><span>Listing a component without its file: the whole robot fails to load</span></li>
      <li><span class="num">4</span><span>Adjusting position before rotation</span></li>
      <li><span class="num">5</span><span>Choosing a custom folder and forgetting the default one</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Forgetting the name, so the folder fails to load. A folder that does not start with the Robot prefix. Listing a component without its file, which makes the whole robot fail. Adjusting position before rotation. And choosing a custom folder and forgetting that the default folder is no longer read.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>The path: CAD, STEP, .glb, a Robot_ folder with model.glb and config.json; binary glTF only</span></li>
      <li><span class="num">2</span><span>Export the base and each part in default positions from the same frame; convert with CAD Assistant if a mentor approves</span></li>
      <li><span class="num">3</span><span>config.json is valid JSON with a name; rotations then position, in meters</span></li>
      <li><span class="num">4</span><span>The robot loads only if every listed file exists; otherwise Failed to load assets</span></li>
      <li><span class="num">5</span><span>Use Custom Assets Folder shares a parent folder; Lite uses Upload Asset with a zip</span></li>
    </ul></div>''',
        "speak": "Takeaways. The path is cad, step, dot G L B, then a Robot folder with a model and a config. Export from the same frame in default positions. The config must be valid jason with a name; rotations then position. The robot loads only if every listed file exists. Use custom assets folder shares a parent folder, and lite takes assets by upload, with a zip.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Make a scratch folder with a Robot_Practice folder; copy in a .glb from a mentor as model.glb</span></li>
      <li><span class="num">2</span><span>Create config.json with the name Practice Robot and check it is valid JSON</span></li>
      <li><span class="num">3</span><span>Use Custom Assets Folder, choose the parent, and pick the model in a 3D Field tab</span></li>
      <li><span class="num">4</span><span>Add a rotation, then a position, until it faces the long way and sits on the floor</span></li>
      <li><span class="num">5</span><span>Break it by renaming model.glb: Failed to load assets; rename it back, then undo</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. You need a dot G L B from a mentor, and you work in a scratch folder. Make a practice robot folder and a config, point advantage scope at the parent folder, and pick the model. Add a rotation and a position until it faces forward and sits on the floor. Then break it on purpose, watch the error, and undo everything.",
    },
]
