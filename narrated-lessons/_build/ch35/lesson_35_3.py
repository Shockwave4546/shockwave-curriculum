BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 35 &middot; WPILib Timers</div>
      <h1>Timing Patterns</h1>
      <p class="scr-sub">Pulsing, and signals that must be stable.</p>
    </div>''',
        "speak": "With start, get, has elapsed and restart from lesson 35.2, you can build almost any timing behavior without ever blocking. This lesson shows the two that robot code needs most often: doing something every so many seconds, called pulsing, and acting only on a signal that has been stable for a set time.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Pattern 1: pulsing, doing something every N seconds</span></li>
      <li><span class="num">2</span><span>Why the reset pattern drifts</span></li>
      <li><span class="num">3</span><span>advanceIfElapsed: pulses that stay on schedule</span></li>
      <li><span class="num">4</span><span>Pattern 2: a signal that must be stable</span></li>
      <li><span class="num">5</span><span>Where Debouncer comes in</span></li>
    </ul></div>''',
        "speak": "Here's the plan. First, pulsing, and why the obvious pattern drifts. Then advance if elapsed, which fixes it. Then stable signals, where noisy sensors must hold steady before the code believes them. And a look ahead at Debouncer, which packages that second pattern.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Pattern 1: Pulsing</h2><ul>
      <li><span class="num">1</span><span>Some jobs should not run every loop</span></li>
      <li><span class="num">2</span><span>Blinking a status light, sending telemetry, polling something slow</span></li>
      <li><span class="num">3</span><span>Obvious approach: check the timer, then reset it</span></li>
    </ul></div>''',
        "speak": "Some jobs should not run every loop. Blinking a status light, sending a telemetry message, polling something slow. The obvious pattern is to check the timer and reset it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Reset Pattern</div>
    <pre class="code"><code><span class="k">if</span> (timer.<span class="me">hasElapsed</span>(period))
{
    timer.<span class="me">reset</span>();
    <span class="me">doTheJob</span>();
}</code></pre>''',
        "speak": "If the timer has elapsed the period, reset it and do the job. This works, but it drifts.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why It Drifts</h2><ul>
      <li><span class="num">1</span><span>The robot checks once per 20 ms loop</span></li>
      <li><span class="num">2</span><span>The check passes on the first loop after the period ends</span></li>
      <li><span class="num">3</span><span>reset() throws the extra time away</span></li>
      <li><span class="num">4</span><span>Period 0.05 s is 2.5 loops, so it passes after 3 loops: 60 ms</span></li>
      <li><span class="num">5</span><span>One second: 16 pulses instead of 20</span></li>
    </ul></div>''',
        "speak": "Why does it drift? The robot only checks once per twenty millisecond loop, so the check passes on the first loop after the period ends. Then reset throws that extra time away. With a period of point zero five seconds, which is two and a half loops, the check passes after three loops, sixty milliseconds. Over one second, you get sixteen pulses instead of twenty.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">advanceIfElapsed</div>
    <pre class="code"><code><span class="k">if</span> (timer.<span class="me">advanceIfElapsed</span>(period))
{
    <span class="me">doTheJob</span>();
}</code></pre>''',
        "speak": "W P I lib has a method made for this, advance if elapsed. When the period has passed, it returns true and moves the timer's start forward by exactly one period, not to now.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Leftover Time Is Kept</h2><ul>
      <li><span class="num">1</span><span>Returns true and moves the start forward by exactly one period</span></li>
      <li><span class="num">2</span><span>The leftover time stays on the timer</span></li>
      <li><span class="num">3</span><span>It counts toward the next pulse</span></li>
      <li><span class="num">4</span><span>The same one-second run gives 20 pulses</span></li>
      <li><span class="num">5</span><span>WPILib: periodic work 'without drifting'</span></li>
    </ul></div>''',
        "speak": "The leftover time, the part of the period that the late check wasted, stays on the timer and counts toward the next pulse. So pulses stay on schedule, and the same one second run gives twenty pulses. W P I lib's documentation says this method is for periodic work without drifting.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Blinking Status Light</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">StatusLight</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">Timer</span> blinkTimer = <span class="t">Timer</span>.<span class="me">createStarted</span>();
    <span class="k">private</span> <span class="k">boolean</span> lit = <span class="k">false</span>;

    <span class="c">// Called once every loop</span>
    <span class="k">public</span> <span class="k">void</span> <span class="me">update</span>()
    {
        <span class="k">if</span> (blinkTimer.<span class="me">advanceIfElapsed</span>(<span class="n">0.25</span>))
        {
            lit = !lit;
        }
    }

    <span class="k">public</span> <span class="k">boolean</span> <span class="me">isLit</span>()
    {
        <span class="k">return</span> lit;
    }
}</code></pre>''',
        "speak": "A status light that blinks twice a second is a good use. It flips every point two five seconds, so one full on and off cycle takes half a second. Update calls advance if elapsed, and when it returns true, the light flips.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Limits of advanceIfElapsed</h2><ul>
      <li><span class="num">1</span><span>It returns true at most once per call</span></li>
      <li><span class="num">2</span><span>Call it once per loop for a given timer: a second call steals a pulse</span></li>
      <li><span class="num">3</span><span>A period shorter than the 20 ms loop can never keep up</span></li>
      <li><span class="num">4</span><span>For work faster than the loop: addPeriodic, in Lesson 35.4</span></li>
    </ul></div>''',
        "speak": "Advance if elapsed can return true at most once per call, and each true uses up one period. So call it once per loop for a given timer, because a second call in the same loop steals a pulse. And a period shorter than the twenty millisecond loop can never keep up. For work faster than the loop, lesson 35.4 has add periodic.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Pattern 2: A Signal That Must Be Stable</h2><ul>
      <li><span class="num">1</span><span>Beam-break sensors flicker as a game piece bounces past</span></li>
      <li><span class="num">2</span><span>Limit switches chatter; vision targets vanish for one frame</span></li>
      <li><span class="num">3</span><span>Acting on the first reading makes the robot twitchy</span></li>
      <li><span class="num">4</span><span>Cure: true continuously for N seconds before believing it</span></li>
    </ul></div>''',
        "speak": "Real sensors are noisy. A beam break sensor can flicker as a game piece bounces past, a limit switch can chatter, and a vision target can disappear for a single frame. Acting on the very first reading makes the robot twitchy. A common cure is to require that the signal has been true continuously for a set time before the code believes it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Stable Intake Sensor</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">IntakeSensor</span>
{
    <span class="k">private</span> <span class="k">static</span> <span class="k">final</span> <span class="k">double</span> STABLE_SECONDS = <span class="n">0.2</span>;
    <span class="k">private</span> <span class="k">final</span> <span class="t">Timer</span> stableTimer = <span class="k">new</span> <span class="t">Timer</span>();
    <span class="k">private</span> <span class="k">boolean</span> wasBroken = <span class="k">false</span>;

    <span class="c">// Called once every loop with the raw sensor reading</span>
    <span class="k">public</span> <span class="k">boolean</span> <span class="me">hasPiece</span>(<span class="k">boolean</span> beamBroken)
    {
        <span class="k">if</span> (beamBroken &amp;&amp; !wasBroken)
        {
            stableTimer.<span class="me">restart</span>();
        }
        wasBroken = beamBroken;
        <span class="k">return</span> beamBroken &amp;&amp; stableTimer.<span class="me">hasElapsed</span>(STABLE_SECONDS);
    }
}</code></pre>''',
        "speak": "Here the timer measures how long the beam has been broken. When the beam becomes broken, we restart the timer. We remember this loop's reading. And we report a piece only while the beam is broken and the timer has reached point two seconds.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How the Stability Check Reads</h2><ul>
      <li><span class="num">1</span><span>1. Beam becomes broken: restart() a fresh timing</span></li>
      <li><span class="num">2</span><span>2. Remember this loop's reading in wasBroken</span></li>
      <li><span class="num">3</span><span>3. Report a piece only while broken AND the timer reached 0.2 s</span></li>
      <li><span class="num">4</span><span>A one-loop flicker makes the answer false; the next break restarts the 0.2 s</span></li>
      <li><span class="num">5</span><span>Price: the answer comes 0.2 s late; pick the shortest period that works</span></li>
    </ul></div>''',
        "speak": "If the beam flickers clear for even one loop, the answer is false, and when it breaks again, restart begins the point two seconds over. A flicker can never add up to a detection. The price is a small delay, so pick the shortest period that removes the noise; a tenth or two of a second is typical.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Drop Must Zero the Timer</h2><ul>
      <li><span class="num">1</span><span>Another way: stop and reset when false, start when true</span></li>
      <li><span class="num">2</span><span>Either way, a drop in the signal must zero the timer</span></li>
      <li><span class="num">3</span><span>stop() alone is not enough: start() resumes from the old value</span></li>
      <li><span class="num">4</span><span>Chapter 39 introduces the ready-made Debouncer class</span></li>
      <li><span class="num">5</span><span>Writing it once with a Timer shows what it does</span></li>
    </ul></div>''',
        "speak": "You can get the same behavior by stopping and resetting the timer when the signal is false, and starting it when true. Either way, a drop in the signal must zero the timer. Pausing with stop alone is not enough, because the next start carries on from the old value. Chapter thirty-nine introduces the ready made Debouncer class, which packages this pattern.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Pulsing with reset() instead of advanceIfElapsed</li>
      <li><span class="check">!</span>Calling advanceIfElapsed more than once per loop</li>
      <li><span class="check">!</span>Expecting pulses faster than the loop</li>
      <li><span class="check">!</span>Pausing instead of resetting a stable-signal timer</li>
      <li><span class="check">!</span>Restarting the timer every loop the signal is true</li>
      <li><span class="check">!</span>Choosing the stable time too long</li>
    </ul></div>''',
        "speak": "Six pitfalls. Pulsing with reset, which drifts. Calling advance if elapsed twice in one loop. Expecting pulses faster than the loop. Pausing instead of resetting a stable signal timer. Restarting every loop the signal is true, so it never gets past one loop's length; restart only when it becomes true. And choosing a stable time too long.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Every N seconds: timer.advanceIfElapsed(N) keeps pulses on schedule.</li>
      <li><span class="check">&#10003;</span>hasElapsed then reset() drifts by up to one loop per pulse.</li>
      <li><span class="check">&#10003;</span>Stable signal: restart when it becomes true; report true while true and elapsed.</li>
      <li><span class="check">&#10003;</span>A drop in the signal must zero the timer; stop() is not enough.</li>
      <li><span class="check">&#10003;</span>Call advanceIfElapsed once per loop per timer; no periods shorter than the loop.</li>
    </ul></div>''',
        "speak": "To recap. To do something every so many seconds, use advance if elapsed. Checking and calling reset drifts. For a stable signal, restart the timer when the signal becomes true, and report true only while it is true and the timer has reached the period. A drop must zero the timer. And call advance if elapsed once per loop per timer.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Count Pulses</div>
    <pre class="code"><code><span class="k">if</span> (pulseTimer.<span class="me">advanceIfElapsed</span>(<span class="n">0.03</span>))
{
    pulseCount++;
    <span class="k">if</span> (pulseCount % <span class="n">100</span> == <span class="n">0</span>)
    {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"100 pulses at "</span> + <span class="t">Timer</span>.<span class="me">getTimestamp</span>());
    }
}</code></pre>''',
        "speak": "The lesson page has a simulation checklist. You add a started timer, a pulse counter, and these lines to robot periodic. A pulse is due every thirty milliseconds.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run it: a line about every 3 seconds (100 pulses x 0.03 s)</span></li>
      <li><span class="num">2</span><span>Swap in hasElapsed plus reset(): each pulse passes on the second loop, 40 ms</span></li>
      <li><span class="num">3</span><span>The lines now print about every 4 seconds: that is the drift</span></li>
      <li><span class="num">4</span><span>Undo everything; do not commit</span></li>
    </ul></div>''',
        "speak": "Run it, and a line prints about every three seconds. Then swap in the has elapsed and reset version. The check only passes on the second loop, forty milliseconds, so lines now come about every four seconds. That gap is the drift. Undo your changes afterward. Next up, lesson 35.4: scheduling functions.",
    },
]
