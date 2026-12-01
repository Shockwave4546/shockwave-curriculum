BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 39 &middot; WPILib Triggers</div>
      <h1>Debouncing, Hysteresis and Combining Triggers</h1>
      <p class="scr-sub">Cleaning up noisy signals, and building bigger conditions.</p>
    </div>''',
        "speak": "Real sensors are noisy. A limit switch bounces for a few milliseconds when it closes, a flywheel speed hovers around its target, a stick drifts. A trigger built straight on such a signal fires at the wrong moments. This lesson explains exactly what debounce does and what it costs, adds hysteresis for noisy numbers, and ends with rules for combining triggers.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>What debounce does, exactly</span></li>
      <li><span class="num">2</span><span>Two ways to debounce, and the price</span></li>
      <li><span class="num">3</span><span>Hysteresis: two thresholds</span></li>
      <li><span class="num">4</span><span>Combining triggers</span></li>
      <li><span class="num">5</span><span>Pulses and counting presses</span></li>
    </ul></div>''',
        "speak": "Here is the plan. What debounce does, exactly, with a worked trace. Two ways to use it, and its price. Hysteresis, which fixes a value that hovers. Combining triggers into bigger conditions. And pulses and counting presses.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Debounce Does</h2><ul>
      <li><span class="num">1</span><span>A baseline: the value it currently reports</span></li>
      <li><span class="num">2</span><span>The input must differ from it for the whole window</span></li>
      <li><span class="num">3</span><span>Any sample equal to the baseline restarts the clock</span></li>
      <li><span class="num">4</span><span>RISING: baseline starts false; filters only the change to true</span></li>
      <li><span class="num">5</span><span>FALLING: baseline starts true; filters only the change to false</span></li>
      <li><span class="num">6</span><span>BOTH: follows the output; filters both</span></li>
    </ul></div>''',
        "speak": "A debounce filter keeps a baseline, the value it currently reports. The input has to differ from the baseline continuously for the whole window before the output changes. Every sample where the input equals the baseline restarts the clock. There are three types. Rising, the default, starts false and filters only the change to true. Falling starts true and filters only the change to false. Both follows the output and filters both directions.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">One Noisy Input, Three Types</div>
    <pre class="code"><code>raw     0011101111100111111000
RISING  0001100111100011111000
FALLING 1111111111110111111100
BOTH    0001111111110011111100</code></pre>''',
        "speak": "Here is one noisy input run through all three types, one sample every quarter second with a half second window. A one is true. This is the program from Worked Example 39.3.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the Trace</h2><ul>
      <li><span class="num">1</span><span>RISING waits to turn on, but drops at once on a one-sample dropout</span></li>
      <li><span class="num">2</span><span>FALLING starts true even though the input began false</span></li>
      <li><span class="num">3</span><span>BOTH ignores the one-sample dropout entirely</span></li>
      <li><span class="num">4</span><span>BOTH turns off only after two false samples in a row</span></li>
      <li><span class="num">5</span><span>Rely on the rule: steady for the whole window, or no change</span></li>
    </ul></div>''',
        "speak": "Read it column by column. Rising waits before turning on, but when raw drops for a single sample, rising drops at once. So a one sample dropout while a switch is really pressed still gets through. Falling starts true, even though the input began false. Both ignores the one sample dropout completely, and turns off only after two false samples in a row. Do not rely on exact timing; rely on the rule: steady for the whole window, or no change.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Debouncing a Trigger</div>
    <pre class="code"><code><span class="t">Trigger</span> steadyPressed = pressed.<span class="me">debounce</span>(<span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">0.05</span>), <span class="t">DebounceType</span>.BOTH);</code></pre>''',
        "speak": "On a trigger, use the debounce method from lesson 25.6. The time is a time value. This trigger follows the pressed trigger, but only changes after it has been steady for fifty milliseconds, in both directions.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Debouncing a Plain Boolean</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">final</span> <span class="t">Debouncer</span> jamFilter = <span class="k">new</span> <span class="t">Debouncer</span>(<span class="n">0.25,</span> <span class="t">DebounceType</span>.RISING);

<span class="k">public</span> <span class="k">boolean</span> isJammed()
{
    <span class="k">return</span> jamFilter.<span class="me">calculate</span>(motorCurrent() &gt; <span class="n">40.0</span>); <span class="c">// call this once per loop</span>
}</code></pre>''',
        "speak": "For a plain boolean that is not a trigger, use the filter class itself, Debouncer, from the math filter package. Here the time is a plain double, in seconds. A Debouncer has memory, so calculate must be called every loop, because the window is measured between calls. Skipping loops, or calling it twice per loop from two places, breaks the timing.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Debounce Has a Price</h2><ul>
      <li><span class="num">1</span><span>It buys a clean signal with delay</span></li>
      <li><span class="num">2</span><span>A rising window of 0.25 s: told a quarter second late</span></li>
      <li><span class="num">3</span><span>Choose the shortest window that removes the noise: 0.05 s is often plenty</span></li>
      <li><span class="num">4</span><span>Debounce the noisy source; publish the clean trigger from the mechanism</span></li>
      <li><span class="num">5</span><span>Never debounce a safety stop</span></li>
    </ul></div>''',
        "speak": "Debouncing buys a clean signal with delay. A quarter second rising window means the robot learns that a switch closed a quarter second late, at least. Choose the shortest window that removes the noise; a bouncing switch settles in milliseconds, so fifty milliseconds is often plenty. Debounce the noisy source and publish the clean trigger from the mechanism. And never put a debounce on a safety stop: stop the motor in the mechanism's own code, at once.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Hysteresis: Two Thresholds</h2><ul>
      <li><span class="num">1</span><span>Debounce fixes brief glitches, not a long hover</span></li>
      <li><span class="num">2</span><span>A flywheel near 4,800 R P M keeps reading 4,790, 4,810, 4,790</span></li>
      <li><span class="num">3</span><span>One threshold: the trigger flips on every wobble</span></li>
      <li><span class="num">4</span><span>Turn on at the upper threshold, off below the lower</span></li>
      <li><span class="num">5</span><span>Between them: keep what it was</span></li>
    </ul></div>''',
        "speak": "Debounce fixes brief glitches. It does not fix a signal that hovers around a threshold for a long time, like a flywheel at forty eight hundred R P M that keeps reading forty seven ninety, forty eight ten, forty seven ninety. With one threshold, the trigger flips on every wobble, and every flip schedules or cancels a command. Hysteresis uses two thresholds. It turns on at the upper one, off only below the lower one, and in between keeps whatever it was.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Single Threshold Versus Hysteresis</div>
    <pre class="code"><code>value        4400   4700   4850   4790   4810   4790   4690   4810
single&gt;=4800 false  false  true   false  true   false  false  true
hysteresis   false  false  true   true   true   true   false  true</code></pre>''',
        "speak": "Here a lower threshold of forty seven hundred and an upper one of forty eight hundred. The single threshold flickers on the hover. Hysteresis stays on until the speed really drops, which is the reading of four thousand six hundred ninety.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Hysteresis Class</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Hysteresis</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="k">double</span> lower;
    <span class="k">private</span> <span class="k">final</span> <span class="k">double</span> upper;
    <span class="k">private</span> <span class="k">boolean</span> state = false;

    <span class="k">public</span> <span class="t">Hysteresis</span>(<span class="k">double</span> lower, <span class="k">double</span> upper)
    {
        this.lower = lower;
        this.upper = upper;
    }
</code></pre>''',
        "speak": "W P I lib 2027 has no hysteresis class; the alpha eight source was checked. So it is a short class you write. It keeps a lower threshold, an upper threshold, and a state that starts false. The constructor stores both thresholds.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Hysteresis Class, Continued</div>
    <pre class="code"><code>    <span class="k">public</span> <span class="k">boolean</span> update(<span class="k">double</span> value)
    {
        <span class="k">if</span> (value &gt;= upper)
        {
            state = true;
        }
        <span class="k">else</span> <span class="k">if</span> (value &lt; lower)
        {
            state = false;
        }
        <span class="k">return</span> state;
    }
}</code></pre>''',
        "speak": "Update takes a value. If it reaches the upper threshold, the state becomes true. Otherwise, if it falls below the lower threshold, the state becomes false. In between, the state is left alone. Then it returns the state.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Using It Inside a Trigger</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">final</span> <span class="t">Hysteresis</span> speedCheck = <span class="k">new</span> <span class="t">Hysteresis</span>(<span class="n">4700,</span> <span class="n">4800</span>);
<span class="k">public</span> <span class="k">final</span> <span class="t">Trigger</span> atSpeed = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; speedCheck.<span class="me">update</span>(rpm()));</code></pre>''',
        "speak": "Use it inside a trigger. Update changes the object's state, so only one trigger should call it, which a trigger does exactly once per poll, as lesson 39.1 said. The at speed trigger now follows the flywheel with a lower limit of forty seven hundred and an upper limit of forty eight hundred.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Hysteresis, Then Debounce</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">final</span> <span class="t">Trigger</span> readyToFeed = atSpeed.<span class="me">debounce</span>(<span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">0.5</span>));</code></pre>''',
        "speak": "Debounce and hysteresis work well together, in this order. Hysteresis first, to stop the hover. Then a short rising debounce, so a command only starts after the signal has been steadily true. Here ready to feed waits half a second of steady at speed.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Combining Triggers</h2><ul>
      <li><span class="num">1</span><span>and, or, negate build a new trigger from cached parent values</span></li>
      <li><span class="num">2</span><span>Name the pieces first</span></li>
      <li><span class="num">3</span><span>No precedence: a.or(b).and(c) means (a or b) and c</span></li>
      <li><span class="num">4</span><span>and and or accept any BooleanSupplier</span></li>
    </ul></div>''',
        "speak": "And, or and negate each build a new trigger from cached parent values and leave the originals unchanged. A few habits keep larger conditions readable. Name the pieces: build each idea as its own named trigger, then combine the names. Mixing and with or has no precedence; a chain is read left to right, so a or b, and c means a or b, then and c. And and and or accept any boolean supplier, so you can mix a trigger with a plain lambda.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Named Pieces</div>
    <pre class="code"><code><span class="t">Trigger</span> anyStop = driverStop.<span class="me">or</span>(operatorStop);
<span class="t">Trigger</span> safeToFire = atSpeed.<span class="me">and</span>(aimed).<span class="me">and</span>(anyStop.<span class="me">negate</span>());</code></pre>''',
        "speak": "Any stop is the driver stop or the operator stop. Safe to fire is at speed, and aimed, and not any stop. Each piece is a name, so nobody has to untangle a long chain in the pit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Pulses and Counting Presses</h2><ul>
      <li><span class="num">1</span><span>risingEdge and fallingEdge: true for one loop at the change</span></li>
      <li><span class="num">2</span><span>Bind them with onTrue, never whileTrue</span></li>
      <li><span class="num">3</span><span>Filter first, then take the edge</span></li>
      <li><span class="num">4</span><span>multiPress(count, time): true while at least count rising edges fit in the window</span></li>
      <li><span class="num">5</span><span>EdgeCounterFilter counts for plain booleans, only true while input is high</span></li>
    </ul></div>''',
        "speak": "Two more tools shape a signal in time. Rising edge and falling edge make a trigger that is true for one loop at the change. Bind them with on true, never while true, because the command would be canceled on the next loop. To get a clean pulse from a noisy switch, filter first and take the edge after. Multi press is true while at least that many rising edges happened within the window, so a double tap stays true for the rest of its window.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Debouncing a safety stop</span></li>
      <li><span class="num">2</span><span>Default RISING and expecting dropouts to be filtered</span></li>
      <li><span class="num">3</span><span>FALLING starts true</span></li>
      <li><span class="num">4</span><span>A window longer than the real signal</span></li>
      <li><span class="num">5</span><span>Calling a Debouncer or hysteresis from two places, or not every loop</span></li>
      <li><span class="num">6</span><span>A single threshold on a hovering value</span></li>
      <li><span class="num">7</span><span>Lower threshold above the upper one</span></li>
      <li><span class="num">8</span><span>whileTrue on risingEdge</span></li>
      <li><span class="num">9</span><span>Long unnamed and/or chains</span></li>
    </ul></div>''',
        "speak": "The pitfalls. Debouncing a safety stop. Expecting the default rising debounce to filter dropouts; use both. Forgetting that falling starts true. A window longer than the real signal, which never fires. Calling a debouncer or hysteresis object from two places, or not every loop. A single threshold on a hovering value. Swapping the lower and upper thresholds. While true on a rising edge. And long and or chains with no names.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Debounce changes only after the input differs from the baseline for the whole window</span></li>
      <li><span class="num">2</span><span>Triggers: trigger.debounce; plain booleans: Debouncer.calculate once per loop</span></li>
      <li><span class="num">3</span><span>Delay equals the window: keep it short, never on a safety stop</span></li>
      <li><span class="num">4</span><span>Hysteresis: upper turns on, lower turns off; you write the class</span></li>
      <li><span class="num">5</span><span>Combine named triggers; chains read left to right</span></li>
      <li><span class="num">6</span><span>risingEdge is a one-loop pulse; multiPress lasts its window</span></li>
    </ul></div>''',
        "speak": "Key takeaways. A debounce filter changes its output only after the input has differed from the baseline for the whole window. Rising filters the change to true, falling starts true and filters the change to false, and both filters both. Use the trigger method for triggers, and Debouncer, once per loop, for plain booleans. Debounce adds delay, so keep it short. Hysteresis stops a hovering value from flickering. Combine named triggers. And edges are one loop pulses.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: A Fake Flywheel</div>
    <pre class="code"><code><span class="k">private</span> <span class="k">static</span> <span class="k">double</span> fakeRpm(<span class="k">int</span> poll)
{
    <span class="k">return</span> poll % <span class="n">2</span> == <span class="n">0</span> ? <span class="n">4820</span> : <span class="n">4780</span>;
}</code></pre>''',
        "speak": "The lesson page has a checklist for simulation. Add the two imports, then add this method to the Robot class. It is a fake flywheel speed that alternates between forty eight twenty and forty seven eighty on every loop, hovering around forty eight hundred.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Two Triggers</div>
    <pre class="code"><code><span class="k">int</span>[] polls = {<span class="n">0</span>};
<span class="k">int</span>[] singleRises = {<span class="n">0</span>};
<span class="k">int</span>[] hysteresisRises = {<span class="n">0</span>};
<span class="k">boolean</span>[] on = {false};
<span class="t">Trigger</span> single = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; {
    polls[<span class="n">0</span>]++;
    <span class="k">if</span> (polls[<span class="n">0</span>] == <span class="n">50</span>)
    {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"single rose "</span> + singleRises[<span class="n">0</span>] + <span class="s">" times, hysteresis rose "</span> + hysteresisRises[<span class="n">0</span>] + <span class="s">" time(s)"</span>);
    }
    <span class="k">return</span> fakeRpm(polls[<span class="n">0</span>]) &gt;= <span class="n">4800</span>;
});</code></pre>''',
        "speak": "Then put this at the end of the Robot constructor. Counters for polls, single rises, and hysteresis rises. The single trigger counts polls, prints a summary at poll fifty, and is true at or above forty eight hundred.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It Yourself: Two Triggers, Continued</div>
    <pre class="code"><code><span class="t">Trigger</span> hysteresis = <span class="k">new</span> <span class="t">Trigger</span>(() -&gt; {
    <span class="k">double</span> rpm = fakeRpm(polls[<span class="n">0</span>]);
    <span class="k">if</span> (rpm &gt;= <span class="n">4800</span>) { on[<span class="n">0</span>] = true; } <span class="k">else</span> <span class="k">if</span> (rpm &lt; <span class="n">4700</span>) { on[<span class="n">0</span>] = false; }
    <span class="k">return</span> on[<span class="n">0</span>];
});
single.<span class="me">onTrue</span>(<span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; singleRises[<span class="n">0</span>]++).<span class="me">named</span>(<span class="s">"Single"</span>));
hysteresis.<span class="me">onTrue</span>(<span class="t">Command</span>.<span class="me">noRequirements</span>(coroutine -&gt; hysteresisRises[<span class="n">0</span>]++).<span class="me">named</span>(<span class="s">"Hysteresis"</span>));</code></pre>''',
        "speak": "The hysteresis trigger turns on at forty eight hundred and off below forty seven hundred. Then each trigger gets an on true binding that counts its rises.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run Simulate Robot Code; wait about 1 second</span></li>
      <li><span class="num">2</span><span>See: single rose 24 times, hysteresis rose 1 time(s)</span></li>
      <li><span class="num">3</span><span>Change 4700 to 4850 in the hysteresis condition</span></li>
      <li><span class="num">4</span><span>Run again: the second number jumps to about 24</span></li>
      <li><span class="num">5</span><span>Undo; do not commit</span></li>
    </ul></div>''',
        "speak": "Run Simulate Robot Code and wait about a second. You should see single rose twenty four times, hysteresis rose one time. Stop, and change forty seven hundred to forty eight fifty, so the lower threshold is above the upper one. Run again: the second number jumps to about twenty four, because the trigger now follows the wobble too. Then undo your changes. That is lesson 39.3, and the end of chapter thirty-nine. Next up, chapter forty: alerts.",
    },
]
