BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 47 &middot; AdvantageKit: AutoLogging</div>
      <h1>Beyond Normal Logging</h1>
      <p class="scr-sub">What AdvantageKit records, and how it differs from the logging you already use.</p>
    </div>''',
        "speak": "Chapter forty-three promised that the I O layer you built there is the shape that advantage kit logs. This chapter keeps the promise. It takes the elevator you finished in chapters forty-three, forty-four and forty-five and changes as little as possible. This first lesson explains what advantage kit is for, how it differs from the telemetry you already use, and lists what will change and what will not.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The problem with normal logging</span></li>
      <li><span class="num">2</span><span>What AdvantageKit is</span></li>
      <li><span class="num">3</span><span>How it relates to WPILib's own tools</span></li>
      <li><span class="num">4</span><span>The version we use</span></li>
      <li><span class="num">5</span><span>What will change in the Elevator, and what will not</span></li>
    </ul></div>''',
        "speak": "Here is the plan. The problem with normal logging. What advantage kit is. How it relates to W P I lib's own tools. The version this chapter uses. And what will change in the elevator, and what will not.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Problem with Normal Logging</h2><ul>
      <li><span class="num">1</span><span>The elevator stalls in match 12</span></li>
      <li><span class="num">2</span><span>The log has the goal and the position, because someone thought to log them</span></li>
      <li><span class="num">3</span><span>Battery sag, a current spike, a sensor dropout: all existed, none were saved</span></li>
      <li><span class="num">4</span><span>Every pick is a guess about what a future bug will need</span></li>
    </ul></div>''',
        "speak": "Suppose the elevator stalls in match twelve. You open the log and find the goal and the position, because those are the two numbers someone thought to log. Was the battery sagging? Did the current spike? Did the sensor drop out for a few loops? Those numbers existed, and nobody saved them. In most logging, every pick is a guess about what a future bug will need.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Inputs and Outputs</h2><ul>
      <li><span class="num">1</span><span>Inputs: data flowing into the robot code from outside. Encoder position, motor current, battery voltage, joystick buttons, the time</span></li>
      <li><span class="num">2</span><span>Outputs: what the code decides from those inputs. Goals, states, commanded voltages, calculated errors</span></li>
    </ul></div>''',
        "speak": "Robot code does two things. Inputs are data flowing into the code from outside: encoder position, motor current, battery voltage, joystick buttons, and the time. Outputs are what the code decides from those inputs: goals, states, commanded voltages and calculated errors.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The AdvantageKit Approach</h2><ul>
      <li><span class="num">1</span><span>Normal logging saves a hand-picked part of both</span></li>
      <li><span class="num">2</span><span>AdvantageKit records all of the data flowing into the robot code, every loop</span></li>
      <li><span class="num">3</span><span>If the inputs are saved, the outputs can always be worked out again</span></li>
      <li><span class="num">4</span><span>Replay, and the rules that make it trustworthy, is Chapter 48</span></li>
    </ul></div>''',
        "speak": "Normal logging saves a hand-picked part of both. Advantage kit records all of the data flowing into the robot code, every loop. If the inputs are saved, the outputs can always be worked out again, so a missing output is no longer a lost cause: you add the line of code that calculates it and run the saved match through it. That replay is chapter forty-eight. This chapter is about recording.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Elevator Already Fits</h2><ul>
      <li><span class="num">1</span><span>Lesson 43.4 gave the golden rule: everything from hardware goes through the inputs</span></li>
      <li><span class="num">2</span><span>The inputs class is exactly the list of everything flowing in from the elevator's hardware</span></li>
      <li><span class="num">3</span><span>AdvantageKit's job is to save that inputs object every loop</span></li>
    </ul></div>''',
        "speak": "The elevator already has the right shape. Lesson forty-three point four gave the golden rule: everything from hardware goes through the inputs. The inputs class is exactly the list of everything that flows in from the elevator's hardware. Advantage kit's job is to save that inputs object, every loop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What AdvantageKit Is</h2><ul>
      <li><span class="num">1</span><span>A logging, telemetry and replay framework from Team 6328 (Littleton Robotics)</span></li>
      <li><span class="num">2</span><span>Free, open source, works with any vendor's hardware, Java only</span></li>
      <li><span class="num">3</span><span>Not part of WPILib: a vendor library, a vendordep file, package org.littletonrobotics.junction</span></li>
      <li><span class="num">4</span><span>Each 20 ms loop becomes one entry: a table of named values with a timestamp</span></li>
      <li><span class="num">5</span><span>A receiver sends each entry to a file (.wpilog), to NetworkTables, or both</span></li>
      <li><span class="num">6</span><span>It needs hardware in IO classes, deterministic code and a special base class</span></li>
    </ul></div>''',
        "speak": "Advantage kit is a logging, telemetry and replay framework written by team six three two eight. It is free, open source, works with any vendor's hardware, and is Java only. It is not part of W P I lib: it is a vendor library, a vendordep file in your project. Each twenty millisecond loop becomes one entry, a table of named values with a timestamp. A receiver writes each entry to a W P I log file, publishes it on network tables, or both.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Structure It Needs</h2><ul>
      <li><span class="num">1</span><span>Hardware access in IO classes: you already have this</span></li>
      <li><span class="num">2</span><span>Deterministic robot code</span></li>
      <li><span class="num">3</span><span>A special robot base class</span></li>
      <li><span class="num">4</span><span>Sister tool: AdvantageScope draws graphs of the data. It does not need AdvantageKit. Chapter 49</span></li>
    </ul></div>''',
        "speak": "Advantage kit needs a particular structure: hardware access in I O classes, which you already have, deterministic robot code, and a special robot base class. Its sister tool, advantage scope, is the program that draws graphs of the data. Advantage scope does not need advantage kit, because it can read any W P I lib log. Chapter forty-nine covers it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Tools: Who Chooses, Where It Goes</h2><ul>
      <li><span class="num">1</span><span>Telemetry: you choose, one call per value. Goes to NetworkTables under /Telemetry only. No file</span></li>
      <li><span class="num">2</span><span>WPILib data log: you choose. Goes to a log file</span></li>
      <li><span class="num">3</span><span>AdvantageKit: records all inputs, you add outputs. Goes to a log file, NetworkTables under /AdvantageKit, or both</span></li>
    </ul></div>''',
        "speak": "Here are the three side by side. With telemetry, you choose each value with one call, and the data goes to network tables under slash telemetry, with no file. W P I lib's own data log lets you choose, and writes a log file. Advantage kit records all inputs, and you add outputs. Its data goes to a log file, to network tables under slash advantage kit, or both.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Tools: Replay, Install, Cost</h2><ul>
      <li><span class="num">1</span><span>Replay a saved match? Telemetry no. WPILib data log no. AdvantageKit yes, Chapter 48</span></li>
      <li><span class="num">2</span><span>Installed with: WPILib for the first two, a vendordep for AdvantageKit</span></li>
      <li><span class="num">3</span><span>Cost: a call per value for the first two. For AdvantageKit, the IO structure, deterministic code and a special base class</span></li>
    </ul></div>''',
        "speak": "Can a saved match be replayed? Not with telemetry, not with W P I lib's data log, but yes with advantage kit. Telemetry and the data log come with W P I lib. Advantage kit comes with a vendordep. The first two cost you a call per value. Advantage kit costs you the I O structure, deterministic code, and a special base class.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When to Use Which</h2><ul>
      <li><span class="num">1</span><span>Telemetry and Tunables: nothing extra, good for watching and adjusting values live</span></li>
      <li><span class="num">2</span><span>WPILib data logging covers the needs of most teams, says AdvantageKit's own welcome page</span></li>
      <li><span class="num">3</span><span>AdvantageKit: every input saved, matches replayed in simulation. The price is the structure, and a library to keep in step with WPILib</span></li>
      <li><span class="num">4</span><span>In an AdvantageKit project, record data through AdvantageKit</span></li>
    </ul></div>''',
        "speak": "When does a team use which? Telemetry and tunables need nothing extra and suit watching and adjusting values live. Advantage kit's own welcome page says W P I lib's data logging covers the needs of most teams. Advantage kit is for a team that wants every input saved and wants to replay a match. And in an advantage kit project, record data through advantage kit: a telemetry value does not end up in its log file.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Shockwave Uses It</h2><ul>
      <li><span class="num">1</span><span>Shockwave's 2027 robot code uses AdvantageKit, which is why this course teaches it</span></li>
      <li><span class="num">2</span><span>Version: AdvantageKit 27.0.0-alpha-7, released 10-23-2026</span></li>
      <li><span class="num">3</span><span>Built for WPILib 2027 alpha 7. The course targets alpha 8</span></li>
      <li><span class="num">4</span><span>Its documentation is from 2026. Where it and the source disagree, this chapter follows the source</span></li>
    </ul></div>''',
        "speak": "Shockwave's twenty twenty-seven robot code uses advantage kit, which is why this course teaches it. The version is twenty-seven point zero point zero, alpha seven, built for W P I lib twenty twenty-seven alpha seven, while the course targets alpha eight. It is an alpha, so details may change, and a mentor checks it before the season. Its online documentation is from twenty twenty-six, so where it and the source disagree, this chapter follows the source.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Will Change</h2><ul>
      <li><span class="num">1</span><span>ElevatorInputs becomes ElevatorIOInputs with @AutoLog (Lesson 47.2)</span></li>
      <li><span class="num">2</span><span>The refresh side job also calls Logger.processInputs (47.2)</span></li>
      <li><span class="num">3</span><span>TunableNumber is built on LoggedNetworkNumber (47.2)</span></li>
      <li><span class="num">4</span><span>The Telemetry side job becomes @AutoLogOutput and Logger.recordOutput (47.3)</span></li>
      <li><span class="num">5</span><span>Robot extends LoggedOpModeRobot, plus the Logger setup (47.4)</span></li>
    </ul></div>''',
        "speak": "Here is what will change. The inputs class becomes elevator I O inputs, with the auto log annotation, in lesson forty-seven point two. The same refresh job gains one call that processes the inputs. The tunable number is rebuilt on a logged network number. In forty-seven point three, the telemetry side job becomes auto log output annotations and record output calls. And in forty-seven point four, robot extends logged opmode robot, with the logger setup.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Stays the Same</h2><ul>
      <li><span class="num">1</span><span>The ElevatorIO methods: updateInputs, setVoltage, zeroPosition, the simulation IO, the SPARK MAX IO, the fake IO</span></li>
      <li><span class="num">2</span><span>All the elevator's decisions: control, limits, state, commands</span></li>
      <li><span class="num">3</span><span>The Constants class, the units in every name, and the tests that use FakeElevatorIO</span></li>
      <li><span class="num">4</span><span>The rename: AdvantageKit's templates call an inputs class SomethingIOInputs</span></li>
    </ul></div>''',
        "speak": "And here is what stays exactly the same. The elevator I O methods, the simulation I O, the real SPARK MAX I O, and the fake I O's behavior. All the elevator's decisions: control, limits, state and commands. The constants class, the units in every name, and the tests that use the fake. The only rename is that advantage kit's templates call an inputs class something I O inputs, so you will recognize the names in its examples.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Thinking AdvantageKit replaces WPILib. It adds to it</span></li>
      <li><span class="num">2</span><span>Logging with both Telemetry and AdvantageKit. A Telemetry value never reaches the log file</span></li>
      <li><span class="num">3</span><span>Believing saved inputs alone guarantee a perfect replay. The code must be deterministic</span></li>
      <li><span class="num">4</span><span>Copying 2026 examples. Check each name against the 27.0.0-alpha-7 source</span></li>
      <li><span class="num">5</span><span>Waiting until a bug happens to start logging</span></li>
    </ul></div>''',
        "speak": "Some pitfalls. Advantage kit does not replace W P I lib, it adds to it. A value sent through telemetry does not reach advantage kit's log file, so use the logger for anything you want saved. Saved inputs give a perfect replay only when the code is deterministic. Old twenty twenty-six examples use older names. And inputs not recorded during the match cannot be recovered, so logging has to be on before the bug.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Inputs go in, outputs come out. AdvantageKit saves every input, so any output can be worked out again</span></li>
      <li><span class="num">2</span><span>A vendor library from Team 6328, not part of WPILib. Writes to a file and/or NetworkTables, and makes replay possible</span></li>
      <li><span class="num">3</span><span>Telemetry has no file and no replay. In an AdvantageKit project, use Logger</span></li>
      <li><span class="num">4</span><span>Chapter 47 changes the inputs class, refresh job, tunable number, outputs and base class, and leaves the logic alone</span></li>
      <li><span class="num">5</span><span>Version 27.0.0-alpha-7. The source is the authority</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Normal logging saves a hand-picked subset. Advantage kit saves every input, so any output can be worked out again. It is a vendor library from team six three two eight that writes to a file, network tables, or both, and makes replay possible. In an advantage kit project, data goes through the logger. Chapter forty-seven changes the inputs, the refresh job, the tunable number, the outputs and the base class, and leaves the logic alone.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run the simulation and open NetworkTables, then Telemetry, then Elevator</span></li>
      <li><span class="num">2</span><span>Sort the eight topics into inputs and outputs</span></li>
      <li><span class="num">3</span><span>Find the one inputs field not in the Telemetry list: velocityMetersPerSecond</span></li>
      <li><span class="num">4</span><span>Think of one more thing you would want after a bad match</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist to try on your own laptop. Run the simulation, open the telemetry topics, and sort the eight values into inputs and outputs. Then find the one field of the inputs class that telemetry never logged. That is the one extra field problem, in your own code.",
    },
]
