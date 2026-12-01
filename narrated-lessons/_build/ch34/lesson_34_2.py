BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 34 &middot; Vendor Units &amp; Conversions</div>
      <h1>Converting Units</h1>
      <p class="scr-sub">Into a measure with of, out of a measure with in.</p>
    </div>''',
        "speak": "Lesson 34.1 kept every number inside a measure, so the compiler could check it. But the robot's world is not only measures. A dashboard wants a plain number, a P I D controller takes doubles, and a vendor motor controller reports raw numbers. Somewhere a measure has to turn into a double and back. This lesson covers how, and what happens when several dimensions combine.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">of and in</h2><ul>
      <li><span class="num">1</span><span>Unit.of(number) puts a plain number in a measure</span></li>
      <li><span class="num">2</span><span>measure.in(Unit) takes the number out, in the unit you ask for</span></li>
      <li><span class="num">3</span><span>in(Meters) means: give me this measure as meters</span></li>
      <li><span class="num">4</span><span>Asking a Distance for in(Seconds) does not compile</span></li>
    </ul></div>''',
        "speak": "Two methods do almost all the conversion, and they are mirror images. Unit dot of number puts a plain number into a measure. Inches dot of six means, this number is inches. And measure dot in, with a unit, takes the number out, in the unit you ask for. The type system guards it. Asking a distance for seconds or degrees does not compile, because a length cannot be turned into a time or an angle.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Out of a Measure</div>
    <pre class="code"><code><span class="t">Distance</span> wheelDiameter = <span class="t">Inches</span>.<span class="me">of</span>(<span class="n">6.0</span>);

<span class="t">double</span> inMeters = wheelDiameter.<span class="me">in</span>(<span class="t">Meters</span>);
<span class="t">double</span> inInches = wheelDiameter.<span class="me">in</span>(<span class="t">Inches</span>);</code></pre>
    <pre class="code"><code>0.15239999999999998
5.999999999999999</code></pre>''',
        "speak": "The first number is the diameter in meters. The second is the same measure asked for in inches, and it is not exactly six. The library stores every measure in a base unit, meters for distance, and converts on the way out, which leaves a rounding error in the last digit. This is another reason to compare with is near and not double equals.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Convert Only at the Edge</h2><ul>
      <li><span class="num">1</span><span>in() gives a bare double, with no unit</span></li>
      <li><span class="num">2</span><span>Convert only when you must</span></li>
      <li><span class="num">3</span><span>The edge: where code talks to something that does not understand measures</span></li>
      <li><span class="num">4</span><span>Everywhere else, keep the measure</span></li>
    </ul></div>''',
        "speak": "The moment you call in, you get a bare double, and the unit is back in your head, where it can be wrong again. The WPILib guide gives a rule: convert only when you must, at the edge where your code talks to something that does not understand measures. Everywhere else, keep the measure.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Converting for a Math Class</div>
    <pre class="code"><code><span class="t">Rotation2d</span> heading = <span class="t">Rotation2d</span>.<span class="me">fromRadians</span>(<span class="t">Degrees</span>.<span class="me">of</span>(<span class="n">90.0</span>).<span class="me">in</span>(<span class="t">Radians</span>));</code></pre>''',
        "speak": "A good place to convert is a call into WPILib's math classes, which use S I units: meters, radians, seconds. Degrees dot of ninety, in Radians, is one point five seven oh eight. So the heading is ninety degrees.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Geometry Takes Measures</div>
    <pre class="code"><code><span class="t">Rotation2d</span> turn = <span class="k">new</span> <span class="t">Rotation2d</span>(<span class="t">Rotations</span>.<span class="me">of</span>(<span class="n">0.25</span>));
<span class="t">Translation2d</span> spot = <span class="k">new</span> <span class="t">Translation2d</span>(<span class="t">Inches</span>.<span class="me">of</span>(<span class="n">40.0</span>), <span class="t">Meters</span>.<span class="me">of</span>(<span class="n">2.0</span>));</code></pre>''',
        "speak": "In twenty twenty-seven the geometry classes can also take measures directly, which avoids the conversion. The Rotation two D constructor taking an Angle, and the Translation two D constructor taking two Distances, convert for you. A quarter rotation is ninety degrees. Prefer these when they exist.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Do Not Read magnitude to Convert</h2><ul>
      <li><span class="num">1</span><span>magnitude() is the number in the unit it was made in</span></li>
      <li><span class="num">2</span><span>baseUnitMagnitude() is the number in the base unit</span></li>
      <li><span class="num">3</span><span>Which unit a sum is in depends on how it was built</span></li>
    </ul></div>''',
        "speak": "A measure remembers the unit you made it in. Magnitude returns the number in that unit, and base unit magnitude returns it in the base unit. The same distance reads two different numbers depending on which method you call.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Two Methods, Two Numbers</div>
    <pre class="code"><code><span class="t">Distance</span> total = <span class="t">Inches</span>.<span class="me">of</span>(<span class="n">6.0</span>).<span class="me">plus</span>(<span class="t">Meters</span>.<span class="me">of</span>(<span class="n">0.5</span>));
<span class="t">System</span>.out.<span class="me">println</span>(total.<span class="me">magnitude</span>());
<span class="t">System</span>.out.<span class="me">println</span>(total.<span class="me">baseUnitMagnitude</span>());</code></pre>
    <pre class="code"><code>25.68503937007874
0.6524</code></pre>''',
        "speak": "Six inches plus half a meter reads twenty-five point six eight five from magnitude, and point six five two four from base unit magnitude. A sum keeps the unit of the measure you called plus on. So ten inches plus two meters is in inches, and two meters plus ten inches is in meters. If you want a number in a specific unit, always say which one with in.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Combining Dimensions</div>
    <pre class="code"><code><span class="t">Distance</span> run = <span class="t">Meters</span>.<span class="me">of</span>(<span class="n">4.0</span>);
<span class="t">Time</span> elapsed = <span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">1.6</span>);

<span class="t">LinearVelocity</span> speed = run.<span class="me">div</span>(elapsed);
<span class="t">System</span>.out.<span class="me">println</span>(speed.<span class="me">toLongString</span>());
<span class="t">System</span>.out.<span class="me">println</span>(speed.<span class="me">in</span>(<span class="t">FeetPerSecond</span>));
<span class="t">System</span>.out.<span class="me">println</span>(speed.<span class="me">times</span>(<span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">3.0</span>)).<span class="me">toLongString</span>());</code></pre>
    <pre class="code"><code>2.5 Meter per Second
8.202099737532809
7.5 Meter</code></pre>''',
        "speak": "Dividing and multiplying measures of different dimensions gives a new dimension, and the library picks the matching type. Four meters over one point six seconds is a Linear Velocity of two point five meters per second, or about eight point two feet per second. And a velocity times three seconds is a Distance again, seven point five meters.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Same for Angles</h2><ul>
      <li><span class="num">1</span><span>Angle divided by Time is an AngularVelocity</span></li>
      <li><span class="num">2</span><span>A calculation result comes back in the base unit</span></li>
      <li><span class="num">3</span><span>The base unit for angles is radians</span></li>
    </ul></div>''',
        "speak": "The same works for angles. An Angle divided by a Time is an Angular Velocity. But a result of a calculation like this comes back in the base unit of its dimension, which for angles is radians. The next example surprises most people.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Radians Surprise</div>
    <pre class="code"><code><span class="t">AngularVelocity</span> spin = <span class="t">Rotations</span>.<span class="me">of</span>(<span class="n">10.0</span>).<span class="me">div</span>(<span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">2.0</span>));
<span class="t">System</span>.out.<span class="me">println</span>(spin.<span class="me">toLongString</span>());
<span class="t">System</span>.out.<span class="me">println</span>(spin.<span class="me">in</span>(<span class="t">RotationsPerSecond</span>));</code></pre>
    <pre class="code"><code>31.41592653589793 Radian per Second
5.0</code></pre>''',
        "speak": "Ten rotations in two seconds is five rotations per second, and the measure holds exactly that. But it prints in radians per second, thirty-one point four one six. Nothing is wrong. It is the same quantity in a different unit, and in Rotations Per Second turns it into the number you wanted. Ask for the unit you mean.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Units You Will Meet</h2><ul>
      <li><span class="num">1</span><span>Distance: Meters, Centimeters, Millimeters, Inches, Feet</span></li>
      <li><span class="num">2</span><span>Time: Seconds, Milliseconds, Minutes</span></li>
      <li><span class="num">3</span><span>Angle: Radians, Degrees, Rotations</span></li>
      <li><span class="num">4</span><span>Linear velocity: MetersPerSecond, FeetPerSecond, InchesPerSecond</span></li>
      <li><span class="num">5</span><span>Angular velocity: RotationsPerSecond, RPM, RadiansPerSecond</span></li>
    </ul></div>''',
        "speak": "These unit names cover most robot work, and all of them have of and work with in. Meters, Inches and Feet for distance. Seconds and Milliseconds for time. Radians, Degrees and Rotations for angle. Meters Per Second and Feet Per Second for linear velocity. And Rotations Per Second, R P M and Radians Per Second for angular velocity. Converting between R P M and radians per second is a one-liner. Three thousand R P M is three hundred fourteen radians per second.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Older Way: double Helpers</div>
    <pre class="code"><code><span class="t">double</span> meters = org.wpilib.math.util.<span class="t">Units</span>.<span class="me">inchesToMeters</span>(<span class="n">4.0</span>);</code></pre>''',
        "speak": "Before the units library, WPILib gave teams a class of static double converters, and you will still see it in older code. Inches to meters of four is point one zero one six. It is correct, but the number it returns has no unit again. Use the library for new code, and know the helpers when you read older code.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Converting too early.</li>
      <li><span class="check">!</span>Converting to the wrong unit.</li>
      <li><span class="check">!</span>Reading magnitude() for a conversion.</li>
      <li><span class="check">!</span>Being surprised by radians.</li>
      <li><span class="check">!</span>Expecting exact conversions.</li>
      <li><span class="check">!</span>Confusing the two Units classes.</li>
    </ul></div>''',
        "speak": "Six pitfalls. Converting too early, which throws away the protection. Converting to the wrong unit. Inches passed to an API that expects meters compiles fine, so name the unit in the variable. Reading magnitude for a conversion. Being surprised by radians. Expecting exact conversions, when you should round for display and compare with is near. And confusing the two Units classes.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Unit.of builds a measure; measure.in returns the number in a unit you ask for.</li>
      <li><span class="check">&#10003;</span>Convert only at the edge, where a method needs a double.</li>
      <li><span class="check">&#10003;</span>Geometry classes accept measures in 2027.</li>
      <li><span class="check">&#10003;</span>Distance over time is a LinearVelocity; velocity times time is a Distance.</li>
      <li><span class="check">&#10003;</span>Ask in(...) for the unit you mean, never magnitude().</li>
    </ul></div>''',
        "speak": "To recap. Unit dot of builds a measure, and measure dot in returns the plain number in the unit you ask for. Convert only at the edge, where a method needs a double, and keep measures everywhere else. Geometry classes accept measures in twenty twenty-seven, so you often need no conversion. Distance over time is a Linear Velocity, and velocity times time is a Distance. And always ask in for the unit you mean, never magnitude.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Print Inches.of(6.0).in(Meters) and in(Inches)</span></li>
      <li><span class="num">2</span><span>Print magnitude() and baseUnitMagnitude() of a sum</span></li>
      <li><span class="num">3</span><span>Divide 4 meters by 1.6 seconds, print FeetPerSecond</span></li>
      <li><span class="num">4</span><span>Divide 10 rotations by 2 seconds, see radians</span></li>
      <li><span class="num">5</span><span>Print RPM.of(3000.0).in(RadiansPerSecond)</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. In the same scratch file, you print conversions both ways and see the rounding error, compare magnitude with base unit magnitude, divide a distance by a time, meet the radians surprise, convert R P M, and build a Rotation two D from an Angle. Next up, lesson 34.3: Motor Rotations to Mechanism Distance.",
    },
]
