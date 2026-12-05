BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 48 &middot; Log Replay</div>
      <h1>The Replay Workflow and a Case Study</h1>
      <p class="scr-sub">Using replay to find a bug nobody could see.</p>
    </div>''',
        "speak": "The first three lessons built the machinery: three modes, the replay setup, and the rules that keep the code deterministic. This lesson is about using it. It gives the order of steps to follow whenever something odd happened at a match, works through a case study on the elevator, and ends with the one limit of replay that decides when to use it and when to use the simulator instead.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Teaching Example</h2><ul>
      <li><span class="num">1</span><span>The numbers come from a plain-Java stand-in for the logger running the Chapter 44 elevator's control math</span></li>
      <li><span class="num">2</span><span>The match is invented: a teaching example, not a real team match</span></li>
      <li><span class="num">3</span><span>Every value is a labeled example</span></li>
    </ul></div>''',
        "speak": "A note before we start. The numbers in the case study come from a plain Java stand-in for the logger, running the chapter forty-four elevator's control math on the course's code checker. The match is invented. It is a teaching example, not a real team match, and every value is a labeled example.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Workflow (1)</h2><ul>
      <li><span class="num">1</span><span>1. Capture: make sure the run wrote a log, copy it to your laptop, note the match and the commit</span></li>
      <li><span class="num">2</span><span>2. Reproduce: replay unchanged code and compare RealOutputs with ReplayOutputs; they should be identical</span></li>
      <li><span class="num">3</span><span>3. Ask: add recordOutput lines for values you wish you had logged, and replay again</span></li>
    </ul></div>''',
        "speak": "The workflow has seven steps. One, capture. Make sure the run wrote a log, and copy it to your laptop, noting which match it was and which commit ran. A match is over in minutes. The log is the only thing you keep. Two, reproduce. Replay unchanged code and compare real outputs with replay outputs. They should be identical. Three, ask. Add record output lines for the values you wish you had logged, and replay again.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Workflow (2)</h2><ul>
      <li><span class="num">1</span><span>4. Change: edit the logic you think is wrong, then replay again, or leave replay watch running</span></li>
      <li><span class="num">2</span><span>5. Compare: put the original outputs and the new outputs side by side</span></li>
      <li><span class="num">3</span><span>6. Verify where the world can respond: check the fix in the simulation, then on the robot</span></li>
      <li><span class="num">4</span><span>7. Ship it the usual way: a branch, a pull request, a mentor's review (Lesson 29.4)</span></li>
    </ul></div>''',
        "speak": "Four, change. Edit the logic you think is wrong, a tolerance, a state decision, a gain, then replay again, or leave replay watch running. Five, compare the original outputs and the new outputs side by side. Six, verify where the world can respond: check the fix in the simulation, then on the robot. Seven, ship it the usual way, with a branch, a pull request, and a mentor's review. A fix proven on one log still goes through review.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Which Step First</h2><ul>
      <li><span class="num">1</span><span>Steps 3 to 5 are the loop</span></li>
      <li><span class="num">2</span><span>Everything else is bookkeeping around it</span></li>
      <li><span class="num">3</span><span>The first step to run on any new log is always step 2</span></li>
      <li><span class="num">4</span><span>If outputs differ, you found a hidden input (Lesson 48.3), and that comes first</span></li>
    </ul></div>''',
        "speak": "Steps three to five are the loop. Everything else is bookkeeping around it. The first step to run on any new log is always step two. It proves the code is deterministic for this log, so everything you learn next can be trusted. If the outputs differ, you found a hidden input, and that comes first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Replay Bubble</h2><ul>
      <li><span class="num">1</span><span>Replay feeds the code fixed inputs, recorded at the match</span></li>
      <li><span class="num">2</span><span>A different voltage does not change the logged position; it was already written down</span></li>
      <li><span class="num">3</span><span>AdvantageKit's documentation calls this the replay bubble</span></li>
      <li><span class="num">4</span><span>Modified outputs cannot affect replayed inputs</span></li>
    </ul></div>''',
        "speak": "Now the limit. Replay feeds the code fixed inputs, recorded at the match. So when your new code produces a different output, nothing happens to the inputs. A different voltage does not change the logged position, because the position was already written down. Advantage kit's documentation calls this the replay bubble: modified outputs cannot affect replayed inputs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Kinds of Change</h2><ul>
      <li><span class="num">1</span><span>Add logging: the new values, calculated from the real inputs; trust it exactly</span></li>
      <li><span class="num">2</span><span>Change a decision that depends only on the inputs (a filter, tolerance, state transition, calculation): what the new code computes; trust it if the inputs would not have differed</span></li>
      <li><span class="num">3</span><span>Change an output that moves the world (a gain, setpoint, voltage): the new commanded value, but not the new position; trust only the first step</span></li>
    </ul></div>''',
        "speak": "That gives three kinds of change, with a different level of trust for each. Adding logging: the new values are calculated from the real inputs, so trust it exactly. Changing a decision that depends only on the inputs, such as a filter or a tolerance: trust it, as long as the inputs would not have been different. Changing an output that moves the world, such as a gain: you see the new commanded value, but not the new position, so trust only the first step.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Caution</h2><ul>
      <li><span class="num">1</span><span>If a decision affects what the sensors would later report, the logged inputs came from the old decision</span></li>
      <li><span class="num">2</span><span>For anything that closes a loop with the physical world, verify in the simulation or on the robot</span></li>
      <li><span class="num">3</span><span>The 6328 deck says: proven before the next match</span></li>
      <li><span class="num">4</span><span>True for a pure decision; not true for a fix that changes how the mechanism moves</span></li>
    </ul></div>''',
        "speak": "The second kind needs a caution. If the decision you change affects what the sensors would later report, the inputs in the log came from the old decision. For anything that closes a loop with the physical world, use the simulation or the robot. The six three two eight deck ends its replay slides with proven before the next match. That is true for a pure decision. It is not true for a fix that changes how the mechanism moves, as the case study shows.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Case Study: The Elevator That Stopped 3 cm Short</h2><ul>
      <li><span class="num">1</span><span>Autonomous at match Q42 (invented): the elevator was told to go to 1.15 m</span></li>
      <li><span class="num">2</span><span>It rose, stopped, and the routine never moved on</span></li>
      <li><span class="num">3</span><span>The pit crew: it moves freely, nothing is loose, the encoder looks fine</span></li>
      <li><span class="num">4</span><span>Could not reproduce. But there is a log</span></li>
    </ul></div>''',
        "speak": "The report. In autonomous at match, qualification match forty-two, an invented example, the elevator was told to go to one point one five meters. It rose, stopped, and the routine never moved on. After the match, the pit crew checks it by hand. It moves freely, nothing is loose, the encoder looks fine. Could not reproduce. But there is a log.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 1: Capture and Reproduce</h2><ul>
      <li><span class="num">1</span><span>The log goes onto a laptop</span></li>
      <li><span class="num">2</span><span>The code that ran at the match is checked out (GitSHA says which commit)</span></li>
      <li><span class="num">3</span><span>SIM_MODE is REPLAY; replay unchanged</span></li>
      <li><span class="num">4</span><span>Comparing RealOutputs/Elevator/CommandedVolts with ReplayOutputs/Elevator/CommandedVolts: 0 of 300 loops differ</span></li>
      <li><span class="num">5</span><span>The replay can be trusted</span></li>
    </ul></div>''',
        "speak": "Step one, capture and reproduce. The log goes onto a laptop. The code that ran at the match is checked out, and git S H A says which commit. Replay mode is set, and the code is replayed unchanged. Comparing the real and replayed commanded volts, the stand-in run found zero of three hundred loops that differ. The replay can be trusted.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 2: What the Log Does Not Say</h2><ul>
      <li><span class="num">1</span><span>The log holds what the sensors saw: position stuck at about 1.12 m, carriage still, about 1.2 V applied</span></li>
      <li><span class="num">2</span><span>It does not say what the code was thinking: its goal, error, whether it was at the goal, or the feedback and feedforward split</span></li>
      <li><span class="num">3</span><span>These were never logged, but they are calculated from the inputs</span></li>
    </ul></div>''',
        "speak": "Step two, ask. The log holds what the sensors saw. The position was stuck at about one point one two meters, the carriage standing still, with about one point two volts applied. It does not say what the code was thinking: its goal, its error, whether it considered itself at the goal, or how the voltage was divided between feedback and feedforward. Those were never logged, but they are all calculated from the inputs.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Five Lines Added After the Match</div>
    <pre class="code"><code>Logger.recordOutput("Elevator/GoalMeters", goalMeters);
Logger.recordOutput("Elevator/ErrorMeters", goalMeters - inputs.positionMeters);
Logger.recordOutput("Elevator/AtGoal", atGoal());
Logger.recordOutput("Elevator/FeedbackVolts", feedbackVolts);
Logger.recordOutput("Elevator/FeedforwardVolts", feedforwardVolts);</code></pre>''',
        "speak": "So the code can be run again with five lines added to the end of the elevator's control method. Record the goal in meters. Record the error, goal minus position. Record whether the elevator is at goal. Record the feedback volts. And record the feedforward volts.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Replayed Numbers (1)</h2><ul>
      <li><span class="num">1</span><span>Loop 0: position 0.0000, goal 1.15, error 1.1500, feedback 27.6000 V, feedforward 0.5000 V, commanded 12.0000 V</span></li>
      <li><span class="num">2</span><span>Loop 50: position 0.8168, error 0.3332, feedback 7.9980 V, commanded 8.4980 V</span></li>
      <li><span class="num">3</span><span>Loop 100: position 1.0978, error 0.0522, feedback 1.2529 V, commanded 1.7529 V</span></li>
      <li><span class="num">4</span><span>At goal? false in every row</span></li>
    </ul></div>''',
        "speak": "Replaying the same log, here are the outputs for a few loops, where one loop is point oh two seconds. At loop zero, the position is zero, the error is one point one five, the feedback is twenty-seven point six volts, and the commanded voltage is limited to twelve. At loop fifty, the error is point three three three. At loop one hundred, the error is point oh five two two, and the commanded voltage is one point seven five. At goal is false in every row.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Replayed Numbers (2)</h2><ul>
      <li><span class="num">1</span><span>Loop 200: position 1.1207, applied 1.2031 V, error 0.0293, feedback 0.7030 V, commanded 1.2030 V</span></li>
      <li><span class="num">2</span><span>Loop 299: position 1.1208, applied 1.2000 V, error 0.0292, feedback 0.7000 V, commanded 1.2000 V</span></li>
      <li><span class="num">3</span><span>Feedforward is 0.5000 V throughout; goal is 1.15; at goal is false</span></li>
    </ul></div>''',
        "speak": "At loop two hundred, the position is one point one two oh seven, the error is point oh two nine three, and the commanded voltage is one point two. At loop two ninety-nine, the position is one point one two oh eight, the error is point oh two nine two, the feedback is point seven volts, and the commanded voltage is one point two. The feedforward is point five volts throughout, and at goal is never true.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 3: Read the Table</h2><ul>
      <li><span class="num">1</span><span>The error settles at 0.0292 m; the elevator's tolerance is 0.02 m (Lesson 44.2)</span></li>
      <li><span class="num">2</span><span>So atGoal() is never true, the move command never ends, and autonomous waits forever</span></li>
      <li><span class="num">3</span><span>At the end the carriage is still and 1.2 V is applied: the voltage needed to hold it up</span></li>
      <li><span class="num">4</span><span>The feedforward kG supplies only 0.5 V; feedback makes up 0.7 V, which at 24 V per meter needs an error of 0.7 / 24 = 0.0292 m</span></li>
    </ul></div>''',
        "speak": "Read the table. The error settles at point oh two nine two meters, but the elevator's tolerance is point oh two, so at goal is never true, the move command never ends, and the autonomous routine waits forever. Why does the error stop shrinking? The carriage is standing still, so the one point two volts applied is what holds it up. The feedforward supplies only point five. Feedback makes up the other point seven, which at twenty-four volts per meter needs an error of point oh two nine two.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Bug, Found Without Touching the Robot</h2><ul>
      <li><span class="num">1</span><span>The elevator stops exactly where the arithmetic says it must</span></li>
      <li><span class="num">2</span><span>Lesson 44.1's pitfall: with gravity feedforward too small, feedback alone settles short by about kG / kP</span></li>
      <li><span class="num">3</span><span>The log found it without anyone going near the robot</span></li>
      <li><span class="num">4</span><span>The inputs alone showed only a carriage that stopped; the goal, error and voltage split were in the code, and replay brought them out</span></li>
    </ul></div>''',
        "speak": "The elevator stops exactly where the arithmetic says it must. Lesson forty-four point one's pitfall about gravity feedforward said feedback alone settles short of the goal by about K G over K P. This is that bug, and the log has found it without anyone going near the robot. The inputs alone could not have told this story. They show a carriage that stopped. The goal, the error and the voltage split were in the code, and the replay brought them out.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 4: Change, and Meet the Bubble</h2><ul>
      <li><span class="num">1</span><span>The applied voltage at rest was 1.2 V, so kG should be about 1.2, not 0.5 (perhaps a heavier gripper was added)</span></li>
      <li><span class="num">2</span><span>Change it, replay the same log, and look at the commanded voltage at the same logged positions</span></li>
      <li><span class="num">3</span><span>Loop 100: 1.7529 V becomes 2.4529 V</span></li>
      <li><span class="num">4</span><span>Loop 200: 1.2030 V becomes 1.9030 V</span></li>
      <li><span class="num">5</span><span>Loop 299: 1.2000 V becomes 1.9000 V; at goal is still false</span></li>
    </ul></div>''',
        "speak": "The log tells you the right number. While the carriage stood still the applied voltage was one point two, so K G should be about one point two, not point five. Change it and replay the same log. At loop one hundred the commanded voltage goes from one point seven five to two point four five. At loop two hundred, from one point two to one point nine. At loop two ninety-nine, from one point two to one point nine. Yet at goal is still false.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Replay Bubble in Action</h2><ul>
      <li><span class="num">1</span><span>The new code asks for 0.7 V more at the same position, exactly what should lift the carriage the last 3 cm</span></li>
      <li><span class="num">2</span><span>But the position column has not moved: it is the old match's position</span></li>
      <li><span class="num">3</span><span>Looking only at At goal? you would wrongly conclude the fix did not work</span></li>
      <li><span class="num">4</span><span>What replay proved is narrower and valuable: at the same position, the code now commands 0.7 V more</span></li>
    </ul></div>''',
        "speak": "The new code asks for point seven volts more at the same position, which is exactly the change that should lift the carriage the last three centimeters. But the position column has not moved. This is the replay bubble. The position is the old match's position, so replay cannot show whether the fix worked, and if you only looked at at goal you would wrongly conclude it did not. What replay proved is narrower and still valuable.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 5: Verify in the Simulation</h2><ul>
      <li><span class="num">1</span><span>Make the model need the same 1.2 V to hold, and run the old code</span></li>
      <li><span class="num">2</span><span>The stand-in run gave the same positions as the log: 1.0978 m, 1.1207 m, 1.1208 m at loops 100, 200 and 299, never at goal</span></li>
      <li><span class="num">3</span><span>So the simulation reproduces the bug</span></li>
    </ul></div>''',
        "speak": "Step five, verify where the world can respond. In the simulation, make the model need the same one point two volts to hold, and run the old code. The stand-in run gave the same positions as the log, one point zero nine seven eight, one point one two oh seven, and one point one two oh eight at loops one hundred, two hundred and two ninety-nine, never at the goal. So the simulation reproduces the bug.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Fix Works in the Model</h2><ul>
      <li><span class="num">1</span><span>With kG = 1.2: loop 100, position 1.1249, at goal false</span></li>
      <li><span class="num">2</span><span>Loop 200: position 1.1499, at goal true</span></li>
      <li><span class="num">3</span><span>Loop 299: position 1.1500, at goal true</span></li>
      <li><span class="num">4</span><span>The elevator reaches its goal around loop 200 and the move command ends</span></li>
      <li><span class="num">5</span><span>Then the usual: a branch, a pull request, a mentor's review, and a check on the real robot</span></li>
    </ul></div>''',
        "speak": "Now run it with K G set to one point two. At loop one hundred the position is one point one two four nine, not yet at the goal. At loop two hundred it is one point one four nine nine, and at goal is true. The fix works in the model, and the move command ends. The last step is the usual one: a branch, a pull request, a mentor's review, and a check on the real robot before the next match.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Who Did What</h2><ul>
      <li><span class="num">1</span><span>The log and replay found the cause, on a mechanism nobody could see failing</span></li>
      <li><span class="num">2</span><span>Replay confirmed the new code responds correctly to the same inputs</span></li>
      <li><span class="num">3</span><span>The simulation, where the position can respond, checked that the fix really lifts the carriage</span></li>
      <li><span class="num">4</span><span>The robot has the last word</span></li>
    </ul></div>''',
        "speak": "Who did what. The log and replay found the cause, on a mechanism nobody could see failing. Replay confirmed the new code responds correctly to the same inputs. The simulation, where the position can respond, checked that the fix really lifts the carriage. The robot has the last word.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Never Say Could Not Reproduce</h2><ul>
      <li><span class="num">1</span><span>Without a log, could not reproduce is a normal end to a bug report</span></li>
      <li><span class="num">2</span><span>With AdvantageKit logs and deterministic code, the match is a file you can run as many times as you like</span></li>
      <li><span class="num">3</span><span>After every match and practice, copy the log off the robot and keep it with a note of the commit and the event</span></li>
      <li><span class="num">4</span><span>Two conditions: deterministic code, and a log from the robot with the metadata of the code that made it</span></li>
      <li><span class="num">5</span><span>A mismatch in replayed outputs is itself the finding</span></li>
    </ul></div>''',
        "speak": "Without a log, we could not reproduce it is a normal end to a bug report. With advantage kit logs and deterministic code, the match is a file, and you can run it as many times as you like. Make it a habit: after every match and every practice session, copy the log off the robot, and keep it with a note of the commit and the event. When a replay's outputs do not match, that mismatch is itself the finding.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Automated Replay</h2><ul>
      <li><span class="num">1</span><span>Replay with a log path needs no user input and exits at the end of the log</span></li>
      <li><span class="num">2</span><span>A team can replay a reference log on every pull request and check that outputs have not changed</span></li>
      <li><span class="num">3</span><span>Outside this course's current scope, but it shows how much a deterministic replay gives you</span></li>
    </ul></div>''',
        "speak": "Advantage kit's documentation also notes that replay with a log path needs no user input and exits at the end of the log. So a team can replay a reference log automatically on every pull request, and check that the outputs have not changed. That is outside this course's current scope, but it shows how much a deterministic replay gives you.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Skipping step 2: you cannot tell a real finding from a leak</span></li>
      <li><span class="num">2</span><span>Declaring a fix proven because replay looks right</span></li>
      <li><span class="num">3</span><span>Declaring a fix failed because replay looks wrong: At goal? stays false because the position cannot respond</span></li>
      <li><span class="num">4</span><span>Replaying with different code than the match and not noticing</span></li>
    </ul></div>''',
        "speak": "Common pitfalls. Skipping step two, which leaves you unable to tell a real finding from a leak. Declaring a fix proven because replay looks right, when replay cannot show the mechanism's reaction. The opposite mistake: declaring a fix failed because replay looks wrong, as at goal stays false in the case study. And replaying with different code than the match and not noticing. Always check which commit made the log.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Throwing away the log: the robot may overwrite old files; copy logs you might need</span></li>
      <li><span class="num">2</span><span>Trusting a number that was not recorded and not recalculated: replay cannot recover a measurement that was never an input</span></li>
      <li><span class="num">3</span><span>Debugging a nondeterministic replay: fix that first (Lesson 48.3)</span></li>
    </ul></div>''',
        "speak": "Throwing away the log. The robot may overwrite old files, and the next match makes new ones, so copy logs you might need. Trusting a number that was not recorded and not recalculated. Replay regenerates what is calculated from the inputs, but it cannot recover a measurement that was never an input. And debugging a nondeterministic replay. If real and replayed outputs differ on unchanged code, fix that first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways (1)</h2><ul>
      <li><span class="num">1</span><span>The workflow: capture, reproduce, ask, change, compare, verify in the simulation or on the robot, ship through a pull request</span></li>
      <li><span class="num">2</span><span>The first replay of any log is the unchanged one; if its outputs match the match, trust what the replay tells you</span></li>
      <li><span class="num">3</span><span>Added logging and input-only decisions are shown exactly; a changed output that moves the world is not (the replay bubble)</span></li>
    </ul></div>''',
        "speak": "Key takeaways. The workflow: capture the log, reproduce, ask by adding outputs, change, compare, then verify in the simulation or on the robot, and ship through a pull request. The first replay of any log is the unchanged one. If its outputs match the match, you can trust what the replay tells you. Added logging and changed decisions that depend only on the inputs are shown exactly. A changed output that moves the world is not.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways (2)</h2><ul>
      <li><span class="num">1</span><span>Case study: replay found why the elevator stopped 3 cm short (kG too small, so the error settled above the tolerance); the log gave the right kG; the simulation, not replay, proved the new value reaches the goal</span></li>
      <li><span class="num">2</span><span>Because every input is logged, a match is a file you can rerun; We could not reproduce it should stop being an answer</span></li>
    </ul></div>''',
        "speak": "In the case study, replay found why the elevator stopped three centimeters short. K G was too small, so the error settled above the tolerance. The log gave the right K G, and the simulation, not replay, proved that the new value reaches the goal. And because every input is logged, a match is a file you can rerun. We could not reproduce it should stop being an answer.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Print the Decisions</div>
    <pre class="code"><code>if (++printCounter % 100 == 0)
{
    System.out.println("loop " + printCounter + "  position " + String.format("%.4f", inputs.positionMeters) + "  commanded " + String.format("%.4f", limited));
}</code></pre>''',
        "speak": "The lesson page has a checklist to try on your own laptop. In step two, add a print counter field to the elevator, and put these lines in the private method that sends the voltage, just before it calls set voltage. Every hundredth loop it prints the loop number, the position, and the commanded voltage, so you can see the code's decisions in the terminal without a graph.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>1. Set GRAVITY_VOLTS to 1.2 and KG_VOLTS to 0.5; bind moveToCommand(1.15) to teleop; keep the log writer in the SIM case</span></li>
      <li><span class="num">2</span><span>3. Run in SIM, click Teleoperated: the elevator settles about 3 cm low, state stays MOVING; note the log path</span></li>
      <li><span class="num">3</span><span>4. Replay the log: the lines should match the simulation's, loop for loop</span></li>
      <li><span class="num">4</span><span>5. Change KG_VOLTS to 1.2 and replay the same log: positions identical, commanded about 0.7 V larger</span></li>
      <li><span class="num">5</span><span>6. Run in SIM with the new KG_VOLTS: it reaches 1.15 m and becomes HOLDING</span></li>
      <li><span class="num">6</span><span>7. Put everything back with git restore</span></li>
    </ul></div>''',
        "speak": "Set the gravity constant to one point two and K G to point five, and run in sim. The elevator should settle about three centimeters low, and you have reproduced the bug. Replay the log, and the lines should match. Change K G to one point two and replay the same log: the positions stay exactly the same, and the commanded voltage is larger by about point seven volts. That is the replay bubble. Then run in sim again: it should reach the goal. Do not commit these changes.",
    },
]
