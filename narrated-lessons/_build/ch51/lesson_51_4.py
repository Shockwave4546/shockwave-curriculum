BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 51 &middot; Troubleshooting I: Runtime Debug</div>
      <h1>Watchdog, Loop Overruns and Brownouts</h1>
      <p class="scr-sub">Is it the code, or is it the battery?</p>
    </div>''',
        "speak": "Two problems make a robot feel sick without any crash and without an exception: the code takes too long, or the battery cannot keep up. Both show up as stuttering, and a student who sees stuttering often starts rewriting the code, when the real cause was a weak battery. This lesson teaches you to tell them apart.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The 20 ms budget and the Watchdog</span></li>
      <li><span class="num">2</span><span>Reading the epochs</span></li>
      <li><span class="num">3</span><span>Finding the slow code, and the usual causes</span></li>
      <li><span class="num">4</span><span>Brownouts: what they look like and what to check</span></li>
      <li><span class="num">5</span><span>Overrun or brownout?</span></li>
    </ul></div>''',
        "speak": "Here is the plan. The twenty millisecond loop, and the watchdog that notices when it is missed. How to read the epochs it prints. How to find the slow code. Then brownouts: what they are, how they look, and what to check in the battery and the power system, using what you learned in lesson forty-one point five.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The 20 ms Budget</h2><ul>
      <li><span class="num">1</span><span>Periodic code runs every 20 milliseconds by default: 50 times a second</span></li>
      <li><span class="num">2</span><span>Everything in one pass must fit: robotPeriodic, the scheduler, subsystems, logging, dashboard values</span></li>
      <li><span class="num">3</span><span>A pass that takes longer is a loop overrun</span></li>
      <li><span class="num">4</span><span>A single overrun is harmless; one on every pass makes the robot laggy</span></li>
    </ul></div>''',
        "speak": "Lesson thirty-five point one introduced the robot loop. WPILib's periodic code runs every twenty milliseconds by default, which is fifty times a second. Everything that has to happen in one pass has to fit inside that budget: your robot periodic, the command scheduler, the subsystems' refresh, the logging, the dashboard values. If one pass takes longer than twenty milliseconds, that is a loop overrun. The next pass starts late, so the robot reacts later than the driver expects, and code that assumes a twenty millisecond step, such as a filter, an integral or a motion profile, gets a step that is not the one it expected. A single overrun is harmless. A loop that overruns every pass makes the robot feel laggy and stuttery.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Watchdog</h2><ul>
      <li><span class="num">1</span><span>A timer the framework restarts at the start of each pass</span></li>
      <li><span class="num">2</span><span>If the pass is not finished before the timer runs out, it expires and WPILib reports it</span></li>
      <li><span class="num">3</span><span>Your code does not have to do anything for this to happen</span></li>
    </ul></div>''',
        "speak": "WPILib guards the budget with a Watchdog. It is a timer that the framework restarts at the beginning of each pass of the loop. If the pass is not finished before the timer runs out, the watchdog expires, and WPILib reports it. Your code does not have to do anything for this to happen.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What an Overrun Looks Like</h2><ul>
      <li><span class="num">1</span><span>A warning: Watchdog not fed within, and the period</span></li>
      <li><span class="num">2</span><span>With a TimedRobot: Loop time of 0.02s overrun</span></li>
      <li><span class="num">3</span><span>With an OpModeRobot, the base of the Commands v3 template: a medium alert instead of a printed warning</span></li>
      <li><span class="num">4</span><span>Then the framework prints the epochs</span></li>
    </ul></div>''',
        "speak": "In WPILib 2027's source, an overrun produces up to three pieces of output. A warning that says watchdog not fed within, and the period, printed by the watchdog itself. With a timed robot, a warning that says loop time of zero point zero two seconds overrun. With an op mode robot, the base of the Commands version three template, a medium alert whose text is the loop overrun message, so the drive team sees it on the Driver Station's alerts.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Epochs</div>
    <pre class="code"><code>Watchdog not fed within 0.020000s
Loop time of 0.02s overrun
    robotPeriodic(): 0.031200s
    teleopPeriodic(): 0.000300s
    TunableRegistry.update(): 0.000150s</code></pre>''',
        "speak": "Then the framework prints the epochs. This is the most useful part. As the pass runs, the framework notes a time after each of its steps, and each note is called an epoch. When a pass overruns, WPILib prints each one as a line with the name of the step, then the seconds that step took. This is a made up example, in the shape the 2027 source prints.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Epochs</h2><ul>
      <li><span class="num">1</span><span>Each number is the time that one step took, not a running total</span></li>
      <li><span class="num">2</span><span>The sum is the whole pass: here about 31.65 ms, which is 11.65 ms over</span></li>
      <li><span class="num">3</span><span>The lines are in no guaranteed order: read the numbers, not the positions</span></li>
      <li><span class="num">4</span><span>The names are framework steps: which part of the loop was slow, not which of your lines</span></li>
    </ul></div>''',
        "speak": "Three facts let you read the epochs correctly. One: each number is the time that one step took, measured from the end of the step before it, not a running total. So the sum of the epochs is the length of the whole pass. Here it is about thirty one point six five milliseconds, which is eleven point six five milliseconds over the budget. Two: the lines are not in a guaranteed order, because the 2027 source keeps them in a map. Read the numbers, not the positions. Three: the names are the framework's steps, so they tell you which part of the loop was slow, not which of your lines.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Which Part Is Slow?</h2><ul>
      <li><span class="num">1</span><span>In the example, nearly all the time is in robotPeriodic</span></li>
      <li><span class="num">2</span><span>That is where the command scheduler runs in the Commands v3 template</span></li>
      <li><span class="num">3</span><span>So the slow code runs there: a command, a subsystem refresh, a logging call</span></li>
    </ul></div>''',
        "speak": "In the example, nearly all the time is in robot periodic. That is where the command scheduler runs in the Commands version three template, so the slow code is something that runs there: a command, a subsystem's refresh, a logging call. Finding which one is the next section. The coding exercise for this lesson reads a list of epoch lines like these and names the slowest one when the loop is over budget.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Finding the Slow Code</h2><ul>
      <li><span class="num">1</span><span>Read the epochs: the largest number says which part to open</span></li>
      <li><span class="num">2</span><span>Time the suspects yourself and log the result</span></li>
      <li><span class="num">3</span><span>Graph FullCycleMS and look for spikes; click one and read the Console tab</span></li>
      <li><span class="num">4</span><span>Driver Station Settings: Show Debug Graph for loop times</span></li>
      <li><span class="num">5</span><span>Time it on the robot: a laptop is usually faster than the Systemcore</span></li>
    </ul></div>''',
        "speak": "Work from the big picture down to the line. Read the epochs; the largest number says which part of the loop to open. Time the suspects yourself, and log the result rather than printing it every loop. Graph it: with advantage kit, the log has timing keys under Real Outputs, Logged Op Mode Robot. Full Cycle M S is the whole pass and should stay below twenty. Put it on a line graph, look for spikes, click one, and the console tab shows what the robot printed at that moment. In the Driver Station's settings tab, show debug graph makes the graph tab show loop times. And time it on the robot. A laptop is usually faster than the Systemcore, so a loop that is fine in simulation can still overrun on the robot.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Your Own Stopwatch</div>
    <pre class="code"><code>double start = Timer.getMonotonicTimestamp();
refreshSensors();
double elapsedMs = (Timer.getMonotonicTimestamp() - start) * 1000.0;
Logger.recordOutput("Debug/RefreshMs", elapsedMs);</code></pre>''',
        "speak": "The stopwatch looks like this. Use Timer get monotonic timestamp, not Timer get timestamp. With advantage kit, get timestamp returns one fixed value for the whole loop, so the difference would always be zero. The monotonic timestamp is the real clock. Lesson forty-seven point four says it exists for timing your own code, and that nothing which makes a decision should call it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Usual Causes (1)</h2><ul>
      <li><span class="num">1</span><span>Printing every loop: print on change, or log</span></li>
      <li><span class="num">2</span><span>Reading CAN devices again and again: read each value once per loop, keep it, log the kept value</span></li>
      <li><span class="num">3</span><span>Logging too many fields, or a getter that does real work: log what you need, and log values</span></li>
    </ul></div>''',
        "speak": "The usual causes. Printing every loop; WPILib's guide says prints can cause overruns, so print on change or log. Reading CAN devices again and again; WPILib's logging page says the cost is calling expensive methods to read data, most often when querying devices on a CAN bus. Read each value once per loop, keep it, and log the kept value. And logging too many fields, or a getter that does real work. Log what you need, and log values, not method calls that re-ask the hardware.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Usual Causes (2)</h2><ul>
      <li><span class="num">1</span><span>Heavy calculation in a periodic method: compute less, or less often</span></li>
      <li><span class="num">2</span><span>Waiting: Thread.sleep, a spin loop, a file read. Never block</span></li>
      <li><span class="num">3</span><span>Creating many short-lived objects: the garbage collector pauses the program</span></li>
      <li><span class="num">4</span><span>Reuse objects; AdvantageKit logs garbage-collection time and counts</span></li>
    </ul></div>''',
        "speak": "Heavy calculation in a periodic method runs fifty times a second, so compute less, or do it less often. Waiting, such as thread sleep, a spin loop or a file read, makes the loop stand still, so never block; use a timer and check later. And creating many short lived objects. WPILib's guide says the garbage collector pauses the program while it works, which can show as occasional pauses, freezes or overruns. Reuse objects, and avoid building new lists and strings every loop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Order of Fixes</h2><ul>
      <li><span class="num">1</span><span>First, do less: stop printing, stop reading twice, log fewer values</span></li>
      <li><span class="num">2</span><span>Then do slow things less often: a counter, or addPeriodic at a slower period</span></li>
      <li><span class="num">3</span><span>Another thread only as a last resort, with a mentor: locking problems, and it breaks replay</span></li>
      <li><span class="num">4</span><span>Do not hide an overrun by changing the robot's period</span></li>
    </ul></div>''',
        "speak": "The fixes follow a rule of order. First, do less: stop printing, stop reading the same thing twice, log fewer values. Then do slow things less often, with a counter or with WPILib's add periodic at a slower period. Move work to another thread only as a last resort and with a mentor, because threads bring locking problems, and they break replay, which needs every input to be recorded. And do not hide an overrun by changing the robot's period. WPILib's guide warns that changing the rate can cause unintended behavior, including loop overruns.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Is a Brownout?</h2><ul>
      <li><span class="num">1</span><span>A battery is not a perfect 12 volts: under heavy current the voltage sags</span></li>
      <li><span class="num">2</span><span>If it sags too far, the controller cuts power to the outputs to protect itself and the radio</span></li>
      <li><span class="num">3</span><span>The Driver Station status line shows Voltage Brownout</span></li>
    </ul></div>''',
        "speak": "A battery is not a perfect twelve volts. When motors pull a lot of current, the voltage at the battery sags. If it sags too far, the controller protects itself and the radio by cutting power to the outputs. That is a brownout. The Driver Station's status line shows voltage brownout when the Systemcore's brownout is triggered.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading the State in Code</div>
    <pre class="code"><code>import org.wpilib.system.RobotController;

double battery = RobotController.getBatteryVoltage();
boolean browned = RobotController.isBrownedOut();

// 7.0 and 7.75 are example values only
RobotController.setBrownoutVoltages(7.0, 7.75);</code></pre>''',
        "speak": "You can read the state in code, using the calls from lesson forty-one point five: get battery voltage and is browned out. Set brownout voltages sets the voltage that starts a brownout and the voltage that ends it. The seven point zero and seven point seven five here are example values only. Be careful with numbers you find elsewhere. WPILib's page on brownouts describes the old controller and gives its trigger voltages. The Systemcore's default values are not in the pages we captured, so do not copy the old numbers. Ask a mentor what your team's settings are.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Brownout Looks Like</h2><ul>
      <li><span class="num">1</span><span>Motors stutter or cut out, especially under hard acceleration</span></li>
      <li><span class="num">2</span><span>Battery voltage dips; on the Graph tab the yellow line falls</span></li>
      <li><span class="num">3</span><span>The status line shows Voltage Brownout</span></li>
      <li><span class="num">4</span><span>AdvantageKit log: SystemStats BatteryVoltage dips, Faults Brownout goes true</span></li>
    </ul></div>''',
        "speak": "A brownout looks like this. Motors stutter or cut out, especially under hard acceleration. The battery voltage on the Driver Station dips, and on the graph tab the yellow line falls. The status line shows voltage brownout. And in an advantage kit log, system stats battery voltage dips, and the faults brownout field goes true.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Loose Connection Is Different</h2><ul>
      <li><span class="num">1</span><span>A battery connection that moves even slightly can interrupt power</span></li>
      <li><span class="num">2</span><span>Robot reboots and field disconnections lasting 30 seconds or more</span></li>
      <li><span class="num">3</span><span>That is not a brownout: you see a reboot or disconnect, not a graphable dip</span></li>
    </ul></div>''',
        "speak": "A different problem can look similar. WPILib's battery guide says that a battery connection that moves even slightly can interrupt power, causing robot reboots and field disconnections that last thirty seconds or more. That is a loose connection, not a brownout. It shows up as the robot rebooting or disconnecting, not as a dip in the voltage that you can graph.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What to Check (1)</h2><ul>
      <li><span class="num">1</span><span>The battery: fully charged? 12.5 V idle means swap and charge before a match</span></li>
      <li><span class="num">2</span><span>A full battery reads 12.7 to 13.5 V with nothing connected</span></li>
      <li><span class="num">3</span><span>Internal resistance: under 0.015 ohms is ideal; above 0.020 ohms, consider retiring it</span></li>
    </ul></div>''',
        "speak": "Work from the cheapest check to the most work. First, the battery. Is it fully charged? WPILib's guide says a battery that reads twelve point five volts on an idle robot should be swapped and charged before a match. A fully charged battery reads twelve point seven to thirteen point five volts with nothing connected, and lower once the robot is connected. A load tester shows the internal resistance. WPILib gives under zero point zero one five ohms as ideal, and says a battery above zero point zero two zero ohms should be considered for retirement from matches.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What to Check (2)</h2><ul>
      <li><span class="num">1</span><span>The connections: lugs and Anderson connector tight</span></li>
      <li><span class="num">2</span><span>The current: which mechanism pulls the most? Look for a stall, high current and no motion</span></li>
      <li><span class="num">3</span><span>The limits: do the SPARKs have smart current limits?</span></li>
      <li><span class="num">4</span><span>The power budget: which mechanisms run at the same time?</span></li>
    </ul></div>''',
        "speak": "Next, the connections. The battery lugs and the Anderson connector must be tight. A loose lug reboots the robot. Then the current. Which mechanism is pulling the most? Use the P D H readings or the motors' own current, and look for a stall: high current and no motion. Then the limits. Do the Sparks have smart current limits set? A mechanism with no limit can take most of the battery on its own. Last, the power budget. Which mechanisms run at the same time? WPILib suggests enforcing exclusions in software, such as limiting a mechanism while the drivetrain draws a lot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Overrun or Brownout?</h2><ul>
      <li><span class="num">1</span><span>Overrun: Watchdog not fed and epochs, or a medium alert. Battery voltage normal. Happens even on blocks. FullCycleMS over 20. Fix: make the code do less</span></li>
      <li><span class="num">2</span><span>Brownout: nothing from the loop, but Voltage Brownout in the status line. Battery voltage dips with the load. BatteryVoltage dips, Faults Brownout true. Fix: better battery, connections, current limits</span></li>
    </ul></div>''',
        "speak": "Both look like stutter. The evidence tells them apart. A loop overrun puts watchdog not fed and the epoch list in the console, or a medium alert. The battery voltage is normal. It happens whenever the code is slow, even on blocks. In an advantage kit log, full cycle M S is over twenty. The fix is to make the code do less. A brownout puts nothing from the loop in the console, but the status line says voltage brownout. The battery voltage dips with the load, it happens when motors pull hard, and it is worse with a weak battery. The fix is a better battery, better connections, and current limits. If you have evidence of both, fix them separately. A brownout does not slow the code, and a slow loop does not drain the battery.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Rewriting code for a stutter that is a weak battery: look at the voltage first</span></li>
      <li><span class="num">2</span><span>Reading the epoch lines as a running total</span></li>
      <li><span class="num">3</span><span>Reading the epochs in print order</span></li>
      <li><span class="num">4</span><span>Timing code with Timer.getTimestamp under AdvantageKit</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Rewriting code for a stutter that is a weak battery; look at the battery voltage first, because it costs nothing. Reading the epoch lines as a running total; each epoch is the time of one step, so add them to get the whole loop. Reading the epochs in print order; the order is not guaranteed. And timing code with timer get timestamp under advantage kit. It is fixed within a loop, so use get monotonic timestamp, and only log the result.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Testing speed only in simulation</span></li>
      <li><span class="num">2</span><span>Copying the old controller's brownout numbers</span></li>
      <li><span class="num">3</span><span>Hiding an overrun by changing the period</span></li>
      <li><span class="num">4</span><span>Moving slow work to a thread first</span></li>
      <li><span class="num">5</span><span>Fixing a brownout and a slow loop together</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Testing speed only in simulation; a laptop is usually faster than the Systemcore. Copying the old controller's brownout numbers. Hiding an overrun by changing the period; the problem is still there, and now it is harder to see. Moving slow work to a thread first; do less, then do it less often, and keep a thread as the last option, with a mentor. And fixing a brownout and a slow loop together, because you will not know which one worked.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>The loop has a 20 ms budget; a longer pass makes the Watchdog expire and WPILib report it</span></li>
      <li><span class="num">2</span><span>Epochs are the time of each step; their sum is the loop time; the largest says where to look</span></li>
      <li><span class="num">3</span><span>Narrow down: epochs, your stopwatch, the FullCycleMS graph, the debug graph; time it on the robot</span></li>
      <li><span class="num">4</span><span>Do less first, then do it less often; a thread is last</span></li>
      <li><span class="num">5</span><span>A brownout is the battery sagging under load: check battery, connections, current, limits, power budget</span></li>
      <li><span class="num">6</span><span>Epoch list means the loop; dipping voltage means power</span></li>
    </ul></div>''',
        "speak": "Takeaways. The loop has a twenty millisecond budget. When a pass takes longer, the watchdog expires and WPILib reports it. The epochs are the time each step took, their sum is the loop time, and the largest says which part to open. Find slow code by narrowing down, and time it on the robot. Do less first, then do it less often, and use a thread last. A brownout is the battery sagging under load: check the battery, the connections, the current, the limits and the power budget, in that order. To tell the two apart, an epoch list means the loop, and a dipping voltage means power.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add a 30 ms delay at the start of robotPeriodic, on purpose</span></li>
      <li><span class="num">2</span><span>Simulate, and find Watchdog not fed within and the epoch lines</span></li>
      <li><span class="num">3</span><span>Add up the epochs: which is the largest?</span></li>
      <li><span class="num">4</span><span>Remove the delay and confirm the messages stop</span></li>
      <li><span class="num">5</span><span>With AdvantageKit, graph FullCycleMS; on the robot with a mentor, find the lowest battery voltage in a practice log</span></li>
    </ul></div>''',
        "speak": "The lesson page has steps to try in simulation. Add a delay of about thirty milliseconds at the start of robot periodic, on purpose. This is the blocking you were told never to leave in, and it is here only for the exercise. Run the simulation and find watchdog not fed within, and the epoch lines. Add them up. Is the sum a little over thirty milliseconds, and which epoch is the largest? Then remove the delay and confirm the messages stop. If your project has advantage kit, graph full cycle M S. And with a mentor, find the lowest battery voltage in the last practice session's Driver Station log, and note what the robot was doing then. Do not commit these changes.",
    },
]
