BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 37 &middot; WPILib Commands</div>
      <h1>Telemetry and Troubleshooting</h1>
      <p class="scr-sub">Ask the scheduler why a command stopped.</p>
    </div>''',
        "speak": "The elevator stopped halfway up and nobody pressed anything. Nearly every command-based team hears that sentence, and the scheduler knows the answer: which commands ran, which mechanisms they owned, and why each one stopped. This lesson shows how to ask it: events, listeners, logs, and a checklist of the most common errors.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Two views: a snapshot and a timeline</span></li>
      <li><span class="num">2</span><span>The scheduler events</span></li>
      <li><span class="num">3</span><span>Listening and logging</span></li>
      <li><span class="num">4</span><span>Reading a log</span></li>
      <li><span class="num">5</span><span>A troubleshooting checklist</span></li>
      <li><span class="num">6</span><span>A routine for finding the problem</span></li>
    </ul></div>''',
        "speak": "Here's the plan. The difference between a snapshot and a timeline. The scheduler's events. How to listen to them and log them. How to read a log. A checklist for the errors that come up most. And a routine for finding a problem.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Snapshot or Timeline</h2><ul>
      <li><span class="num">1</span><span>Snapshot: what is running right now, and which mechanisms each requires</span></li>
      <li><span class="num">2</span><span>Events: a message each time something happens</span></li>
      <li><span class="num">3</span><span>Snapshot answers: what is running at this moment?</span></li>
      <li><span class="num">4</span><span>Events answer: why did that command stop?</span></li>
    </ul></div>''',
        "speak": "The scheduler can report on itself two ways. A snapshot is its state right now: which commands are running and which mechanisms each requires. A stream of events is a timeline: a message each time a command is scheduled, interrupted or finished. Debugging a command that randomly stopped almost always needs the timeline, because by the time you look at a snapshot, the command is already gone.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Scheduler Events</h2><ul>
      <li><span class="num">1</span><span>Scheduled: queued, not yet running</span></li>
      <li><span class="num">2</span><span>Mounted and Yielded: every loop, for every running command</span></li>
      <li><span class="num">3</span><span>Completed: the body returned</span></li>
      <li><span class="num">4</span><span>CompletedWithError: the body threw an exception</span></li>
      <li><span class="num">5</span><span>Interrupted: lost its mechanism; names the interrupter</span></li>
      <li><span class="num">6</span><span>Canceled: removed without finishing</span></li>
      <li><span class="num">7</span><span>ForkFailure: a child could not be scheduled (alpha 8 only)</span></li>
    </ul></div>''',
        "speak": "Every event has a timestamp, and the types are nested inside Scheduler Event. Scheduled means queued, not yet running. Mounted and Yielded fire every loop for every running command. Completed means the body returned. Completed with error means it threw. Interrupted means it lost a mechanism, and names the interrupter. Canceled means removed without finishing. And Fork Failure, in alpha 8 only, means a child could not be scheduled.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Event Order Rules</h2><ul>
      <li><span class="num">1</span><span>First life: Scheduled, then Mounted</span></li>
      <li><span class="num">2</span><span>Interrupted is followed immediately by Canceled for the same command</span></li>
      <li><span class="num">3</span><span>A command that finishes gets Completed and no Canceled</span></li>
      <li><span class="num">4</span><span>A throw gets CompletedWithError; the exception still propagates</span></li>
    </ul></div>''',
        "speak": "A few fixed rules make a log readable. A command's first life is scheduled, then mounted. When another command takes its mechanism, you get interrupted, immediately followed by canceled; the interrupted event names the culprit. A command that finishes on its own gets completed and no canceled. A command that throws gets completed with error, and the exception still propagates, so a listener can record the error but cannot hide it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Not Every Cancel Is a Bug</h2><ul>
      <li><span class="num">1</span><span>Another command took its mechanism</span></li>
      <li><span class="num">2</span><span>Its scope ended, such as the autonomous opmode</span></li>
      <li><span class="num">3</span><span>A whileTrue button was released</span></li>
      <li><span class="num">4</span><span>A timeout or until fired</span></li>
      <li><span class="num">5</span><span>Your own code called cancel</span></li>
    </ul></div>''',
        "speak": "Not every canceled is a bug. Commands are canceled when another command takes their mechanism, when their scope ends, when a while true button is released, when a timeout or until fires, and when your own code calls cancel. The events around it, and the command's requirements, tell you which one it was.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Listener</div>
    <pre class="code"><code><span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">addEventListener</span>(event -&gt; {
    <span class="k">if</span> (event <span class="k">instanceof</span> <span class="t">SchedulerEvent</span>.<span class="t">Scheduled</span> e)
    {
        <span class="t">System</span>.out.<span class="me">println</span>(e.<span class="me">command</span>().<span class="me">name</span>() + <span class="s">" scheduled"</span>);
    }
    <span class="k">else</span> <span class="k">if</span> (event <span class="k">instanceof</span> <span class="t">SchedulerEvent</span>.<span class="t">Completed</span> e)
    {
        <span class="t">System</span>.out.<span class="me">println</span>(e.<span class="me">command</span>().<span class="me">name</span>() + <span class="s">" finished"</span>);
    }
    <span class="k">else</span> <span class="k">if</span> (event <span class="k">instanceof</span> <span class="t">SchedulerEvent</span>.<span class="t">Interrupted</span> e)
    {
        <span class="t">System</span>.out.<span class="me">println</span>(e.<span class="me">command</span>().<span class="me">name</span>() + <span class="s">" interrupted by "</span> + e.<span class="me">interrupter</span>().<span class="me">name</span>());
    }
    <span class="k">else</span> <span class="k">if</span> (event <span class="k">instanceof</span> <span class="t">SchedulerEvent</span>.<span class="t">Canceled</span> e)
    {
        <span class="t">System</span>.out.<span class="me">println</span>(e.<span class="me">command</span>().<span class="me">name</span>() + <span class="s">" canceled"</span>);
    }
    <span class="k">else</span> <span class="k">if</span> (event <span class="k">instanceof</span> <span class="t">SchedulerEvent</span>.<span class="t">CompletedWithError</span> e)
    {
        <span class="t">System</span>.err.<span class="me">println</span>(e.<span class="me">command</span>().<span class="me">name</span>() + <span class="s">" failed: "</span> + e.<span class="me">error</span>());
    }
});</code></pre>''',
        "speak": "Register a listener once, when the robot starts. It receives every event, and because Scheduler Event is a sealed interface of records, you sort events with instance of patterns. This one prints scheduled, finished, interrupted and canceled, and prints failures as errors. It skips Mounted and Yielded on purpose, because they would flood the console.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Rules for a Listener</h2><ul>
      <li><span class="num">1</span><span>Keep it short: it runs inside the scheduler loop</span></li>
      <li><span class="num">2</span><span>Never schedule or cancel commands from it</span></li>
      <li><span class="num">3</span><span>Name your commands well: the event can only tell you the name</span></li>
    </ul></div>''',
        "speak": "Three rules for the listener function. Keep it short, because it runs inside the scheduler's loop, and a slow listener delays the loop. Never schedule or cancel commands from it; the scheduler is mid-work, and changing it can corrupt its state. And name your commands well, because an event can only tell you the command's name.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Logging to the Data Log</div>
    <pre class="code"><code><span class="t">StringLogEntry</span> eventLog = <span class="k">new</span> <span class="t">StringLogEntry</span>(<span class="t">DataLogManager</span>.<span class="me">getLog</span>(), <span class="s">"SchedulerEvents"</span>);
<span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">addEventListener</span>(event -&gt; eventLog.<span class="me">append</span>(event.<span class="me">toString</span>()));</code></pre>''',
        "speak": "Printing is fine at the bench, but a console scrolls away. For a match, write events to the robot's data log, a wpilog file you open afterward in Advantage Scope. A String Log Entry stores one line per event. Each event is a record, so to string already includes the type and the command.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Logging the Snapshot</div>
    <pre class="code"><code><span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">run</span>();
<span class="t">Telemetry</span>.<span class="me">log</span>(<span class="s">"Scheduler"</span>, <span class="t">Scheduler</span>.<span class="me">getDefault</span>());</code></pre>''',
        "speak": "The snapshot can be logged too. Scheduler is protobuf-serializable, and the Telemetry class from Lesson 36.3 logs such objects directly, so one line after the scheduler run sends it. A one-shot command never appears in a snapshot. Only the events show it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Real Log</h2><ul>
      <li><span class="num">1</span><span>An elevator raises for 3 seconds</span></li>
      <li><span class="num">2</span><span>At 1.5 s a tilt sensor starts Auto Level</span></li>
      <li><span class="num">3</span><span>The elevator has a default command called Hold</span></li>
    </ul></div>''',
        "speak": "Here is a real log from the scheduler. An elevator raises for three seconds. At one point five seconds, a robot is tilted sensor starts a command named Auto Level. The elevator has a default command called Hold. The log is printed by a listener like the one above.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading the Log</div>
    <pre class="code"><code>t=0.0 s  scheduled   Raise
t=1.5 s  scheduled   Auto Level
t=1.5 s  interrupted Raise (by Auto Level)
t=1.5 s  canceled    Raise
t=2.0 s  completed   Auto Level
t=2.5 s  scheduled   Hold</code></pre>''',
        "speak": "Read it as a story. Raise started at zero and should have run until three. At one point five, Auto Level was scheduled, and Raise was interrupted by Auto Level in the same loop. The elevator did not fail and nobody pressed a button: Auto Level took the elevator away.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Fix Is in the Requirements</h2><ul>
      <li><span class="num">1</span><span>Auto Level was built with Command.requiring(elevator)</span></li>
      <li><span class="num">2</span><span>But it only moves the tilt bar</span></li>
      <li><span class="num">3</span><span>So it should require the tilt bar and leave the elevator alone</span></li>
      <li><span class="num">4</span><span>Hold was scheduled half a second after the last command ended</span></li>
      <li><span class="num">5</span><span>Default commands return on the next loop (Lesson 25.3)</span></li>
    </ul></div>''',
        "speak": "The fix is in the requirements. Auto Level was built requiring the elevator, but it only moves the tilt bar, so it should require the tilt bar. Notice what else the log shows. Hold was scheduled after the last command ended, because default commands come back on the next loop. And a default command that is scheduled all the time is normal, not a problem.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checklist: Freezes and Stops</h2><ul>
      <li><span class="num">1</span><span>Whole robot freezes: a while loop that never yields. Add yield, wait, waitUntil, await or park</span></li>
      <li><span class="num">2</span><span>A command stops by itself: another command took a mechanism. Find Interrupted in the log</span></li>
      <li><span class="num">3</span><span>A motor keeps running after cancel: move the stop into whenCanceled or whenExited</span></li>
    </ul></div>''',
        "speak": "Now a checklist. If the whole robot freezes, a while loop in a command body never yields; call yield, wait, wait until, await or park in every loop. W P I lib's compiler plugin also reports a missing call to yield. If a command stops by itself, find interrupted in the log and check both commands' requirements and priorities. If a motor keeps running after a cancel, move the stop into when canceled or when exited.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checklist: Never Starts</h2><ul>
      <li><span class="num">1</span><span>Never starts: schedule was refused, or the same object is already running</span></li>
      <li><span class="num">2</span><span>Not while disabled: alpha 8 needs controllableDuringDisabled()</span></li>
      <li><span class="num">3</span><span>Second button press does nothing: same object running, or onTrue needs a false-then-true edge</span></li>
      <li><span class="num">4</span><span>Use retryWhileTrue deliberately (Lesson 25.6)</span></li>
    </ul></div>''',
        "speak": "If a command never starts, schedule may have been refused because a higher priority command owns the mechanism, or the same object is already running. If it never starts while disabled, in alpha 8 a mechanism cannot be commanded while disabled unless it opts in with controllable during disabled. If the second button press does nothing, build a fresh command, or use retry while true deliberately.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Checklist: Compiler and Crashes</h2><ul>
      <li><span class="num">1</span><span>"Builder stage" instead of Command: missing .named(...); do not cast</span></li>
      <li><span class="num">2</span><span>Coroutine not in scope or stored in a field: use the one passed to this body</span></li>
      <li><span class="num">3</span><span>Hardware moves with no command: make hardware private (Lesson 37.1)</span></li>
      <li><span class="num">4</span><span>Crash with a stack trace: look for CompletedWithError and fix the cause</span></li>
    </ul></div>''',
        "speak": "A compiler error about a builder stage means a missing named at the end of the chain. Add it; do not cast. A coroutine not in scope means a body used another command's coroutine, so give nested ones different names. If hardware moves with no command running, some code called a public motor method directly. And a crash with a stack trace means a command threw; the log shows completed with error.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Asking Why Schedule Refused</div>
    <pre class="code"><code><span class="t">Scheduler</span>.<span class="t">ScheduleResult</span> result = <span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">schedule</span>(command);
<span class="k">if</span> (!result.<span class="me">successful</span>())
{
    <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"could not schedule "</span> + command.<span class="me">name</span>() + <span class="s">": "</span> + result);
}</code></pre>''',
        "speak": "To ask schedule why it refused a command, keep its result. If it was not successful, print the command's name and the result. A refusal such as lower priority than running command names the blocker.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Refusals From Triggers</h2><ul>
      <li><span class="num">1</span><span>A trigger that schedules a command gets the same refusal</span></li>
      <li><span class="num">2</span><span>The result is not handed to you there</span></li>
      <li><span class="num">3</span><span>A missing Scheduled line in the event log is your clue</span></li>
      <li><span class="num">4</span><span>Trigger pitfalls: Chapters 38 and 39</span></li>
    </ul></div>''',
        "speak": "The same refusal happens when a trigger tries to schedule the command, but there the result is not handed to you, so the missing scheduled line in the event log is your clue. Trigger bindings have their own pitfalls, and Chapters 38 and 39 cover them.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Routine for Finding the Problem</h2><ul>
      <li><span class="num">1</span><span>1. Reproduce it in simulation, or on blocks</span></li>
      <li><span class="num">2</span><span>2. Turn on a listener for the five important events</span></li>
      <li><span class="num">3</span><span>3. Find your command by name and read the lines around it</span></li>
      <li><span class="num">4</span><span>4. Name the cause: Completed, Interrupted, or Canceled alone</span></li>
      <li><span class="num">5</span><span>5. Fix it, and run the same scenario to see the log change</span></li>
    </ul></div>''',
        "speak": "Here is a routine. One, reproduce it in simulation, or with the robot on blocks. Two, turn on a listener for scheduled, interrupted, canceled, completed and completed with error. Three, find your command by name and read the lines around where it stopped. Four, name the cause. Five, fix it, usually a requirement, a priority or a missing cleanup, and run the same scenario to see the log change.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Logging Mounted and Yielded events</li>
      <li><span class="check">!</span>Slow work in a listener</li>
      <li><span class="check">!</span>Scheduling or canceling from a listener</li>
      <li><span class="check">!</span>Treating every Canceled as a bug</li>
      <li><span class="check">!</span>Reporting Canceled and Interrupted as two problems</li>
      <li><span class="check">!</span>Unnamed or vaguely named commands</li>
      <li><span class="check">!</span>Looking for a one-shot in a snapshot</li>
    </ul></div>''',
        "speak": "Seven pitfalls. Logging mounted and yielded events, which bury everything. Slow work in a listener. Scheduling or canceling from a listener. Treating every cancel as a bug. Reporting canceled and interrupted as two problems when they are one story. Vague names. And looking for a one-shot in a snapshot.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>A snapshot shows what is running now; events show what happened and why.</li>
      <li><span class="check">&#10003;</span>An interruption emits Interrupted right before Canceled; a natural finish emits only Completed.</li>
      <li><span class="check">&#10003;</span>Register a listener with addEventListener; keep it short; never schedule or cancel from it.</li>
      <li><span class="check">&#10003;</span>Log events with a StringLogEntry and the snapshot with Telemetry.</li>
      <li><span class="check">&#10003;</span>Most bugs come from a short list: no yield, requirement or priority conflict, missing named, missing cleanup, or hardware reached around the scheduler.</li>
      <li><span class="check">&#10003;</span>When schedule refuses, the ScheduleResult and the missing Scheduled event say why.</li>
    </ul></div>''',
        "speak": "To recap. A snapshot shows what is running now; events show why. An interruption emits interrupted right before canceled; a natural finish emits only completed. Register a listener, keep it short, and never schedule or cancel from it. Log events to the data log, and the snapshot with Telemetry. Most bugs come from a short list. And when schedule refuses, the result and the missing scheduled event say why.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: A Listener</div>
    <pre class="code"><code><span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">addEventListener</span>(event -&gt; {
    <span class="k">if</span> (event <span class="k">instanceof</span> <span class="t">SchedulerEvent</span>.<span class="t">Scheduled</span> e)
    {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"scheduled "</span> + e.<span class="me">command</span>().<span class="me">name</span>());
    }
    <span class="k">else</span> <span class="k">if</span> (event <span class="k">instanceof</span> <span class="t">SchedulerEvent</span>.<span class="t">Completed</span> e)
    {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"finished "</span> + e.<span class="me">command</span>().<span class="me">name</span>());
    }
    <span class="k">else</span> <span class="k">if</span> (event <span class="k">instanceof</span> <span class="t">SchedulerEvent</span>.<span class="t">Canceled</span> e)
    {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"canceled "</span> + e.<span class="me">command</span>().<span class="me">name</span>());
    }
});

<span class="t">Command</span> wait = <span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; coroutine.<span class="me">wait</span>(<span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">2</span>))).<span class="me">named</span>(<span class="s">"Wait Two"</span>);
<span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">schedule</span>(wait);</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. After adding four imports, put this at the end of the Robot constructor. It listens for scheduled, completed and canceled events, then schedules a command that waits two seconds.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run it: scheduled Wait Two right away, finished Wait Two about 2 seconds later</span></li>
      <li><span class="num">2</span><span>Change wait to park: finished never prints</span></li>
      <li><span class="num">3</span><span>A started-and-never-ended command is what a stuck command looks like</span></li>
      <li><span class="num">4</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Run it, and you see scheduled Wait Two at once, and finished Wait Two about two seconds later. Other commands may appear too. Change the wait to park, and finished never prints: a command that started and never ended is exactly what a stuck command looks like. Then undo your changes. Next up, Chapter 38: the scheduler in depth.",
    },
]
