BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 51 &middot; Troubleshooting I: Runtime Debug</div>
      <h1>Print Debugging and Common Symptoms</h1>
      <p class="scr-sub">Print well, use better tools when printing is wrong, and go from symptom to first check</p>
    </div>''',
        "speak": "The oldest debugging tool is the cheapest: print a value and look at it. It works, and WPILib's own guide says a beginner can often debug just by printing the relevant program state. But a robot's loop runs fifty times a second, so a careless print can bury the one line you need, and slow the robot down too. This lesson is about printing well, about the better tools for the cases where printing is wrong, and about a short table that turns a symptom into the first thing to check.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>When printing helps, and when it hurts</span></li>
      <li><span class="num">2</span><span>Four habits for smarter prints</span></li>
      <li><span class="num">3</span><span>Better than a print: logging, alerts, Tunables</span></li>
      <li><span class="num">4</span><span>From symptom to cause</span></li>
    </ul></div>''',
        "speak": "Here is the plan. When printing helps and when it hurts. Four habits for printing well. The tools that are better than a print for some questions. And a symptom table for the first thing to check.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When Printing Helps</h2><ul>
      <li><span class="num">1</span><span>A fact that happens once: Elevator ready, or the starting gains</span></li>
      <li><span class="num">2</span><span>A state change: the limit switch just closed</span></li>
      <li><span class="num">3</span><span>A yes-or-no about your code: did this if branch run at all?</span></li>
      <li><span class="num">4</span><span>A start-up marker, from Lesson 51.1</span></li>
    </ul></div>''',
        "speak": "A print is the right tool when it answers a small question once. A fact that happens once, like elevator ready, or the gains a subsystem started with. A state change, like the limit switch just closed. A yes or no about your code: did this if branch run at all? Or a start-up marker, so a silent failure shows how far the program got.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">When Printing Hurts</div>
    <pre class="code"><code>loop 1200: limit switch is now true
loop 1210: limit switch is now false
loop 5000: limit switch is now true
loop 5040: limit switch is now false
print every loop: 7500 lines
print every 25 loops: 300 lines
print on change: 4 lines</code></pre>''',
        "speak": "A print is the wrong tool when it runs every loop. A match is about one hundred fifty seconds, and the loop runs every twenty milliseconds. A test program counted the lines for a limit switch that closed twice. Printing on every loop makes seven thousand five hundred lines for four things that happened. The four events are lost in the flood, and the robot also pays for each line, because the loop must finish in twenty milliseconds. WPILib's guide says print statements are not very efficient, especially in high quantities, and should be removed for competition, because they can cause loop overruns.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Habit 1: Print on Change</div>
    <pre class="code"><code>private boolean lastSwitch = false;

public void periodic()
{
    boolean now = limitSwitch.get();
    if (now != lastSwitch)
    {
        System.out.println("elevator limit switch: " + now);
        lastSwitch = now;
    }
}</code></pre>''',
        "speak": "Four habits keep a print useful. The first is to print on change. Remember the last value, and print only when it differs. Here limit switch and its get method are invented for the example. For a number that drifts, such as an encoder, compare with the last value printed, and use a small deadband, so that only a change that matters is reported. A comparison with the previous loop's value misses a slow creep, because every single step looks small.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Habit 2: Print Every N Loops</div>
    <pre class="code"><code>private int loopCount = 0;

public void periodic()
{
    loopCount++;
    if (loopCount % 25 == 0)
    {
        System.out.println("elevator height m=" + heightMeters);
    }
}</code></pre>''',
        "speak": "The second habit is to print every N loops. For a value you want to watch but not on every loop, count loops and print once in a while. At fifty loops a second, twenty five loops is half a second, and the seven thousand five hundred lines of the example become three hundred. That is still a lot for a console, but it is readable as a trend.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Habits 3 and 4</h2><ul>
      <li><span class="num">1</span><span>Label every print with a name and a unit: "elevator height m=" plus the value</span></li>
      <li><span class="num">2</span><span>Start every temporary print with the same word, such as DEBUG</span></li>
      <li><span class="num">3</span><span>Remove them: search the project for System.out and read git diff</span></li>
      <li><span class="num">4</span><span>Prints left in the code run at every match, and are the first suspect for an overrun</span></li>
    </ul></div>''',
        "speak": "Third, label every print. A line that says zero point four two means nothing in a minute. Put the name and the unit in it. Start every temporary print with the same word, such as debug, so that you can find them all again. Fourth, remove them. A debugging print is scaffolding. Before you commit, search the project for system out and read git diff for lines you added. Prints that stay in the code run at every match, and they are the first suspect when a loop overruns.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Better Than a Print</h2><ul>
      <li><span class="num">1</span><span>A number over time: logging with Logger.recordOutput, or WPILib's Telemetry</span></li>
      <li><span class="num">2</span><span>An ongoing problem: an alert</span></li>
      <li><span class="num">3</span><span>A line that ran once, or a start-up marker: println</span></li>
      <li><span class="num">4</span><span>A value you change while the robot runs: Tunables</span></li>
    </ul></div>''',
        "speak": "A print leaves a line in a console. Three other tools you have already learned leave something better, and each fits a different question. To see a number over time, and compare it with others, use logging: Logger record output with advantage kit, or WPILib's Telemetry. A logged value can be graphed in advantage scope, and is kept with the match. To make an ongoing problem obvious to the drive team, use an alert, which stays on screen while the problem exists and clears itself when it ends. To know whether a line ran once, use println. To change a value while the robot runs, use Tunables, with no redeploy.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Logged Value and an Alert</div>
    <pre class="code"><code>Logger.recordOutput("Debug/ArmAngle", angleDegrees, "degrees");

Alert encoderAlert = new Alert("armEncoder", "Arm encoder disconnected", Alert.Level.HIGH);
encoderAlert.set(!encoder.isConnected());</code></pre>''',
        "speak": "A logged debug value is one line of code and costs the console nothing. The Debug slash prefix is a team habit that keeps temporary values together, so you can delete them all later. An alert for something that must not be missed takes a group name, a text, and a level. Older code and Team sixty three twenty eight's deck write the alert with an alert type of error. That is an older form, and it no longer exists.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">From Symptom to Cause</h2><ul>
      <li><span class="num">1</span><span>Check the cheap, physical things first</span></li>
      <li><span class="num">2</span><span>Then the console</span></li>
      <li><span class="num">3</span><span>Then the code</span></li>
      <li><span class="num">4</span><span>The table says where to look first, not what the cause is</span></li>
    </ul></div>''',
        "speak": "Some problems are not code at all, and the fastest way to find that out is to check the cheap, physical things first, then the console, then the code. The next screens list common symptoms, the first thing to check, and where this course covers it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Symptoms (1): Communication</h2><ul>
      <li><span class="num">1</span><span>No Robot Communication: Status Pane in order, Radio Ping then Robot Ping; team number in Settings; radio powered; cable in</span></li>
      <li><span class="num">2</span><span>Communication good but No Robot Code: was it deployed? Did it crash at start-up? Look for Unhandled exception in the Logs tab</span></li>
      <li><span class="num">3</span><span>Gamepad not detected: the Gamepad tab; Left Control refreshes the device list</span></li>
    </ul></div>''',
        "speak": "No Robot Communication: check the Status Pane indicators in order, radio ping, then robot ping. Is the team number set in the settings tab? Is the radio powered, and the cable in? Communication is good but the status says No Robot Code: was the code deployed? Did it crash at start-up? Look in the logs tab for unhandled exception. Gamepad not detected: use the gamepad tab. WPILib says the left control key refreshes the device list, and that a newly connected device is not picked up unless the robot is disabled or the gamepad tab is showing.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Symptoms (2): Mechanisms</h2><ul>
      <li><span class="num">1</span><span>Enabled but a mechanism does not move: enabled? Did the command run? Controller powered, CAN ID and wiring right? Current limit or brownout?</span></li>
      <li><span class="num">2</span><span>Motor spins the wrong way: inversion setting and sign of the command; test at low power</span></li>
      <li><span class="num">3</span><span>Mechanism jumps or reads the wrong position: the encoder's zero and offset</span></li>
      <li><span class="num">4</span><span>A command stops by itself: the scheduler event log, who interrupted it?</span></li>
    </ul></div>''',
        "speak": "The robot is enabled and a mechanism does not move: is the robot enabled? Did the command run? Look at the scheduler events. Is the motor controller powered, and are its CAN I D and wiring right? Is a current limit or a brownout cutting power? A motor spins the wrong way: check the inversion setting and the sign of the command, and test at low power with the mechanism free to move. A mechanism jumps or reads the wrong position when enabled: check the encoder's zero and offset. A command stops by itself: check the scheduler event log to see who interrupted it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Symptoms (3): Loop, Power and Data</h2><ul>
      <li><span class="num">1</span><span>Stutters, and the console says Loop time overrun: the epoch list (Lesson 51.4)</span></li>
      <li><span class="num">2</span><span>Motors cut out under load, battery dips, Voltage Brownout: battery first, then current limits</span></li>
      <li><span class="num">3</span><span>NaN or Infinity in the log: a double divided by zero, or a garbage sensor</span></li>
      <li><span class="num">4</span><span>Pose on the wrong side of the field: the Coordinate System preference</span></li>
      <li><span class="num">5</span><span>Works in simulation, not on the robot: IO chosen, CAN IDs, inversion, real wiring and power</span></li>
    </ul></div>''',
        "speak": "The robot stutters or feels late, and the console has loop time overrun: read the epoch list to see which part is slow. Motors cut out under load, the battery line dips, or the status shows voltage brownout: check the battery's charge and health, then current limits. Both are lesson fifty-one point four. The log shows not a number or infinity: a double divided by zero, or a sensor that returned garbage. The robot's pose is on the wrong side of the field in advantage scope: check the coordinate system preference, and which system the code uses. It works in simulation but not on the robot: check which I O was chosen, the CAN I Ds, inversion, and the physical robot, because simulation cannot show real wiring or power.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Warnings About the Table</h2><ul>
      <li><span class="num">1</span><span>The order matters: a loose battery connector costs thirty seconds to check and can look exactly like a code bug</span></li>
      <li><span class="num">2</span><span>A symptom is not a diagnosis; if the first look finds nothing, return to the habits of Lesson 51.1</span></li>
    </ul></div>''',
        "speak": "Two warnings about this table. First, the order matters. A loose battery connector or an unplugged cable costs thirty seconds to check, and can look exactly like a code bug. Second, a symptom is not a diagnosis. The table says where to look first, and the habits of lesson fifty-one point one say what to do when the first look finds nothing.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Printing every loop: fifty lines a second, and it costs loop time</span></li>
      <li><span class="num">2</span><span>Leaving prints in for competition</span></li>
      <li><span class="num">3</span><span>Printing a bare number</span></li>
      <li><span class="num">4</span><span>Comparing with the previous reading for a drifting value</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Printing every loop; it makes fifty lines a second, hides the one that matters, and costs loop time. Leaving prints in for competition. Printing a bare number; put the name and the unit in every line. And comparing with the previous reading for a drifting value. A slow creep never exceeds the deadband in one step, so compare with the last value you printed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Using a print for a lasting problem: use an alert</span></li>
      <li><span class="num">2</span><span>Using a print for a number you want to graph: log it</span></li>
      <li><span class="num">3</span><span>Starting with the code: check power, cables and lights first</span></li>
      <li><span class="num">4</span><span>Treating the table as an answer</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Using a print for a lasting problem; the line scrolls away, but an alert stays on screen until the problem ends. Using a print for a number you want to graph; log it instead and read it in advantage scope. Starting with the code, when power, cables and lights are the fastest to rule out. And treating the table as an answer. It gives the first check, not the cause.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Print what happens once; do not print every loop</span></li>
      <li><span class="num">2</span><span>Print on change or every N loops; label with name and unit; remove them before competition</span></li>
      <li><span class="num">3</span><span>Deadband: compare with the last value printed</span></li>
      <li><span class="num">4</span><span>Logging for numbers over time, alerts for lasting problems, Tunables for live changes</span></li>
      <li><span class="num">5</span><span>Physical things first, then the console, then the code</span></li>
    </ul></div>''',
        "speak": "Takeaways. Print what happens once: a fact, a state change, a start-up marker, or whether a branch ran. Do not print every loop. Print on change or every N loops, label each line with a name and a unit, and remove prefixed temporary prints before competition. For a deadband, compare with the last value printed. Use logging for numbers over time, an alert for a lasting problem, Tunables for values you change while running, and println for one time lines. Check power, cables, lights and wiring first, then the console, then the code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Print DEBUG tick in robotPeriodic and watch how fast the lines come</span></li>
      <li><span class="num">2</span><span>Replace it with a counter that prints about once a second</span></li>
      <li><span class="num">3</span><span>Print a flag only when it changes; then search VS Code for DEBUG to confirm none are left</span></li>
      <li><span class="num">4</span><span>Write the first three symptom rows on a card and add one your team has seen</span></li>
    </ul></div>''',
        "speak": "The lesson page has steps to try in simulation. Add a debug print to robot periodic and watch how fast the lines come, and how many a one hundred fifty second match would make. Replace it with a counter that prints about once a second. Print a flag only when it changes, then search VS Code for the word debug to check that none are left. Finally, write the first three symptom rows on a card in your own words, add one symptom your team has seen, and ask a mentor which first check they would add. Do not commit these changes.",
    },
]
