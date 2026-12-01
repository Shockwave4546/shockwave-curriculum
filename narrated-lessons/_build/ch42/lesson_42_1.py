BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 42 &middot; Vendor Libraries: REV SPARK</div>
      <h1>What Vendordeps Are</h1>
      <p class="scr-sub">The code that talks to the hardware, and how a robot project gets it.</p>
    </div>''',
        "speak": "Chapter forty-one was about hardware. This chapter is about the code that talks to it. W P I lib does not include code for rev's spark controllers or the pigeon two. The manufacturers write that code themselves and hand it to teams as a vendor library. Lesson forty-two point one explains the small file that adds one to a project, how to install it, and why version numbers matter in a year when everything is an alpha.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Why vendor libraries exist</span></li>
      <li><span class="num">2</span><span>The vendordep file</span></li>
      <li><span class="num">3</span><span>Installing a vendordep</span></li>
      <li><span class="num">4</span><span>Matching versions</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Why vendor libraries exist. What a vendor dep file contains. Three ways to install one, and the one Shockwave uses. And how to keep versions matched, which is the habit that saves the most time.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Vendor Libraries Exist</h2><ul>
      <li><span class="num">1</span><span>Can devices have big feature sets, so they need big code libraries</span></li>
      <li><span class="num">2</span><span>Those libraries are not part of W P I lib: the vendors maintain them</span></li>
      <li><span class="num">3</span><span>Rev lib (com.revrobotics): SparkMax, SparkFlex, configs, encoders, closed loop</span></li>
      <li><span class="num">4</span><span>Phoenix 6 (com.ctre.phoenix6): Pigeon2 and its status signals</span></li>
    </ul></div>''',
        "speak": "Can devices offer expansive feature sets, so they need expansive code libraries, and those are maintained by the vendors. For Shockwave's robot, two cover everything on the bus. Rev lib, from rev robotics, gives you spark max, spark flex, their configs, encoders and the closed loop controller. Phoenix six, from C T R E, gives you the pigeon two and the status signals it reports.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Mixed Imports</div>
    <pre class="code"><code>// REVLib
import com.revrobotics.spark.SparkMax;
// Phoenix 6
import com.ctre.phoenix6.hardware.Pigeon2;
// WPILib
import org.wpilib.hardware.bus.CANPort;</code></pre>''',
        "speak": "Notice the package names. W P I lib's own classes moved to org dot wpilib for twenty twenty-seven, but the vendors keep their own names, com dot rev robotics and com dot C T R E dot phoenix six, and use W P I lib's classes inside. Your imports will mix all three. Even W P I lib's own Commands version three framework is installed this way, as a vendor dep.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Vendordep File</div>
    <pre class="code"><code>{
  "fileName": "CommandsV3.json",
  "name": "Commands v3",
  "version": "1.0.0",
  "uuid": "4decdc05-a056-46cf-9561-39449bbb0130",
  "wpilibYear": "2027_alpha7",
  "mavenUrls": [],
  "jsonUrl": "",
  "conflictsWith": [
    {
      "uuid": "111e20f7-815e-48f8-9dd6-e675ce75b266",
      "errorMessage": "Users can not have both Commands v2 and Commands v3 vendordeps in their robot program.",
      "offlineFileName": "CommandsV2.json"
    }
  ],
  "javaDependencies": [
    {
      "groupId": "org.wpilib",
      "artifactId": "commandsv3-java",
      "version": "wpilib"
    }
  ],
  "jniDependencies": [],
  "cppDependencies": []
}</code></pre>''',
        "speak": "A vendor dep is a jason file in the vendor deps folder of your robot project. Gradle reads every file in that folder and downloads the libraries they describe. This is the whole of Commands version three's vendor dep, as it ships with the twenty twenty-seven alpha seven install. Notice the name and version at the top, the conflicts with entry, and the java dependencies list.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Fields That Matter</h2><ul>
      <li><span class="num">1</span><span>name and version: which library, and which release. Compare the version when something breaks</span></li>
      <li><span class="num">2</span><span>uuid: a unique ID, so two files for one library are recognized</span></li>
      <li><span class="num">3</span><span>wpilibYear: the WPILib release the file was made for</span></li>
      <li><span class="num">4</span><span>mavenUrls: where Gradle downloads from (empty here)</span></li>
      <li><span class="num">5</span><span>jsonUrl: where a newer copy of this file lives</span></li>
      <li><span class="num">6</span><span>conflictsWith: libraries that cannot be installed together</span></li>
      <li><span class="num">7</span><span>javaDependencies and jniDependencies: the Java code, and the native libraries it calls</span></li>
    </ul></div>''',
        "speak": "The fields that matter. Name and version say which library and which release, and the version is the one to compare when something breaks. The uuid is a unique I D. W P I lib year names the release the file was made for. Maven urls say where Gradle downloads from. The json url is where a newer copy lives. Conflicts with lists libraries that cannot be installed together. Java dependencies and J N I dependencies are the Java code and the native libraries.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Piston Cannot Run Vendor Code</h2><ul>
      <li><span class="num">1</span><span>Vendor libraries fill in mavenUrls and jniDependencies</span></li>
      <li><span class="num">2</span><span>They ship native libraries for the Systemcore and for simulation</span></li>
      <li><span class="num">3</span><span>Piston, the course code checker, does not have them</span></li>
      <li><span class="num">4</span><span>This chapter's exercises are multiple choice and puzzles</span></li>
    </ul></div>''',
        "speak": "A vendor library such as rev lib or phoenix six fills in the maven urls and the J N I dependencies, because it ships native libraries for the Systemcore and for your laptop's simulation. That is also why Piston, the course's code checker, cannot run vendor code. The vendor libraries are not installed there, and they need native libraries it cannot load. So this chapter's exercises are multiple choice and puzzles.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Installing a Vendordep: Three Ways</h2><ul>
      <li><span class="num">1</span><span>The Dependency Manager: the WPILib logo in the activity bar; Install, To Latest, Update All</span></li>
      <li><span class="num">2</span><span>The command palette: Ctrl+Shift+P, then Manage Vendor Libraries (online or offline)</span></li>
      <li><span class="num">3</span><span>The command line: ./gradlew vendordep --url=the vendor JSON URL</span></li>
      <li><span class="num">4</span><span>Vendordeps are installed per project</span></li>
    </ul></div>''',
        "speak": "Vendor deps are installed per project: each robot project has its own folder and its own versions. There are three ways. The Dependency Manager, behind the W P I lib logo in the activity bar, shows installed and available vendor deps, with install, to latest and update all. The command palette has manage vendor libraries, online or offline. And the command line runs gradlew vendordep with the vendor's json url.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Online, Offline, and What Shockwave Does</h2><ul>
      <li><span class="num">1</span><span>Online: reconnect and rebuild about every 30 days, or the cache clears</span></li>
      <li><span class="num">2</span><span>Offline: from a vendor installer, which also bundles the vendor tools</span></li>
      <li><span class="num">3</span><span>Shockwave uses the Dependency Manager: pick REVLib and Phoenix 6 from its list</span></li>
      <li><span class="num">4</span><span>The list shows only libraries built for your WPILib version</span></li>
      <li><span class="num">5</span><span>Do not use the 2026 URLs (REVLib-2026.json, Phoenix6-frc2026-latest.json)</span></li>
    </ul></div>''',
        "speak": "Online installs download over the internet, and W P I lib warns you must reconnect and rebuild about every thirty days, or the cache clears and the library disappears. Offline installs come from a vendor installer, which also bundles the vendor's tools. Shockwave installs with the Dependency Manager, picking rev lib and phoenix six from its list. If the list is empty, ask a mentor before installing anything. And do not use the twenty twenty-six urls on the vendors' pages.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Matching Versions</h2><ul>
      <li><span class="num">1</span><span>This course: REVLib 2027.0.0-alpha-9 and Phoenix 6 26.70.0-alpha-2</span></li>
      <li><span class="num">2</span><span>Read the version from the project, not from memory</span></li>
      <li><span class="num">3</span><span>Pin versions: change a vendordep on a branch, through a reviewed pull request</span></li>
      <li><span class="num">4</span><span>Match the device firmware to the library</span></li>
      <li><span class="num">5</span><span>Expect alphas to change: trust the Javadoc and the compiler</span></li>
    </ul></div>''',
        "speak": "This course teaches rev lib twenty twenty-seven point zero point zero, alpha nine, and phoenix six twenty-six point seventy, alpha two. Four habits keep that manageable. Read the version from the project's vendor dep file. Pin versions, and change them on a branch with a mentor reviewing. Match the device firmware to the library. And expect alphas to change: when an example does not compile, trust the library's own Javadoc and the compiler's message.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When a Vendordep Is Missing or Wrong</h2><ul>
      <li><span class="num">1</span><span>Missing: compile error such as package com.revrobotics does not exist</span></li>
      <li><span class="num">2</span><span>Too old or too new: build errors, or a library that fails at startup</span></li>
      <li><span class="num">3</span><span>Either way, check the vendordeps files first</span></li>
    </ul></div>''',
        "speak": "If a project lacks the vendor dep, the first symptom is a compile error like package com dot rev robotics does not exist. If the vendor dep is there but too old or too new for the W P I lib in the project, you may get build errors, or a library that fails when the robot code starts. In both cases, check the vendor dep files before anything else.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Copying 2026 code from the vendor website</li>
      <li><span class="check">!</span>Installing the 2026 vendordep URL</li>
      <li><span class="check">!</span>Clicking Update All mid-season</li>
      <li><span class="check">!</span>Forgetting that vendordeps belong to each project</li>
      <li><span class="check">!</span>Relying on an online install for months</li>
      <li><span class="check">!</span>Assuming Piston can run vendor code</li>
    </ul></div>''',
        "speak": "Six pitfalls. Copying twenty twenty-six code from the vendor's website, since rev lib twenty twenty-seven changed constructors, units and method names. Installing the twenty twenty-six vendor dep url. Clicking update all mid-season. Forgetting that vendor deps belong to each project. Relying on an online install for months. And assuming Piston can run vendor code. It cannot, so vendor code is text only here.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>A vendor library is code from the device maker, added by a JSON vendordep in the vendordeps folder</li>
      <li><span class="check">&#10003;</span>Shockwave uses REVLib for the SPARK controllers and Phoenix 6 for the Pigeon 2</li>
      <li><span class="check">&#10003;</span>Install with the Dependency Manager; vendordeps are per project</li>
      <li><span class="check">&#10003;</span>This course uses REVLib 2027.0.0-alpha-9 and Phoenix 6 26.70.0-alpha-2</li>
      <li><span class="check">&#10003;</span>Check the version, pin it, match firmware, change it only in a reviewed pull request</li>
      <li><span class="check">&#10003;</span>Alphas change: trust the Javadoc and the compiler</li>
    </ul></div>''',
        "speak": "To recap. A vendor library is code from the device's maker, added by a json vendor dep. Shockwave uses rev lib for the spark controllers and phoenix six for the pigeon two. Install with the Dependency Manager, per project. This course uses rev lib alpha nine and phoenix six alpha two, not the twenty twenty-six pages. Check the version, pin it, match firmware, and change it only in a reviewed pull request. And when an alpha surprises you, trust the Javadoc and the compiler.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Open CommandsV3.json in the vendordeps folder; write down each version</span></li>
      <li><span class="num">2</span><span>Open the Dependency Manager; do not click Install or Update</span></li>
      <li><span class="num">3</span><span>Ask a mentor which vendordeps your copy has</span></li>
      <li><span class="num">4</span><span>Type the SparkMax import in a scratch file; delete it afterward</span></li>
      <li><span class="num">5</span><span>Run git log -- vendordeps and read who changed a vendordep, and why</span></li>
      <li><span class="num">6</span><span>Do not commit any changes</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. Open the vendor deps folder and write down each file's version. Open the Dependency Manager, but do not install or update anything. Ask a mentor which vendor deps your copy has. Type the spark max import in a scratch file and see whether the editor accepts it. Then use git log on the vendor deps folder to see who changed one and why. Do not commit any changes.",
    },
]
