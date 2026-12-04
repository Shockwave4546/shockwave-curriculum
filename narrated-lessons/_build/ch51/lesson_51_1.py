BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 51 &middot; Troubleshooting I: Runtime Debug</div>
      <h1>The Debugging Mindset and Where the Messages Go</h1>
      <p class="scr-sub">A method for any bug, and a map of where the robot talks</p>
    </div>''',
        "speak": "Sooner or later the robot does something you did not tell it to do. It might not move, it might move the wrong way, or it might stop in the middle of a match. This chapter is about what to do next, for problems that show up while the code is running. This first lesson has two jobs: a way of thinking that works on almost every bug, and a map of where a running robot sends its messages.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Four habits: reproduce, isolate, read, change one thing</span></li>
      <li><span class="num">2</span><span>The debugging loop</span></li>
      <li><span class="num">3</span><span>Prints, warnings and errors</span></li>
      <li><span class="num">4</span><span>Where the messages go</span></li>
      <li><span class="num">5</span><span>Reading the console: the first minute</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Four habits that turn panic into a procedure. The loop those habits make. The three kinds of message a robot sends. Then the places those messages go, and how to read the console in the first minute after something fails. The next lessons use this map to read stack traces, to print and log sensibly, and to tell a slow loop from a weak battery.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Method, Not a Mood</h2><ul>
      <li><span class="num">1</span><span>Reproduce it: make the problem happen on purpose, the same way each time</span></li>
      <li><span class="num">2</span><span>Isolate it: remove things until the smallest setup still fails</span></li>
      <li><span class="num">3</span><span>Read the message: find what the robot printed before touching anything</span></li>
      <li><span class="num">4</span><span>Change one thing, then test</span></li>
    </ul></div>''',
        "speak": "When something goes wrong, the pull is to start changing things. Resist it. Reproduce the problem, so you can tell whether your change fixed it or the problem just did not come back. Isolate it: one mechanism, the robot on blocks, a simple test, because every part you take out cannot be the cause. Read the message before touching anything, since the first message often names the file and line. And change one thing at a time. If you change three things and it works, you do not know which one fixed it, and the other two may have added new bugs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When Is a Fix a Fix?</h2><ul>
      <li><span class="num">1</span><span>You saw the problem happen</span></li>
      <li><span class="num">2</span><span>You made one change</span></li>
      <li><span class="num">3</span><span>You saw it not happen</span></li>
      <li><span class="num">4</span><span>Write down what you tried; undo your experiments with git status and git diff</span></li>
    </ul></div>''',
        "speak": "A fix is not a fix until you have seen the problem happen, made the change, and seen it not happen. Two more habits help. Write down what you tried and what you saw, even as a list in the team chat, because a long session makes everyone forget which attempts already failed. And undo your experiments. Check git status and git diff before you commit, and discard what you do not want.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Questions for Every Bug</h2><ul>
      <li><span class="num">1</span><span>When was the last time it worked?</span></li>
      <li><span class="num">2</span><span>What has changed since?</span></li>
      <li><span class="num">3</span><span>"Ten minutes ago, and I changed one line" means you are nearly done</span></li>
    </ul></div>''',
        "speak": "WPILib's own guide to reading error messages suggests two questions that fit every bug. When was the last time it worked, and what has changed since? If the answer is, ten minutes ago, and I changed one line, you are nearly done.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Loop</h2><ul>
      <li><span class="num">1</span><span>Observe exactly what happened: when, which light, which breaker</span></li>
      <li><span class="num">2</span><span>Check the messages the robot printed</span></li>
      <li><span class="num">3</span><span>Form one specific hypothesis</span></li>
      <li><span class="num">4</span><span>Test it with something that can prove it wrong</span></li>
      <li><span class="num">5</span><span>Fix the cause and run the same scenario again</span></li>
    </ul></div>''',
        "speak": "Put the habits together and debugging becomes a loop. Observe exactly what happened. Check the messages. Form one specific hypothesis, such as: the limit switch is unplugged or reads the wrong way. Test it with something that can prove the guess wrong, like watching the switch's value in advantage scope to see whether it ever changes. Then fix the cause and run the same scenario again.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Good Hypothesis Can Fail</h2><ul>
      <li><span class="num">1</span><span>Untestable: "Something is wrong with the elevator"</span></li>
      <li><span class="num">2</span><span>Testable: "The elevator's encoder reads 0.0 the whole time"</span></li>
    </ul></div>''',
        "speak": "A good hypothesis can fail. Something is wrong with the elevator cannot be tested. The elevator's encoder reads zero point zero the whole time can be tested, and a graph will tell you in seconds.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Kinds of Message</h2><ul>
      <li><span class="num">1</span><span>Prints: plain text from System.out.println, with no level</span></li>
      <li><span class="num">2</span><span>Warnings: something is wrong but the program keeps going</span></li>
      <li><span class="num">3</span><span>Errors: something failed; an unhandled exception ends your program</span></li>
    </ul></div>''',
        "speak": "The running program talks at three levels. Prints are whatever your code sends with system out print line. They have no level, so a print looks the same whether it is good news or bad. Warnings mean something is wrong but the program keeps going; one of them is the loop overrun warning in lesson fifty-one point four. Errors mean something failed. An unhandled exception is the biggest one: it carries a stack trace, and it ends your program.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Your Own Warnings and Errors</div>
    <pre class="code"><code>import org.wpilib.driverstation.DriverStationErrors;

DriverStationErrors.reportWarning("Elevator zero not set; using 0.0 m", false);
DriverStationErrors.reportError("Arm encoder reads NaN", true);</code></pre>''',
        "speak": "WPILib 2027 lets your own code send warnings and errors too, through the Driver Station Errors class. Report warning and report error each take the message and a boolean. The boolean decides whether the call stack of the place where you called the method is added to the message, so true tells whoever reads the log where the report came from. Use these for events that should be rare. For something that stays wrong for a while, an alert is better.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where the Messages Go</h2><ul>
      <li><span class="num">1</span><span>Driver Station Logs tab: live</span></li>
      <li><span class="num">2</span><span>RioLog in VS Code, and the console in simulation: live</span></li>
      <li><span class="num">3</span><span>Driver Station log files (.wpilog): kept</span></li>
      <li><span class="num">4</span><span>AdvantageScope Console tab: kept, synchronized with every other tab</span></li>
      <li><span class="num">5</span><span>Alerts: live, as long as the alert is active</span></li>
    </ul></div>''',
        "speak": "One run of the robot sends its messages to several places at once, and each is the right tool for a different moment. The Driver Station's logs tab, RioLog in VS Code, and the console in simulation are live. The Driver Station log files, and advantage scope's console tab, are kept. Alerts are live for as long as the problem is active.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Driver Station's Logs Tab</h2><ul>
      <li><span class="num">1</span><span>Messages from the Driver Station, WPILib, your code and the Systemcore</span></li>
      <li><span class="num">2</span><span>A window onto a stream: new messages push old ones up</span></li>
      <li><span class="num">3</span><span>Settings tab: Open Logs Folder, Open Log Viewer In Browser</span></li>
    </ul></div>''',
        "speak": "When the Driver Station is connected, the logs tab is the quickest look at what the robot is saying. It is a window onto a stream, so a new message pushes the old ones up, and on a busy robot a message can scroll away before you read it. That is the reason for log files. The settings tab has two buttons you will use: open logs folder, and open log viewer in browser.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">RioLog</h2><ul>
      <li><span class="num">1</span><span>Opens after a deploy; or Ctrl+Shift+P, then WPILib: Start RioLog</span></li>
      <li><span class="num">2</span><span>Pause/Resume Display freezes the view while lines are still collected</span></li>
      <li><span class="num">3</span><span>Don't Show Prints leaves the warnings and errors</span></li>
      <li><span class="num">4</span><span>Show Timestamps; Save Log copies the output into a file</span></li>
      <li><span class="num">5</span><span>If RioLog stays empty, use the Logs tab and tell a mentor</span></li>
    </ul></div>''',
        "speak": "In VS Code, RioLog opens by itself after a deploy, and you can start it any time with control shift P and WPILib Start RioLog. Two controls matter most when a lot is scrolling past. Pause display freezes what you see while the new lines are still collected in the background. Don't show prints hides your own print lines, which leaves the warnings and errors. Show timestamps adds a time to each line, and save log copies everything into a file. One caution: WPILib's console pages were written for the old controller, and the 2027 pages are still being updated for the Systemcore. If RioLog stays empty after a deploy, use the logs tab, and tell a mentor which tool failed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Console in Simulation</h2><ul>
      <li><span class="num">1</span><span>WPILib: Simulate Robot Code; the prints appear in VS Code on your laptop</span></li>
      <li><span class="num">2</span><span>Without the Sim GUI, the console output is the simulated robot's</span></li>
      <li><span class="num">3</span><span>A method you did not override prints: Default robotPeriodic() method... Override me!</span></li>
      <li><span class="num">4</span><span>Anything the robot prints for real, you can print here first</span></li>
    </ul></div>''',
        "speak": "When you run simulate robot code, the prints appear in VS Code on your laptop. If you run the simulation without the sim GUI, the console output appears in VS Code, and a robot that does not override a method prints a line such as: Default robot periodic method, Override me. Everything the robot prints in the real world, you can print here first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Log Files: Three Console Fields</h2><ul>
      <li><span class="num">1</span><span>ConsoleLine: each line the robot printed, with a time and sequence number</span></li>
      <li><span class="num">2</span><span>ErrorInfo: each error or warning, with time, count, location and call stack</span></li>
      <li><span class="num">3</span><span>ProgramCrashInfo: a crash of the robot program, with location, call stack and time</span></li>
    </ul></div>''',
        "speak": "Everything above scrolls away. A log file does not. The Driver Station saves its messages in wpilog files, and three console fields in them matter. Console line holds each line the robot printed. Error info holds each error or warning, with the time, how many times it occurred, the location and the call stack. Program crash info records a crash of the robot program.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">AdvantageScope's Console Tab</h2><ul>
      <li><span class="num">1</span><span>DS:/Dscomm/Console, from the FIRST Driver Station</span></li>
      <li><span class="num">2</span><span>messages, from WPILib's DataLogManager</span></li>
      <li><span class="num">3</span><span>/RealOutputs/Console, from AdvantageKit while running</span></li>
      <li><span class="num">4</span><span>/ReplayOutputs/Console, from AdvantageKit during a replay</span></li>
    </ul></div>''',
        "speak": "Advantage scope's console tab reads one text field and shows one row for each message. The guide suggests four fields. D S colon slash D S comm slash Console, saved by the Driver Station. Messages, saved automatically by Data Log Manager. Slash Real Outputs slash Console from advantage kit while the robot runs. And slash Replay Outputs slash Console, during a replay.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Power of the Console Tab</h2><ul>
      <li><span class="num">1</span><span>Drag the field onto the tab</span></li>
      <li><span class="num">2</span><span>Click a row, and every other tab jumps to that moment</span></li>
      <li><span class="num">3</span><span>Filter box (or Ctrl+F) shows only rows containing your text</span></li>
      <li><span class="num">4</span><span>Start the filter with ! to hide the matching rows instead</span></li>
      <li><span class="num">5</span><span>The palette icon highlights warning and error; the save icon writes a text file</span></li>
    </ul></div>''',
        "speak": "Drag the field onto the tab. Then click a row, and every other tab jumps to that moment. That is the power of this tab: you read a loop overrun message and, one click later, you see the elevator's graph at that instant. The filter box, or control F, shows only rows that contain your text, and beginning the filter with an exclamation mark hides the matching rows instead. The palette icon highlights warnings and errors, and the save icon writes the console to a text file.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The First Minute</h2><ul>
      <li><span class="num">1</span><span>Find where this run starts: ********** Robot program starting **********</span></li>
      <li><span class="num">2</span><span>Look for errors first: hide prints, or filter for "error"</span></li>
      <li><span class="num">3</span><span>Find the first one in time; later errors are often consequences</span></li>
      <li><span class="num">4</span><span>Read it completely and copy the whole message, stack trace included</span></li>
    </ul></div>''',
        "speak": "When something has just failed, a few moves find the important message fastest. First, find where this run starts. WPILib prints a robot program starting banner, so everything after the last one belongs to the run you are debugging. Second, look for errors first, by hiding prints or filtering for the word error. Third, find the first one in time, because later errors are often consequences of the first. Fourth, read it completely. Copy the whole message, including any stack trace, into your notes or your question. WPILib's guide says the full text of the error is one of the two things you must include when you ask for help. The other is access to your code.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Markers Make a Silent Failure Visible</div>
    <pre class="code"><code>System.out.println("start-up: creating elevator");
elevator = new Elevator(elevatorIO);
System.out.println("start-up: creating arm");
arm = new Arm(armIO);</code></pre>''',
        "speak": "Some failures print nothing: the program simply does not reach the end of start-up. A cheap defense is a one line marker before each step, so the last marker in the log tells you how far it got. If the last line you see is creating arm, the problem is in the arm's constructor. Print the marker before the step, not after. A marker after the step only tells you about the last step that worked.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Changing several things at once</span></li>
      <li><span class="num">2</span><span>Debugging a problem you cannot reproduce</span></li>
      <li><span class="num">3</span><span>Reading the last error instead of the first</span></li>
      <li><span class="num">4</span><span>Trusting only the live screen</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Changing several things at once; if the robot works again, you do not know why. Debugging a problem you cannot reproduce, where a fix is only a good run. Reading the last error instead of the first; the first message in time is usually the cause. And trusting only the live screen. The Driver Station's tab and RioLog scroll away, so open the log file and the console tab for anything that matters.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Paraphrasing an error: copy the whole text</span></li>
      <li><span class="num">2</span><span>Leaving debugging code behind: check git diff before committing</span></li>
      <li><span class="num">3</span><span>Putting a marker after the step</span></li>
      <li><span class="num">4</span><span>Trusting one tool: if RioLog is empty, check the Logs tab</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Paraphrasing an error. It says something about null loses the file, the line and the message, so copy the whole text. Leaving debugging code behind; check git diff before committing. Putting a marker after the step. And trusting one tool. If RioLog is empty, check the logs tab, and if a live view shows nothing, the log file may still have the message.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Reproduce, isolate, read the message, change one thing</span></li>
      <li><span class="num">2</span><span>Debugging is a loop with a hypothesis a test could prove wrong</span></li>
      <li><span class="num">3</span><span>Prints, warnings and errors; DriverStationErrors for rare events, alerts for lasting ones</span></li>
      <li><span class="num">4</span><span>Live: Logs tab, RioLog, simulation console. Kept: log files and the Console tab</span></li>
      <li><span class="num">5</span><span>Read the first error in time, copy the whole message, put markers before start-up steps</span></li>
    </ul></div>''',
        "speak": "Takeaways. Debug with four habits: reproduce, isolate, read the message, and change one thing at a time. Debugging is a loop with a hypothesis that a test could prove wrong. Your code can send warnings and errors for rare events, and alerts for conditions that stay. The live places are the logs tab, RioLog and the simulation console; the kept places are the log files and the console tab, where one click moves every tab to that moment. Read the first error in time, copy the whole message, and put markers before start-up steps.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Simulate Robot Code without the Sim GUI and find the starting banner</span></li>
      <li><span class="num">2</span><span>Add a practice warning with DriverStationErrors, then remove it</span></li>
      <li><span class="num">3</span><span>Add two markers around a line that crashes, and see which marker is last</span></li>
      <li><span class="num">4</span><span>Open a Driver Station log, add a Console tab, click a row, try the Filter box with warning and !warning</span></li>
      <li><span class="num">5</span><span>Write the four habits on a card</span></li>
    </ul></div>''',
        "speak": "The lesson page has steps to try on your own laptop, in simulation. Run the simulation and find the starting banner. Add a practice warning, and remove it. Add two markers around a line you know will crash, and see which marker is last. If you have a Driver Station log, open it in advantage scope, add a console tab and try the filter box. Finally, write the four habits on a card, and next time something breaks, say which habit you are using. Do not commit these changes.",
    },
]
