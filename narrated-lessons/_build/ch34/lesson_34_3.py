BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 34 &middot; Vendor Units &amp; Conversions</div>
      <h1>Motor Rotations to Mechanism Distance</h1>
      <p class="scr-sub">Undo the gearbox, then turn rotations into distance.</p>
    </div>''',
        "speak": "A motor controller does not know how far an elevator has risen or how far a wheel has driven. It knows how many times its own shaft has turned. Getting from the motor turned twenty-one times to the robot moved point nine six meters takes two steps. Undo the gearbox, then turn the remaining rotations into distance. Almost every mechanism on the robot needs this conversion.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 1: The Gear Ratio</h2><ul>
      <li><span class="num">1</span><span>A gearbox sits between motor and mechanism</span></li>
      <li><span class="num">2</span><span>Gear ratio: motor turns per one turn of the output shaft</span></li>
      <li><span class="num">3</span><span>10.48:1 means the motor turns 10.48 times per wheel turn</span></li>
      <li><span class="num">4</span><span>Motor to mechanism: divide by the ratio</span></li>
    </ul></div>''',
        "speak": "Motors spin fast and mechanisms need to move slowly with force, so a gearbox sits between them. The gear ratio says how many times the motor turns for one turn of the output shaft. A ratio of ten point four eight to one means the motor turns ten point four eight times while the wheel turns once. So to go from motor rotations to mechanism rotations, you divide by the ratio.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Dividing by the Ratio</div>
    <pre class="code"><code><span class="t">double</span> gearRatio = <span class="n">10.48</span>;

<span class="t">Angle</span> motorAngle = <span class="t">Rotations</span>.<span class="me">of</span>(<span class="n">21.0</span>);
<span class="t">Angle</span> wheelAngle = motorAngle.<span class="me">div</span>(gearRatio);

<span class="t">System</span>.out.<span class="me">println</span>(wheelAngle.<span class="me">in</span>(<span class="t">Rotations</span>));</code></pre>
    <pre class="code"><code>2.00381679389313</code></pre>''',
        "speak": "The motor turned twenty-one times, and the wheel turned about two point zero zero four times. An Angle divided by a plain number is still an Angle. The number ten point four eight carries no unit, because it is a ratio of two turn counts.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Smaller Number Rule</h2><ul>
      <li><span class="num">1</span><span>A reduction makes the mechanism slower than the motor</span></li>
      <li><span class="num">2</span><span>The mechanism number is always the smaller one</span></li>
      <li><span class="num">3</span><span>A bigger answer means you multiplied by mistake</span></li>
    </ul></div>''',
        "speak": "If you remember only one thing, remember this. A reduction makes the mechanism slower than the motor, so the mechanism's number is always the smaller one. When your answer comes out bigger than the motor's, you multiplied by mistake.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Step 2: Circumference</div>
    <pre class="code"><code><span class="t">Distance</span> wheelDiameter = <span class="t">Inches</span>.<span class="me">of</span>(<span class="n">6.0</span>);
<span class="t">Distance</span> circumference = wheelDiameter.<span class="me">times</span>(<span class="t">Math</span>.<span class="t">PI</span>);

<span class="t">System</span>.out.<span class="me">println</span>(circumference.<span class="me">toLongString</span>());</code></pre>
    <pre class="code"><code>18.849555921538755 Inch</code></pre>''',
        "speak": "When a wheel turns once, it rolls forward by its circumference, which is pi times its diameter. A pulley or drum that winds a cable moves the cable by its circumference per turn in the same way. Multiplying a Distance by pi leaves a Distance, so the unit carries through. Six inches gives about eighteen point eight five inches, per turn.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Distance Traveled</div>
    <pre class="code"><code><span class="t">Distance</span> traveled = circumference.<span class="me">times</span>(wheelAngle.<span class="me">in</span>(<span class="t">Rotations</span>));

<span class="t">System</span>.out.<span class="me">println</span>(traveled.<span class="me">in</span>(<span class="t">Meters</span>));</code></pre>
    <pre class="code"><code>0.9593848405103792</code></pre>''',
        "speak": "The distance traveled is that circumference, times the number of turns the wheel made. The result is about point nine five nine four meters.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Deliberate in</h2><ul>
      <li><span class="num">1</span><span>wheelAngle.in(Rotations) is a count of turns</span></li>
      <li><span class="num">2</span><span>No simple distance-per-turn unit to multiply by an Angle</span></li>
      <li><span class="num">3</span><span>We name the unit and go straight back into a Distance</span></li>
      <li><span class="num">4</span><span>Everything before and after stays typed</span></li>
    </ul></div>''',
        "speak": "This is the one place in the lesson where we deliberately take a plain number out of a measure. Wheel angle in Rotations is a count of turns, and the library has no simple distance-per-turn unit that would let us multiply a circumference by an Angle directly. So we call in on purpose, we name the unit, and the result goes straight back into a Distance. Everything before and after stays typed.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Whole Formula</div>
    <pre class="code"><code><span class="t">Distance</span> traveled = wheelDiameter.<span class="me">times</span>(<span class="t">Math</span>.<span class="t">PI</span>).<span class="me">times</span>(motorAngle.<span class="me">in</span>(<span class="t">Rotations</span>) / gearRatio);</code></pre>''',
        "speak": "The whole formula in one line. Distance equals diameter times pi, times motor rotations divided by gear ratio. Say it in words once, so you recognize it when you meet it again in a vendor's example.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Same Idea on an Elevator</div>
    <pre class="code"><code><span class="t">Distance</span> drum = <span class="t">Inches</span>.<span class="me">of</span>(<span class="n">1.75</span>);
<span class="t">double</span> ratio = <span class="n">9.0</span>;

<span class="t">Angle</span> motorAngle = <span class="t">Rotations</span>.<span class="me">of</span>(<span class="n">18.0</span>);
<span class="t">Distance</span> height = drum.<span class="me">times</span>(<span class="t">Math</span>.<span class="t">PI</span>).<span class="me">times</span>(motorAngle.<span class="me">in</span>(<span class="t">Rotations</span>) / ratio);

<span class="t">System</span>.out.<span class="me">println</span>(height.<span class="me">in</span>(<span class="t">Inches</span>));</code></pre>
    <pre class="code"><code>10.995574287564276</code></pre>''',
        "speak": "An elevator works the same way, with a drum instead of a wheel. The drum has a one point seven five inch effective diameter and the gearbox is nine to one. Eighteen motor rotations are two drum rotations, and two trips around the drum raise the carriage about eleven inches.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Elevator and Arm Notes</h2><ul>
      <li><span class="num">1</span><span>Chain or belt: use the sprocket pitch diameter</span></li>
      <li><span class="num">2</span><span>Use the effective diameter: layered cable winds larger each layer</span></li>
      <li><span class="num">3</span><span>An arm has an angle and no distance</span></li>
      <li><span class="num">4</span><span>Arm: only Step 1, motorAngle.div(gearRatio)</span></li>
    </ul></div>''',
        "speak": "A chain or belt on a sprocket uses the sprocket's pitch diameter, the diameter of the circle the chain wraps around. And the effective diameter is what matters: a cable that stacks in layers on a drum winds on a slightly larger diameter each layer. An arm is the easy case. It has an angle and no distance at all, so you only do step one.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Going the Other Way</div>
    <pre class="code"><code><span class="t">Distance</span> setpoint = <span class="t">Inches</span>.<span class="me">of</span>(<span class="n">30.0</span>);
<span class="t">double</span> motorTurns = setpoint.<span class="me">div</span>(circumference).<span class="me">in</span>(<span class="t">Value</span>) * gearRatio;</code></pre>''',
        "speak": "Setpoints go the opposite direction. You know the height you want, and need to tell the motor how many rotations to make. Reverse each step. Divide by the circumference to get mechanism rotations, then multiply by the gear ratio. A distance divided by a distance has no unit left, so the library returns a Dimensionless measure, and in Value takes its number out.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Check with a Sanity Number</h2><ul>
      <li><span class="num">1</span><span>6 inch wheel, 30 inch move: 1.5915 wheel rotations, 16.679 motor rotations</span></li>
      <li><span class="num">2</span><span>Divide became multiply; multiply became divide</span></li>
      <li><span class="num">3</span><span>One wheel turn must move one circumference, about 18.85 inches</span></li>
      <li><span class="num">4</span><span>Real wheels wear: measure the wheel you have</span></li>
    </ul></div>''',
        "speak": "For the six inch wheel, a thirty inch move is one point five nine one five wheel rotations and sixteen point six seven nine motor rotations. Before trusting any conversion, ask whether the answer makes sense. One full wheel turn should move the robot exactly one circumference, about eighteen point eight five inches. If a turn gave two inches or two hundred, something is wrong. Real wheels wear too, so measure the wheel you actually have.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Multiplying by the gear ratio instead of dividing.</li>
      <li><span class="check">!</span>Using the radius where the formula wants the diameter.</li>
      <li><span class="check">!</span>Forgetting the unit of the diameter.</li>
      <li><span class="check">!</span>Treating a raw reading as mechanism rotations.</li>
      <li><span class="check">!</span>Using degrees where the code expects rotations.</li>
      <li><span class="check">!</span>Not sanity-checking.</li>
    </ul></div>''',
        "speak": "Six pitfalls. Multiplying by the gear ratio instead of dividing. Using the radius where the formula wants the diameter, which is off by exactly two. Forgetting the unit of the diameter. Inches and meters are very different wheels. Treating a raw motor reading as mechanism rotations. Using degrees where the code expects rotations. And not sanity-checking.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>The gear ratio is motor turns per mechanism turn, so divide by it.</li>
      <li><span class="check">&#10003;</span>One wheel turn moves it by pi times its diameter.</li>
      <li><span class="check">&#10003;</span>Distance = diameter times pi times motor rotations over gear ratio.</li>
      <li><span class="check">&#10003;</span>Distance back to motor rotations: divide by circumference, multiply by ratio.</li>
      <li><span class="check">&#10003;</span>Use the effective diameter and check one turn gives one circumference.</li>
    </ul></div>''',
        "speak": "To recap. The gear ratio is motor turns per mechanism turn, so going from motor to mechanism divides by it. One turn of a wheel or drum moves it by its circumference, pi times its diameter. Distance is diameter times pi, times motor rotations divided by gear ratio. Going back from a distance divides by the circumference and multiplies by the gear ratio. Use the effective diameter, and check that one turn gives one circumference.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Divide 21 motor rotations by 10.48</span></li>
      <li><span class="num">2</span><span>Compute a 6 inch wheel circumference</span></li>
      <li><span class="num">3</span><span>Multiply by the ratio on purpose, see about 105</span></li>
      <li><span class="num">4</span><span>Check the elevator: about 10.9956 inches</span></li>
      <li><span class="num">5</span><span>Go the other way: about 16.679 motor turns</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. In the same scratch file, you divide by the gear ratio, compute a circumference, find the distance traveled, make the multiply mistake on purpose to see a wrong answer around one hundred five, check the elevator, and go the other way. Next up, lesson 34.4: R P M to Linear Velocity, and Units in Vendor Code.",
    },
]
