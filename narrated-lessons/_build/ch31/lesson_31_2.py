BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 31 &middot; Dev Environment &amp; Tooling</div>
      <h1>Build and Deploy</h1>
      <p class="scr-sub">Compile on your laptop, send the result to the robot.</p>
    </div>''',
        "speak": "Your Java code isn't compiled on the robot. You build it on your laptop, then deploy the result to the robot's controller. You'll do this hundreds of times in a season, so this lesson covers what each step does, where to start it from in V S Code, and a few terminal commands.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Code Is Built First</h2><ul>
      <li><span class="num">1</span><span>Your laptop compiles the code; the finished program is sent over</span></li>
      <li><span class="num">2</span><span>Building for a different machine is called cross-compilation</span></li>
      <li><span class="num">3</span><span>The 2027 controller is the Systemcore, built around a Raspberry Pi Compute Module 5</span></li>
      <li><span class="num">4</span><span>CAN, I2C, USB, Ethernet, PWM, digital and analog, a display, LEDs, an onboard IMU</span></li>
    </ul></div>''',
        "speak": "The robot controller doesn't compile your Java. Your laptop does, and the finished program is sent over. Building for a different machine than the one you're sitting at is called cross-compilation. The controller in twenty twenty-seven is the Systemcore, built around a Raspberry Pi Compute Module five. It has ports for CAN, I two C, U S B, and Ethernet, plus configurable inputs and outputs, a display, L E Ds, and an onboard inertial sensor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Gradle Does the Work</h2><ul>
      <li><span class="num">1</span><span>Every WPILib command runs Gradle underneath</span></li>
      <li><span class="num">2</span><span>Gradle reads build.gradle, compiles, downloads libraries, talks to the robot</span></li>
      <li><span class="num">3</span><span>WPILib: Run a command in Gradle runs any Gradle command</span></li>
      <li><span class="num">4</span><span>WPILib: Check for WPILib Updates: ask a mentor before updating</span></li>
    </ul></div>''',
        "speak": "When you pick a W P I lib command, V S Code runs Gradle underneath. Gradle reads build dot gradle, compiles your code, downloads libraries, and talks to the robot. Two other commands are worth knowing. Run a command in Gradle lets you type any Gradle command. And Check for W P I lib Updates only checks the project's version. It doesn't update the extension or the tools, so ask a mentor before updating a team project.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Build: Three Ways</h2><ul>
      <li><span class="num">1</span><span>Click the WPILib logo, then Build Robot Code (or Ctrl+Shift+P, type WPILib)</span></li>
      <li><span class="num">2</span><span>Three-dot (ellipsis) menu in the top right, then Build Robot Code</span></li>
      <li><span class="num">3</span><span>Right-click build.gradle, then Build Robot Code</span></li>
      <li><span class="num">4</span><span>Success shows Build Successful; failure names the file and line</span></li>
    </ul></div>''',
        "speak": "To build, do any one of these. Click the W P I lib logo, and choose Build Robot Code. Or open the three-dot menu in the top right and choose it there. Or right-click build dot gradle in the file list. When the build works you see Build Successful. When it doesn't, the output names the file and line with the problem. Fix it and build again.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Deploy</h2><ul>
      <li><span class="num">1</span><span>Choose Deploy Robot Code from the same three places, or press Shift+F5</span></li>
      <li><span class="num">2</span><span>Builds first if needed, then sends the program to the Systemcore</span></li>
      <li><span class="num">3</span><span>Your laptop must be connected to the robot</span></li>
      <li><span class="num">4</span><span>Success: Build Successful, and RioLog opens</span></li>
    </ul></div>''',
        "speak": "To deploy, choose Deploy Robot Code from any of those same three places, or press shift F five. Deploy builds first if it needs to, then sends the program to the Systemcore. Your laptop has to be connected to the robot. Lesson 31.4 covers how. If it works, you see Build Successful, and Rio Log opens, showing what your program prints.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Deploy Safety</h2><ul>
      <li><span class="num">1</span><span>Do not turn the robot off while it is deploying</span></li>
      <li><span class="num">2</span><span>Cutting power can corrupt the Systemcore's filesystem, and it needs re-imaging</span></li>
      <li><span class="num">3</span><span>The debug view's run button runs code on your laptop, not the robot</span></li>
      <li><span class="num">4</span><span>Always use Deploy Robot Code to put code on the robot</span></li>
    </ul></div>''',
        "speak": "Never turn the robot off while it's deploying. Cutting the power mid-deploy can corrupt the Systemcore's filesystem, and your code won't work again until it's re-imaged. Also, the run button in V S Code's debug view is not how you run robot code. It runs code on your own laptop. To put code on the robot, always use Deploy Robot Code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Build vs Deploy</h2><ul>
      <li><span class="num">1</span><span>Deploy builds only if the code changed since the last build</span></li>
      <li><span class="num">2</span><span>Build downloads dependencies from the internet; Deploy does not</span></li>
      <li><span class="num">3</span><span>Both run your unit tests; a failing test stops a deploy</span></li>
      <li><span class="num">4</span><span>Build once with internet after cloning or changing a vendor library</span></li>
    </ul></div>''',
        "speak": "Deploy builds first only if the code hasn't been built since your last change. You can force a fresh build by choosing Build before you deploy. Two differences matter. Build downloads dependencies from the internet. Deploy does not. So after cloning a repository, or adding a vendor library, build with internet before you deploy, and at a competition, do that before you leave. And both of them run your unit tests. A failing test stops a deploy.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Clean</h2><ul>
      <li><span class="num">1</span><span>Run Gradle Clean, from the WPILib menu</span></li>
      <li><span class="num">2</span><span>Deletes the build's output files</span></li>
      <li><span class="num">3</span><span>The next build or deploy starts from scratch</span></li>
      <li><span class="num">4</span><span>A good first move when a build behaves strangely</span></li>
    </ul></div>''',
        "speak": "If you want to force a complete rebuild, choose Run Gradle Clean from the W P I lib menu. It deletes the build's output files, so the next build or deploy starts from scratch. It's a good first move when a build behaves strangely, and nothing in your code explains it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Seeing What the Robot Prints</h2><ul>
      <li><span class="num">1</span><span>RioLog opens by itself after a deploy</span></li>
      <li><span class="num">2</span><span>Otherwise: Ctrl+Shift+P, type RioLog, choose WPILib: Start RioLog</span></li>
      <li><span class="num">3</span><span>Buttons: pause, clear, hide prints or warnings, timestamps, Save Log</span></li>
      <li><span class="num">4</span><span>The Driver Station's Logs tab (31.4) shows the same kind of messages</span></li>
    </ul></div>''',
        "speak": "Anything your program prints appears in Rio Log. It opens after a deploy, or you can open it from the Command Palette. It has buttons to pause and resume, clear, hide prints and warnings, show timestamps, and Save Log, which copies the contents into a file. The Driver Station's Logs tab shows the same kind of messages.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Terminal Basics You Need</h2><ul>
      <li><span class="num">1</span><span>pwd prints the folder you are in</span></li>
      <li><span class="num">2</span><span>ls lists what is in it; ls -a also shows hidden files like .git and .gitignore</span></li>
      <li><span class="num">3</span><span>cd folder-name moves into a folder; cd .. goes up one level</span></li>
      <li><span class="num">4</span><span>mkdir name makes a new folder</span></li>
    </ul></div>''',
        "speak": "You'll often want a terminal open at your project's folder, for Git and for looking around. V S Code has one in its Terminal menu. Four commands cover most of it. P W D prints the folder you're in. L S lists what's in it, and L S dash A also shows hidden files, whose names start with a dot. C D moves into a folder, and C D dot dot goes up one level. And M K dir makes a new folder.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Short Session</div>
    <pre class="code"><code>pwd
/home/maya/Documents/my-robot
ls
build.gradle  gradlew  src  vendordeps
cd src
pwd
/home/maya/Documents/my-robot/src
cd ..
mkdir notes
ls
build.gradle  gradlew  notes  src  vendordeps</code></pre>''',
        "speak": "Here's a short session in a project folder. Print the folder. List its contents. Move into source, print the folder again, and go back up. Make a folder called notes, and list again, and notes appears. Your own listing will show more entries and a different path.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Which Terminal?</h2><ul>
      <li><span class="num">1</span><span>macOS and Linux: the Terminal app's bash or zsh</span></li>
      <li><span class="num">2</span><span>Windows PowerShell also understands pwd, ls, cd, mkdir</span></li>
      <li><span class="num">3</span><span>PowerShell prints ls as a table and writes Windows-style paths</span></li>
    </ul></div>''',
        "speak": "On Mac and Linux this is the Terminal app. Power Shell on Windows also understands these commands, though it prints the list as a table, and writes Windows-style paths.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Older Guides</h2><ul>
      <li><span class="num">1</span><span>Older guides and the 2026 team deck show ./gradlew build and ./gradlew deploy</span></li>
      <li><span class="num">2</span><span>The 2027 WPILib pages used here only document the VS Code commands</span></li>
      <li><span class="num">3</span><span>Stick to the WPILib commands; ask a mentor before using the terminal versions</span></li>
    </ul></div>''',
        "speak": "If you read an older guide, you'll see Gradle commands, typed into a terminal, for building and deploying. The twenty twenty-seven W P I lib pages used for this course only document the V S Code commands, so stick to those, and ask a mentor before using the terminal versions.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Turning the robot off during a deploy: it can corrupt the Systemcore's filesystem.</li>
      <li><span class="check">!</span>Deploying a project you never built: deploy cannot download dependencies.</li>
      <li><span class="check">!</span>Using the debug view's run button: it runs on your laptop, not the robot.</li>
      <li><span class="check">!</span>Being surprised when a failing test blocks a deploy: fix the test or the code.</li>
      <li><span class="check">!</span>Reading old guides: the ./gradlew terminal lines are not documented in 2027.</li>
    </ul></div>''',
        "speak": "Five pitfalls. Turning the robot off during a deploy. Deploying a project you never built, since deploy can't download dependencies. Using the debug view's run button, which runs on your laptop. Being surprised when a failing test blocks a deploy: fix the test or the code, don't switch tests off. And reading old guides, whose Gradle W terminal lines aren't documented for twenty twenty-seven.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Your laptop builds the code and sends it to the Systemcore: cross-compilation.</li>
      <li><span class="check">&#10003;</span>Build and Deploy start from the WPILib logo, the three-dot menu, or right-clicking build.gradle; Shift+F5 deploys.</li>
      <li><span class="check">&#10003;</span>Build downloads dependencies and deploy does not, so build once with internet first; both run your tests.</li>
      <li><span class="check">&#10003;</span>Run Gradle Clean forces a fresh build; RioLog shows what the robot prints.</li>
      <li><span class="check">&#10003;</span>pwd, ls, cd, and mkdir are the terminal commands you need.</li>
    </ul></div>''',
        "speak": "To recap. Your laptop builds the code and sends the finished program to the Systemcore. Build and Deploy can start from the logo menu, the three-dot menu, or a right-click, and shift F five deploys. Build downloads dependencies, and deploy does not. Both run your unit tests. Clean forces a fresh build, and Rio Log shows what the robot prints. And four terminal commands, P W D, L S, C D, and M K dir, get you around a project.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Build practice-robot three ways, and see Build Successful</span></li>
      <li><span class="num">2</span><span>Break a line on purpose, read the error, fix it</span></li>
      <li><span class="num">3</span><span>Run Gradle Clean, then rebuild; open RioLog</span></li>
      <li><span class="num">4</span><span>With a mentor and a robot, deploy</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Build your practice robot three ways, break a line on purpose and read the error, run Clean, open Rio Log, and, with a mentor and a robot, deploy. Next up, lesson 31.3: desktop simulation.",
    },
]
