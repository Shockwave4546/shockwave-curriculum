BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 31 &middot; Dev Environment &amp; Tooling</div>
      <h1>The Toolbox</h1>
      <p class="scr-sub">Install WPILib, meet its VS Code, create a robot project, and put it on GitHub.</p>
    </div>''',
        "speak": "Every robot program you write ends up running on a robot, and getting it there takes a set of tools on your laptop. This lesson sets those tools up. You install W P I lib, meet its special copy of V S Code, create a robot project, and look inside one.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>31.1: install the tools, create a project</span></li>
      <li><span class="num">2</span><span>31.2: build and deploy to the robot</span></li>
      <li><span class="num">3</span><span>31.3: run the code in simulation on your laptop</span></li>
      <li><span class="num">4</span><span>31.4: driver laptop, dashboards, and the robot network</span></li>
    </ul></div>''',
        "speak": "Here's the plan for the chapter. This lesson is the toolbox. Lesson 31.2 builds and deploys code. 31.3 runs it in simulation on your laptop. And 31.4 covers the driver laptop, dashboards, and the robot's network.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">WPILib 2027</h2><ul>
      <li><span class="num">1</span><span>Written using the preview releases from late 2026</span></li>
      <li><span class="num">2</span><span>Needs a Systemcore with image 14 or newer</span></li>
      <li><span class="num">3</span><span>Needs the 2027 FIRST Driver Station</span></li>
      <li><span class="num">4</span><span>Older guides (roboRIO, NI Driver Station, 2026 WPILib VS Code) do not apply</span></li>
    </ul></div>''',
        "speak": "This course was written for W P I lib twenty twenty-seven using its preview releases from late twenty twenty-six. Some details can change before the season, so a mentor confirms the version the team uses. It needs a Systemcore with image fourteen or newer, and the 2027 FIRST Driver Station. If your screen doesn't match the lesson, tell a mentor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Toolbox Contents</h2><ul>
      <li><span class="num">1</span><span>Visual Studio Code: WPILib installs its own separate copy</span></li>
      <li><span class="num">2</span><span>The WPILib extension: adds the robot commands</span></li>
      <li><span class="num">3</span><span>A Java JDK: compiles and runs Java, leaves your JAVA_HOME alone</span></li>
      <li><span class="num">4</span><span>Gradle: the build tool (WPILib's additions are called GradleRIO)</span></li>
    </ul></div>''',
        "speak": "The installer puts a full robot setup on your laptop in one go. First, V S Code, the editor. W P I lib installs its own separate copy, even if you already have one, because settings that make W P I lib work could break your other projects. Then the W P I lib extension, which adds the robot commands. A Java J D K, which sits beside any Java you already have. And Gradle, the build tool.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Also Included</h2><ul>
      <li><span class="num">1</span><span>Gradle compiles your code, downloads libraries, and sends the program to the robot</span></li>
      <li><span class="num">2</span><span>WPILib tools: AdvantageScope, Elastic, Glass, OutlineViewer, SysId, the Data Log Tool, WPIcal</span></li>
      <li><span class="num">3</span><span>Offline documentation that works without internet</span></li>
    </ul></div>''',
        "speak": "Gradle compiles your code, downloads the libraries your project needs, and sends the program to the robot. You also get the W P I lib tools, like Advantage Scope, Elastic, Glass, Outline Viewer, Sys I D, the Data Log Tool, and W P I cal. And offline documentation, so the reference pages work without internet.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Check Your Laptop</h2><ul>
      <li><span class="num">1</span><span>Windows 11, 64-bit only (Arm-based Windows 11 is not supported)</span></li>
      <li><span class="num">2</span><span>macOS 15 or newer, Intel or Arm</span></li>
      <li><span class="num">3</span><span>Ubuntu 26.04, 64-bit (Debian 13, 64-bit, is also supported)</span></li>
    </ul></div>''',
        "speak": "Check your laptop. Windows eleven, sixty-four bit only. Arm-based Windows is not supported. Mac O S fifteen or newer, Intel or Arm. Or Ubuntu twenty-six oh four, sixty-four bit. Windows ten isn't blocked, but Microsoft ended support for it, so future releases may break. W P I lib installs into a separate folder for each year, so there's no need to uninstall last season.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Download the Installer</h2><ul>
      <li><span class="num">1</span><span>Go to the WPILib releases page on GitHub: github.com/wpilibsuite/allwpilib/releases</span></li>
      <li><span class="num">2</span><span>Scroll to Downloads and pick the file for your system and chip</span></li>
      <li><span class="num">3</span><span>Windows: .iso; Linux: .tar.gz; macOS: .dmg</span></li>
    </ul></div>''',
        "speak": "Download the installer from the W P I lib releases page on Git hub. Scroll to the Downloads section and click the file for your operating system and chip. It's a disk image on Windows, a tar dot G Z file on Linux, and a D M G on Mac.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Run the Installer</h2><ul>
      <li><span class="num">1</span><span>Windows 11: right-click the .iso, choose Mount, run WPILibInstaller.exe. No Mount? Extract with 7-Zip. If Windows protected your PC appears, choose More info, then Run anyway</span></li>
      <li><span class="num">2</span><span>macOS: double-click the .dmg, select WPILibInstaller, click Open on the warning</span></li>
      <li><span class="num">3</span><span>Linux: double-click will not work, so use a terminal</span></li>
    </ul></div>''',
        "speak": "How you open it depends on your system. On Windows, right-click the image, choose Mount, and run the installer. If Mount is missing, extract the image with Seven Zip. If Windows says it protected your P C, click More info, then Run anyway. On Mac, double-click the D M G, and select the installer. On Linux, a double-click won't work, so use a terminal.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Linux: Extract and Run</div>
    <pre class="code"><code>tar -xf WPILib_Linux-&lt;version&gt;.tar.gz
cd WPILib_Linux-&lt;version&gt;/
./WPILibInstaller</code></pre>''',
        "speak": "On Linux, go to the folder with the download and run three commands. Extract the archive with tar. Change into the new folder. Then run the installer. Replace the version placeholder with the version in your file's name.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Work Through the Installer</div>
    <div class="scr-steps">
      <div class="step"><span class="n">1</span><span>Press Start.</span></div>
      <div class="step"><span class="n">2</span><span>Choose Everything: VS Code, extensions, dependencies, a C++ compiler, the JDK, tools and documentation.</span></div>
      <div class="step"><span class="n">3</span><span>On Windows, choose Install for this User, unless a mentor says otherwise.</span></div>
      <div class="step"><span class="n">4</span><span>On the VS Code screen, choose Download for this computer only (about 300 MB), then Next.</span></div>
      <div class="step"><span class="n">5</span><span>Wait for the progress bar, then click Finish.</span></div>
    </div>''',
        "speak": "Now work through the installer. One, press Start. Two, choose Everything. That installs the full environment, plus the tools and documentation. Tools Only skips V S Code. Three, on Windows, choose Install for this User, which needs no administrator, unless a mentor says otherwise.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Then Finish the Job</h2><ul>
      <li><span class="num">1</span><span>Four: choose Download for this computer only. VS Code cannot be bundled for licensing reasons, so it downloads about 300 MB</span></li>
      <li><span class="num">2</span><span>Five: wait for the progress bar, then click Finish</span></li>
      <li><span class="num">3</span><span>macOS: drag VS Code to the Dock, then eject the installer image</span></li>
      <li><span class="num">4</span><span>Linux: you may need Allow Launching; for a SUID sandbox helper error, ask a mentor</span></li>
    </ul></div>''',
        "speak": "Four, on the V S Code screen, choose Download for this computer only. V S Code can't be bundled for licensing reasons, so it downloads, about three hundred megabytes. Five, wait for the progress bar and click Finish. On Mac, drag V S Code to the Dock afterward. On Linux, you may need to right-click the shortcut and choose Allow Launching. If you see a sandbox helper error, ask a mentor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Launch the Right VS Code</h2><ul>
      <li><span class="num">1</span><span>Launch 2027 WPILib VS Code, not a VS Code you installed yourself</span></li>
      <li><span class="num">2</span><span>Only the WPILib copy has the extension and the right paths</span></li>
      <li><span class="num">3</span><span>No WPILib in the Command Palette? You are probably in the wrong VS Code</span></li>
      <li><span class="num">4</span><span>Do not use Settings Sync, and do not install IntelliCode</span></li>
    </ul></div>''',
        "speak": "Always launch the copy named twenty twenty-seven W P I lib V S Code. Only that one has the extension and the right paths. If you type W P I lib into the Command Palette and nothing appears, you're probably in the wrong V S Code. Also, don't use Settings Sync between this copy and your regular one, and don't install the IntelliCode plugin. It breaks code completion in odd ways.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Command Palette</h2><ul>
      <li><span class="num">1</span><span>VS Code's search box for every action</span></li>
      <li><span class="num">2</span><span>Ctrl+Shift+P (Cmd+Shift+P on macOS), or the View menu</span></li>
      <li><span class="num">3</span><span>The WPILib logo, top right, opens it with WPILib already typed</span></li>
      <li><span class="num">4</span><span>All robot commands start with WPILib</span></li>
    </ul></div>''',
        "speak": "The Command Palette is V S Code's search box for every action. Open it with control shift P, or command shift P on a Mac, or from the View menu. In this copy there's also a small W P I lib logo in the top right corner. Clicking it opens the palette with W P I lib already typed in.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The WPILib Commands</h2><ul>
      <li><span class="num">1</span><span>Create a new project; Build Robot Code; Deploy Robot Code</span></li>
      <li><span class="num">2</span><span>Simulate Robot Code; Change Desktop Support Enabled Setting</span></li>
      <li><span class="num">3</span><span>Manage Vendor Libraries; Set Team Number</span></li>
      <li><span class="num">4</span><span>Start RioLog; Open API Documentation</span></li>
    </ul></div>''',
        "speak": "These are the commands you'll use in this chapter. Create a new project. Build Robot Code. Deploy Robot Code. Simulate Robot Code. Change Desktop Support Enabled Setting. Manage Vendor Libraries, for libraries from other companies. Set Team Number. Start Rio Log, which shows what your robot prints. And Open A P I Documentation.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Create a Robot Project</div>
    <div class="scr-steps">
      <div class="step"><span class="n">1</span><span>Project Type: an empty template for a base class, or an example project.</span></div>
      <div class="step"><span class="n">2</span><span>Language and Project Base: choose Java, then the base class or example.</span></div>
      <div class="step"><span class="n">3</span><span>Project and Configuration: Base Folder, Project Name, Create a New Folder, team number 4546, Enable Desktop Support.</span></div>
      <div class="step"><span class="n">4</span><span>Review and Create: check the settings, click Create Project.</span></div>
    </div>''',
        "speak": "To create a project, open the palette, type W P I lib, and choose Create a new project. The creator walks you through four pages. Project Type. Language and Project Base, where you choose Java. Project and Configuration, where you pick a folder and a name, type team number four five four six, and check Enable Desktop Support. Then Review and Create.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Creating the Project, Continued</h2><ul>
      <li><span class="num">1</span><span>Leave Create a New Folder checked</span></li>
      <li><span class="num">2</span><span>The team number is used in package names and to find the robot</span></li>
      <li><span class="num">3</span><span>Do not put the project in a folder that OneDrive syncs</span></li>
      <li><span class="num">4</span><span>Open later with Ctrl+K then Ctrl+O (Cmd+O on macOS)</span></li>
    </ul></div>''',
        "speak": "Leave Create a New Folder checked, so the project gets its own folder. The team number is used for package names and to find the robot when you deploy. Don't put the project in a folder that One Drive syncs. It interferes with the build system, and some Windows setups sync Documents and Desktop by default. VS Code offers to open the project when it's created.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Choosing a Base Class</h2><ul>
      <li><span class="num">1</span><span>OpModeRobot: recommended for most users; one class per routine</span></li>
      <li><span class="num">2</span><span>TimedRobot: periodic methods run every 20 ms</span></li>
      <li><span class="num">3</span><span>TimesliceRobot: extends TimedRobot with time slices</span></li>
      <li><span class="num">4</span><span>RobotBase: minimal, generally not recommended</span></li>
      <li><span class="num">5</span><span>Command-based templates (Commands v2 and v3): highly recommended for new teams</span></li>
    </ul></div>''',
        "speak": "The base class is the class your Robot class extends. Op Mode Robot is what W P I lib recommends for most users. You write one class per autonomous routine or teleoperated setup. Timed Robot has periodic methods that run every twenty milliseconds. Timeslice Robot adds time slices. Robot Base is minimal and generally not recommended. Command-based templates are highly recommended for new teams, and chapter twenty-five taught that style. Your mentors decide which one the team uses.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Is in a Robot Project</h2><ul>
      <li><span class="num">1</span><span>build.gradle: Gradle's settings file, holds includeDesktopSupport</span></li>
      <li><span class="num">2</span><span>src/main/java: your Java code</span></li>
      <li><span class="num">3</span><span>vendordeps/: files describing vendor libraries</span></li>
      <li><span class="num">4</span><span>gradlew: runs Gradle from a terminal</span></li>
      <li><span class="num">5</span><span>.gitignore: do not edit it, changing it can break offline deployment</span></li>
    </ul></div>''',
        "speak": "A new project is an ordinary Gradle project with a few robot parts. Build dot gradle holds the project's settings, like include Desktop Support. Source main java holds your code. The vendor deps folder describes any vendor libraries. Gradle W holds the script that runs Gradle from a terminal. And the git ignore file tells Git what to leave out. Don't edit it. Changing it can break offline deployment.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Put Your Project in Git</h2><ul>
      <li><span class="num">1</span><span>A project made in VS Code is not a repository yet</span></li>
      <li><span class="num">2</span><span>First create an empty repository on GitHub, with the README option off</span></li>
      <li><span class="num">3</span><span>Then open a terminal in the project's folder</span></li>
    </ul></div>''',
        "speak": "A project you create in V S Code isn't a repository yet, because you didn't clone it. In chapter twenty-nine you started by cloning. Here you go the other way. First create an empty repository on Git hub, as in lesson twenty-nine point two, but leave the README option off. If Git hub makes a first commit for you, your push will be rejected.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Turn the Folder Into a Repository</div>
    <pre class="code"><code>git init
git add .
git commit -m "First commit"
git remote add origin https://github.com/YOUR-USERNAME/my-robot.git
git push -u origin main</code></pre>''',
        "speak": "Then run these five commands in the project folder. Git init turns the folder into a repository. Git add dot stages everything that git ignore doesn't exclude, so run git status first to see what it picks up. Git remote add origin gives the Git hub copy the nickname origin.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Push Output</div>
    <pre class="code"><code> * [new branch]      main -&gt; main
branch 'main' set up to track 'origin/main'.</code></pre>''',
        "speak": "The dash u on the push links your local main to origin slash main, so later pushes are just git push. Near the end of the push output, you should see a new branch line, and a message that main is set up to track origin main.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Launching the wrong VS Code: only 2027 WPILib VS Code has the WPILib commands.</li>
      <li><span class="check">!</span>Creating the project in a OneDrive folder.</li>
      <li><span class="check">!</span>Editing the project's .gitignore.</li>
      <li><span class="check">!</span>Following a 2026 guide: roboRIO, NI Driver Station, 2026 WPILib VS Code.</li>
      <li><span class="check">!</span>Creating the GitHub repository with a README, then pushing a project to it.</li>
      <li><span class="check">!</span>Mixing settings between VS Code copies.</li>
    </ul></div>''',
        "speak": "Six pitfalls. Launching the wrong V S Code. Creating the project in a One Drive folder. Editing the project's git ignore. Following a twenty twenty-six guide, with the ro bo R I O or the N I Driver Station. Creating the Git hub repository with a README, then pushing a project to it, because the histories don't match. And mixing settings between V S Code copies.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>The installer sets up a separate VS Code with the WPILib extension, a JDK, Gradle, tools, and documentation.</li>
      <li><span class="check">&#10003;</span>Launch 2027 WPILib VS Code and use the Command Palette for WPILib: commands.</li>
      <li><span class="check">&#10003;</span>Create a new project asks for type, language, folder, name, team number 4546, desktop support.</li>
      <li><span class="check">&#10003;</span>A project has build.gradle, src/main/java, vendordeps/, gradlew, and a .gitignore to leave alone.</li>
      <li><span class="check">&#10003;</span>To publish: empty repository, then git init, add, commit, remote add origin, push -u origin main.</li>
    </ul></div>''',
        "speak": "To recap. The installer sets up everything, including a separate copy of V S Code. Always launch that year's copy and use the Command Palette. Create a new project asks for your team number, four five four six, and whether to enable desktop support. A project has build dot gradle, source, vendor deps, Gradle W, and a git ignore you leave alone. And to put it on Git hub, start with an empty repository, then init, add, commit, remote add, and push.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Check your laptop's operating system, then download and run the installer</span></li>
      <li><span class="num">2</span><span>Launch 2027 WPILib VS Code and find the WPILib commands</span></li>
      <li><span class="num">3</span><span>Create a project named practice-robot, team number 4546</span></li>
      <li><span class="num">4</span><span>Put it on GitHub with the five commands</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Install W P I lib, launch its V S Code, create a practice robot project, and put it on Git hub. Each step says what you should see when it works. Next up, lesson 31.2: build and deploy.",
    },
]
