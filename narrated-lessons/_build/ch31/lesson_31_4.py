BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 31 &middot; Dev Environment &amp; Tooling</div>
      <h1>Driver Station, Dashboards &amp; the Robot Network</h1>
      <p class="scr-sub">Talk to the robot, enable it safely, and see what it is doing.</p>
    </div>''',
        "speak": "Code on the robot is only half the story. To run it you need a laptop that can talk to the robot, tell it when to move and when to stop, and show you what it's doing. This lesson covers the FIRST Driver Station, dashboards, the robot's network addresses, and where logs end up. It ends with a first-day checklist.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Whose Laptop?</h2><ul>
      <li><span class="num">1</span><span>Unlike the rest of Chapter 31, these steps are for the team's driver laptop</span></li>
      <li><span class="num">2</span><span>Not your own laptop</span></li>
      <li><span class="num">3</span><span>Your mentor will tell you which laptop that is</span></li>
    </ul></div>''',
        "speak": "Unlike the rest of this chapter, the Driver Station steps are for the team's driver laptop, not your own laptop. Your mentor will tell you which laptop that is.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Driver Laptop</h2><ul>
      <li><span class="num">1</span><span>Dedicate it to driving: only the FIRST Driver Station and the dashboard</span></li>
      <li><span class="num">2</span><span>Built-in Ethernet port, at least 8 GB of RAM, and an SSD</span></li>
      <li><span class="num">3</span><span>Windows 11 (only Windows is supported when connected to the FMS)</span></li>
      <li><span class="num">4</span><span>Never sleep, Energy Saver off, power mode Best Performance</span></li>
    </ul></div>''',
        "speak": "WPILib's advice is to dedicate the driver laptop to driving, with nothing installed except the Driver Station and the dashboard. So you don't write code on it, and don't use it for games. Use a laptop with a built-in Ethernet port, at least eight gigabytes of RAM, and an S S D. It should run Windows eleven. Linux and Mac are supported, but only Windows is supported when connected to the field management system. Set the power settings to never sleep, with Best Performance.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Before and During a Competition</h2><ul>
      <li><span class="num">1</span><span>Install all Windows updates, then pause updates for the event</span></li>
      <li><span class="num">2</span><span>Do not plan on updating at the event</span></li>
      <li><span class="num">3</span><span>Plug in the charger at the field</span></li>
      <li><span class="num">4</span><span>Keep the Driver Station window visible and in focus during a match</span></li>
    </ul></div>''',
        "speak": "Before a competition, install all Windows updates, and then pause updates for the length of the event. Don't plan on updating at the event. Plug in the charger at the field, and keep the Driver Station window visible and in focus during a match.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Install the FIRST Driver Station</h2><ul>
      <li><span class="num">1</span><span>Releases page: github.com/wpilibsuite/FirstDriverStation-Public/releases/latest</span></li>
      <li><span class="num">2</span><span>Windows: download the .exe and run it</span></li>
      <li><span class="num">3</span><span>macOS: the .pkg; accept Input Monitoring, Local Network, and other apps' data; restart after the first launch fails</span></li>
      <li><span class="num">4</span><span>Linux: archive files only, needs sudo, so ask a mentor</span></li>
    </ul></div>''',
        "speak": "Download the installer from the FIRST Driver Station releases page. On Windows, download the E X E and run it. Everything is set up by default. On Mac, download the P K G. It asks for three permissions: Input Monitoring, Local Network access, and access to data from other apps. Accept all three. The first launch fails until you accept Input Monitoring, so restart the app. For Linux, only archive files are provided, so ask a mentor for help.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Start It and Set the Team Number</h2><ul>
      <li><span class="num">1</span><span>Start from its desktop icon, or Start, All Apps, FIRST Driver Station</span></li>
      <li><span class="num">2</span><span>Press the Spacebar to test the E-Stop</span></li>
      <li><span class="num">3</span><span>Settings tab (the gear): type 4546 in Team Number, press Return</span></li>
      <li><span class="num">4</span><span>Network adapter set to DHCP; the Dashboard setting picks a dashboard to launch</span></li>
    </ul></div>''',
        "speak": "Start the Driver Station. At startup it asks you to press the Spacebar to test the E stop. That's a safety check that it works before you can enable the robot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Start It and Set the Team Number</h2><ul>
      <li><span class="num">1</span><span>Start from its desktop icon, or Start, All Apps, FIRST Driver Station</span></li>
      <li><span class="num">2</span><span>Press the Spacebar to test the E-Stop</span></li>
      <li><span class="num">3</span><span>Settings tab (the gear): type 4546 in Team Number, press Return</span></li>
      <li><span class="num">4</span><span>Network adapter set to DHCP; the Dashboard setting picks a dashboard to launch</span></li>
    </ul></div>''',
        "speak": "Then open the Settings tab, the gear icon, and type your team number, four five four six, in the Team Number box. The Driver Station uses it to work out the network name it expects the robot to have. Your laptop's network adapter should be set to D H C P, which is how most P Cs are set already.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Driver Station</h2><ul>
      <li><span class="num">1</span><span>Status Pane: team number, radio and robot ping, Systemcore connection, Robot Code running, a gamepad</span></li>
      <li><span class="num">2</span><span>Battery voltage and a status line</span></li>
      <li><span class="num">3</span><span>Examples: No Robot Communication, No Robot Code, Emergency Stopped, TeleOperated Enabled, Voltage Brownout</span></li>
    </ul></div>''',
        "speak": "The Status Pane in the center is always visible. Its indicators show whether you're talking to the field, whether a team number is set, whether the radio and the robot answer a ping, whether the Systemcore connection is up, whether your robot code is running, and whether a gamepad is recognized. Beside them are the battery voltage and a status line, like No Robot Communication, No Robot Code, Emergency Stopped, or TeleOperated Enabled. When brownout protection triggers, it reads Voltage Brownout.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Operation Tab</h2><ul>
      <li><span class="num">1</span><span>OpMode: pick an existing opmode for a period of a match</span></li>
      <li><span class="num">2</span><span>Robot Mode: Teleoperated, Autonomous, Utility, or Match Mode</span></li>
      <li><span class="num">3</span><span>Enable and Disable: the master switch</span></li>
      <li><span class="num">4</span><span>The robot only moves when it is enabled</span></li>
    </ul></div>''',
        "speak": "The Operation tab, the first on the left, is where you control the robot. OpMode lets you pick an opmode to run. Robot Mode chooses Teleoperated, Autonomous, Utility for code that doesn't run in a regular match, or Match Mode, which cycles through the same steps as a real match. Enable and Disable are the master switch. The robot only moves when it's enabled.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Enable and Disable Safely</h2><ul>
      <li><span class="num">1</span><span>Spacebar: E-Stop, works even without window focus</span></li>
      <li><span class="num">2</span><span>[, ], and backslash together: enable</span></li>
      <li><span class="num">3</span><span>Enter: disable</span></li>
      <li><span class="num">4</span><span>Backspace: A-Stop, disables for the rest of autonomous</span></li>
      <li><span class="num">5</span><span>Esc and I held together for one second: reset an E-Stop</span></li>
    </ul></div>''',
        "speak": "These keyboard shortcuts work in the Driver Station. Spacebar is the emergency stop, and it works whether or not the window has focus. The three keys above Enter, left bracket, right bracket, and backslash, pressed together, enable the robot. Enter disables it. Backspace is an A stop, which disables the robot for the rest of autonomous. And Escape and I held together for one second reset an E stop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">At a Competition</h2><ul>
      <li><span class="num">1</span><span>Connected to the FMS, the keyboard shortcuts are ignored</span></li>
      <li><span class="num">2</span><span>Press the Team Station E-Stop button instead</span></li>
      <li><span class="num">3</span><span>Before enabling, make sure it is safe for the robot to move</span></li>
      <li><span class="num">4</span><span>Make sure everyone near it knows</span></li>
    </ul></div>''',
        "speak": "At a competition, connected to the F M S, those keyboard shortcuts are ignored. Teams must press the Team Station E stop button instead. And before you enable the robot, make sure it's safe for it to move, and that everyone near it knows.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Gamepads</h2><ul>
      <li><span class="num">1</span><span>Gamepad tab lists connected gamepads and devices</span></li>
      <li><span class="num">2</span><span>Drag a device to change its slot; lock a device to a slot</span></li>
      <li><span class="num">3</span><span>Gamepad missing? Press Left Ctrl to refresh the list</span></li>
      <li><span class="num">4</span><span>New devices are picked up only while disabled or on the Gamepad tab</span></li>
    </ul></div>''',
        "speak": "On the Gamepad tab, the Driver Station lists connected gamepads and devices. Drag a device to change its slot, and lock a device to a slot so it keeps its position. If a gamepad doesn't show up, press Left Control to refresh the list. Newly plugged-in devices are only picked up while the robot is disabled, or while you're on the Gamepad tab.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Kinds of Dashboard</h2><ul>
      <li><span class="num">1</span><span>A dashboard retrieves and displays information about the robot</span></li>
      <li><span class="num">2</span><span>Driver dashboard: for the drive team, only what the driver needs, big and clear, often used to select autonomous</span></li>
      <li><span class="num">3</span><span>Programming dashboard: for debugging, lots of data, graphs, looking back</span></li>
    </ul></div>''',
        "speak": "A dashboard is a program that retrieves and displays information about the robot. A driver dashboard is for the drive team during a match. It should show only what the driver needs, big and clear, because every second the driver looks at a screen is a second not watching the robot. Most teams also use it to select their autonomous routine. A programming dashboard is for debugging, with lots of data, graphs over time, and the ability to look back.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Dashboards WPILib Includes</h2><ul>
      <li><span class="num">1</span><span>Glass: plot robot data in real time; looks like the Simulation GUI</span></li>
      <li><span class="num">2</span><span>AdvantageScope: review logs and visualize data, also live data</span></li>
      <li><span class="num">3</span><span>Elastic: simple, modern, draggable cards; made by Team 353; for competition and testing</span></li>
      <li><span class="num">4</span><span>Data comes from NetworkTables; check your dashboard connected</span></li>
    </ul></div>''',
        "speak": "WPILib includes three. Glass is a programmer's tool for plotting robot data in real time. It looks much like the Simulation G U I. Advantage Scope is for reviewing logs and visualizing data, and it shows live data too. Elastic is a simple, modern dashboard made by Team three five three, with draggable cards, meant for competition and testing. They all get data from NetworkTables, so after the Driver Station connects, check that your dashboard connected too.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Robot's Network: IP Addresses</h2><ul>
      <li><span class="num">1</span><span>An IP address: four numbers from 0 to 255 separated by periods</span></li>
      <li><span class="num">2</span><span>FRC robot networks use 10.TE.AM.x</span></li>
      <li><span class="num">3</span><span>TE is the first digits of your team number, AM the last two</span></li>
      <li><span class="num">4</span><span>Team 4546: TE = 45, AM = 46, so 10.45.46</span></li>
      <li><span class="num">5</span><span>Other examples: team 1002 is 10.10.2.x; team 3456 is 10.34.56.x</span></li>
    </ul></div>''',
        "speak": "Every device on a network has an I P address: four numbers from zero to two fifty-five, separated by periods. F R C robot networks use addresses starting with ten, in the form ten, T E, A M, x. T E is the first digits of your team number, and A M is the last two. Team four five four six becomes forty-five and forty-six, so the team's addresses begin ten dot four five dot four six.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Who Gets Which Address</h2><ul>
      <li><span class="num">1</span><span>Robot radio: 10.45.46.1</span></li>
      <li><span class="num">2</span><span>Systemcore: 10.45.46.2, assigned by the radio</span></li>
      <li><span class="num">3</span><span>Second radio as a home access point: 10.45.46.4</span></li>
      <li><span class="num">4</span><span>Driver Station laptop: 10.45.46.x automatically, via DHCP, from the radio or the field</span></li>
    </ul></div>''',
        "speak": "The robot radio is ten dot four five dot four six dot one. The Systemcore is ten dot four five dot four six dot two, assigned by the radio. A second radio, used as an access point at home, is ten dot four five dot four six dot four. And the Driver Station laptop gets an address in that range automatically, from the radio, or at a competition from the field. That's called D H C P, and it's why the laptop's adapter should obtain an address automatically.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Names Instead of Numbers</h2><ul>
      <li><span class="num">1</span><span>mDNS finds the Systemcore by name, robot.local, with no name server</span></li>
      <li><span class="num">2</span><span>Windows has a built-in DNS client; macOS has Apple Bonjour</span></li>
      <li><span class="num">3</span><span>Some Linux systems have it on; others need it installed</span></li>
      <li><span class="num">4</span><span>A firewall must leave UDP port 5353 open</span></li>
    </ul></div>''',
        "speak": "Most of the time you don't type those numbers. You use a name. M D N S lets your laptop find the Systemcore by name, robot dot local, with no name server. Your laptop needs an M D N S provider. Windows has one built in, Mac has Apple Bonjour, some Linux systems have it on, and others need it installed. If a firewall blocks it, M D N S needs U D P port fifty-three fifty-three open.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">USB and Link-Local Addresses</h2><ul>
      <li><span class="num">1</span><span>USB: no network setup needed, the Systemcore sets up both ends</span></li>
      <li><span class="num">2</span><span>A device that gets no answer gives itself 169.254.x.x: a link-local address</span></li>
      <li><span class="num">3</span><span>Static plus DHCP mixes can work on the field but fail in the pits</span></li>
      <li><span class="num">4</span><span>The team's laptops all use DHCP</span></li>
    </ul></div>''',
        "speak": "If you connect by U S B, no network setup is needed. The Systemcore sets up addresses for both ends automatically.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">USB and Link-Local Addresses</h2><ul>
      <li><span class="num">1</span><span>USB: no network setup needed, the Systemcore sets up both ends</span></li>
      <li><span class="num">2</span><span>A device that gets no answer gives itself 169.254.x.x: a link-local address</span></li>
      <li><span class="num">3</span><span>Static plus DHCP mixes can work on the field but fail in the pits</span></li>
      <li><span class="num">4</span><span>The team's laptops all use DHCP</span></li>
    </ul></div>''',
        "speak": "A device that asks for an address and gets no answer, like a laptop plugged directly into a Systemcore with no D H C P server, gives itself an address starting one sixty-nine dot two fifty-four. That's called a link-local address. And mixing fixed addresses with D H C P can work on the field but fail in the pits, which is why the team's laptops all use D H C P.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where the Logs Go</h2><ul>
      <li><span class="num">1</span><span>Console output: the Driver Station's Logs tab and VS Code's RioLog</span></li>
      <li><span class="num">2</span><span>Driver Station logs: .wpilog files with FIRST_DS in the name</span></li>
      <li><span class="num">3</span><span>macOS and Linux: ~/.firstds; Windows: Public Documents/FIRSTDriverStation/Logs</span></li>
      <li><span class="num">4</span><span>Settings tab: Open Logs Folder; Open Log Viewer In Browser</span></li>
    </ul></div>''',
        "speak": "Several kinds of logs exist. Console output appears in the Driver Station's Logs tab, and in Rio Log. Driver Station log files are saved automatically as dot W P I log files, with F I R S T underscore D S in the name.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where the Logs Go</h2><ul>
      <li><span class="num">1</span><span>Console output: the Driver Station's Logs tab and VS Code's RioLog</span></li>
      <li><span class="num">2</span><span>Driver Station logs: .wpilog files with FIRST_DS in the name</span></li>
      <li><span class="num">3</span><span>macOS and Linux: ~/.firstds; Windows: Public Documents/FIRSTDriverStation/Logs</span></li>
      <li><span class="num">4</span><span>Settings tab: Open Logs Folder; Open Log Viewer In Browser</span></li>
    </ul></div>''',
        "speak": "On Mac and Linux they're in a hidden folder in your home directory, called dot first D S. On Windows, they're in Public Documents, under the Driver Station Logs folder. In Settings, Open Logs Folder opens it, and Open Log Viewer In Browser opens Advantage Scope Lite.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More About Logs</h2><ul>
      <li><span class="num">1</span><span>Driver Station web page: http://localhost:6768; viewer at http://localhost:6768/ascope</span></li>
      <li><span class="num">2</span><span>On-robot data logs: WPILib's DataLog class makes .wpilog files too</span></li>
      <li><span class="num">3</span><span>AdvantageScope opens .wpilog, .dslog and .dsevents: File, Open Log, or Ctrl+O</span></li>
      <li><span class="num">4</span><span>Crash fields: ConsoleLine, ErrorInfo, ProgramCrashInfo</span></li>
    </ul></div>''',
        "speak": "The Driver Station also has a web page on local host, port sixty-seven sixty-eight, with links to download logs and to the log viewer. Your robot code can record data itself with the Data Log class, which makes the same kind of files. Advantage Scope opens them. Choose File, then Open Log. For debugging a crash, look at the console fields. Console Line holds the printed lines. Error Info has errors and warnings, with location and call stack. And Program Crash Info has a crash's location, call stack, and time.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Your First-Day Checklist</div>
    <div class="scr-steps">
      <div class="step"><span class="n">1</span><span>Install WPILib 2027 (Everything), launch 2027 WPILib VS Code.</span></div>
      <div class="step"><span class="n">2</span><span>Create a project with team number 4546 and Desktop Support enabled.</span></div>
      <div class="step"><span class="n">3</span><span>Put the project in a GitHub repository.</span></div>
      <div class="step"><span class="n">4</span><span>Run Build Robot Code; watch for Build Successful.</span></div>
      <div class="step"><span class="n">5</span><span>Run Simulate Robot Code; click through the Simulation GUI.</span></div>
    </div>''',
        "speak": "Here's the whole chapter in order. Work through it on your first day, and ask a mentor wherever a step doesn't match. One, install W P I lib and launch its V S Code. Two, create a project with team number four five four six and desktop support. Three, put it in a Git hub repository. Four, build, and watch for Build Successful. Five, run the simulation.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">First-Day Checklist, Continued</div>
    <div class="scr-steps">
      <div class="step"><span class="n">1</span><span>On the driver laptop, install the FIRST Driver Station and set Team Number to 4546.</span></div>
      <div class="step"><span class="n">2</span><span>Connect the laptop to the robot: by USB, or by Ethernet to the robot's radio.</span></div>
      <div class="step"><span class="n">3</span><span>Deploy, then check RioLog and the Driver Station's Logs tab.</span></div>
      <div class="step"><span class="n">4</span><span>Open a dashboard; confirm it connects and shows data.</span></div>
      <div class="step"><span class="n">5</span><span>With a mentor's okay and the area clear, enable the robot, then disable it with Enter.</span></div>
    </div>''',
        "speak": "Six, on the driver laptop, install the Driver Station and set the team number. Seven, connect to the robot, by U S B, or by Ethernet to the radio. Eight, deploy, then check Rio Log and the Logs tab. Nine, open a dashboard, and confirm it connects and shows data. Ten, with a mentor's okay and the area clear, enable the robot, then disable it with Enter.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Setting the wrong team number in the Driver Station: it uses it to find the robot.</li>
      <li><span class="check">!</span>Relying on keyboard shortcuts at a competition: use the Team Station E-Stop button.</li>
      <li><span class="check">!</span>Using the driver laptop for other things.</li>
      <li><span class="check">!</span>Setting a fixed IP address on one device and DHCP on the others.</li>
      <li><span class="check">!</span>Forgetting to check the dashboard connected, not just the Driver Station.</li>
    </ul></div>''',
        "speak": "Five pitfalls. Setting the wrong team number in the Driver Station. It uses the number to find the robot, so confirm it says four five four six. Relying on the keyboard shortcuts at a competition, when you should press the Team Station E stop button. Using the driver laptop for other things. Setting a fixed I P on one device and D H C P on the others. And forgetting to check the dashboard. The Driver Station can show connected while your dashboard isn't.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>The FIRST Driver Station enables, disables, and E-Stops the robot; set Team Number to 4546.</li>
      <li><span class="check">&#10003;</span>Spacebar is E-Stop; Enter disables; [, ], and backslash together enable. At the FMS, use the Team Station E-Stop button.</li>
      <li><span class="check">&#10003;</span>Driver dashboards show only what a driver needs; programming dashboards are for debugging; Elastic is built for competition.</li>
      <li><span class="check">&#10003;</span>Team 4546's network is 10.45.46.x, Systemcore at 10.45.46.2, reachable as robot.local.</li>
      <li><span class="check">&#10003;</span>Console output is in the Logs tab and RioLog; Driver Station logs are .wpilog files for AdvantageScope.</li>
    </ul></div>''',
        "speak": "To recap. The Driver Station enables, disables, and E stops the robot, and its team number is four five four six. Spacebar is the E stop, Enter disables, and at the F M S you use the Team Station button.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>The FIRST Driver Station enables, disables, and E-Stops the robot; set Team Number to 4546.</li>
      <li><span class="check">&#10003;</span>Spacebar is E-Stop; Enter disables; [, ], and backslash together enable. At the FMS, use the Team Station E-Stop button.</li>
      <li><span class="check">&#10003;</span>Driver dashboards show only what a driver needs; programming dashboards are for debugging; Elastic is built for competition.</li>
      <li><span class="check">&#10003;</span>Team 4546's network is 10.45.46.x, Systemcore at 10.45.46.2, reachable as robot.local.</li>
      <li><span class="check">&#10003;</span>Console output is in the Logs tab and RioLog; Driver Station logs are .wpilog files for AdvantageScope.</li>
    </ul></div>''',
        "speak": "Driver dashboards show only what a driver needs, programming dashboards are for debugging, and Elastic is built for competition. Our network is ten dot four five dot four six, with the Systemcore at dot two, reachable as robot dot local. And logs end up in the Logs tab, Rio Log, and dot W P I log files.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>On the driver laptop with a mentor: install or open the FIRST Driver Station</span></li>
      <li><span class="num">2</span><span>Press Spacebar for the E-Stop test; set Team Number to 4546</span></li>
      <li><span class="num">3</span><span>Find the Operation, Gamepad, and Settings tabs; open the logs folder</span></li>
      <li><span class="num">4</span><span>Work out the Systemcore's address, 10.45.46.2, then run the first-day checklist</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try, on the team's driver laptop with a mentor. Open the Driver Station, test the E stop, set the team number, tour the tabs, find the log files, work out the Systemcore's address, and run the first-day checklist. That finishes chapter thirty-one.",
    },
]
