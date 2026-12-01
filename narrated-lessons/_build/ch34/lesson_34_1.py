BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 34 &middot; Vendor Units &amp; Conversions</div>
      <h1>Why Units?</h1>
      <p class="scr-sub">WPILib measures carry their unit, so the compiler can catch mix-ups.</p>
    </div>''',
        "speak": "Welcome to chapter thirty-four. A robot is full of numbers that mean something physical: a wheel diameter, a motor speed, a time, an arm angle. In Java, all of them are a double, and a double has no unit. This lesson shows the bugs that follow, and then WPILib's answer: the Java units library, which attaches a unit to every number and checks it for you.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Bug a Plain double Hides</div>
    <pre class="code"><code><span class="t">double</span> wheelDiameter = <span class="n">6.0</span>;   <span class="c">// inches, from the CAD file</span>
<span class="t">double</span> travel = <span class="n">0.5</span>;          <span class="c">// meters, from the odometry</span>

<span class="t">double</span> total = wheelDiameter + travel;</code></pre>''',
        "speak": "Here is code that compiles, runs, and is wrong. A wheel diameter of six, in inches, from the C A D file. A travel of point five, in meters, from the odometry. Then the two are added. Java is happy to add them, because both are doubles.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Nothing Warns You</h2><ul>
      <li><span class="num">1</span><span>The result is 6.5 of nothing in particular</span></li>
      <li><span class="num">2</span><span>No crash and no warning</span></li>
      <li><span class="num">3</span><span>The robot drives the wrong distance</span></li>
      <li><span class="num">4</span><span>1999: the Mars Climate Orbiter was lost to a unit mix-up</span></li>
    </ul></div>''',
        "speak": "The total is six point five of nothing in particular. Nothing crashes and nothing warns you. The robot just drives the wrong distance, and someone spends an evening comparing numbers. This is a real problem. In nineteen ninety-nine, NASA lost the Mars Climate Orbiter because one team produced pound-force seconds while another expected newton seconds. A comment or a variable name helps only while everyone remembers to read it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Dimension, Unit, Measure</h2><ul>
      <li><span class="num">1</span><span>A dimension is the kind of quantity: length, time, mass</span></li>
      <li><span class="num">2</span><span>A unit is one way of writing a dimension: meters, inches, feet</span></li>
      <li><span class="num">3</span><span>A measure is an amount in a unit: 10 seconds</span></li>
    </ul></div>''',
        "speak": "The units library lets the compiler do the remembering. Instead of a bare double, you hold a measure: a number together with its unit. Keep three words apart. A dimension is the kind of quantity, like length or time. A unit is one way of writing a dimension, so meters, inches and feet are all units of length. A measure is a particular amount in a particular unit. Ten seconds has a dimension of time and a unit of seconds.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Three Imports</div>
    <pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.wpilib.units.<span class="t">Units</span>.*;
<span class="k">import</span> org.wpilib.units.measure.<span class="t">Distance</span>;
<span class="k">import</span> org.wpilib.units.measure.<span class="t">Time</span>;</code></pre>''',
        "speak": "Three imports cover almost everything. The first is a static import. It gives you the unit objects by their plain names: Meters, Inches, Seconds, Degrees, and many more. The other two name the measure classes, one per dimension. Distance, Time, Angle, Linear Velocity, Angular Velocity, Mass, Voltage, and others.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Classes Named Units</h2><ul>
      <li><span class="num">1</span><span>org.wpilib.units.Units has the unit objects</span></li>
      <li><span class="num">2</span><span>org.wpilib.math.util.Units has plain double converters</span></li>
      <li><span class="num">3</span><span>Different classes with a similar name</span></li>
      <li><span class="num">4</span><span>This chapter uses org.wpilib.units</span></li>
    </ul></div>''',
        "speak": "Watch out for a second class called Units. WPILib's math package has one too, with plain double converters, such as inches to meters. It is a different class with a similar name. This chapter uses the library in org dot wpilib dot units. When a name will not resolve, check the import line.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Creating Measures</div>
    <pre class="code"><code><span class="t">Distance</span> wheelDiameter = <span class="t">Inches</span>.<span class="me">of</span>(<span class="n">6.0</span>);
<span class="t">Distance</span> travel = <span class="t">Meters</span>.<span class="me">of</span>(<span class="n">0.5</span>);
<span class="t">Time</span> elapsed = <span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">1.6</span>);</code></pre>''',
        "speak": "Every unit has an of method that makes a measure of that dimension. Inches dot of six is a Distance, and Seconds dot of one point six is a Time. The unit and the type go together, so you cannot assign one to a variable of the other type.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Other Measures</h2><ul>
      <li><span class="num">1</span><span>Degrees.of(90.0) is an Angle</span></li>
      <li><span class="num">2</span><span>RPM.of(3000.0) is an AngularVelocity</span></li>
      <li><span class="num">3</span><span>MetersPerSecond.of(2.5) is a LinearVelocity</span></li>
    </ul></div>''',
        "speak": "Other measures work the same way. Degrees dot of ninety is an Angle. R P M dot of three thousand is an Angular Velocity. And Meters Per Second dot of two point five is a Linear Velocity.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Fix</div>
    <pre class="code"><code><span class="t">Distance</span> wheelDiameter = <span class="t">Inches</span>.<span class="me">of</span>(<span class="n">6.0</span>);
<span class="t">Distance</span> travel = <span class="t">Meters</span>.<span class="me">of</span>(<span class="n">0.5</span>);

<span class="t">Distance</span> total = wheelDiameter.<span class="me">plus</span>(travel);
<span class="t">System</span>.out.<span class="me">println</span>(total.<span class="me">toLongString</span>());</code></pre>
    <pre class="code"><code>25.68503937007874 Inch</code></pre>''',
        "speak": "The fix for the bug is now small. Both values are Distances, and plus adds them. The library converted the meters to inches before adding, so six inches plus half a meter is twenty-five point six eight five inches. The answer is a new Distance. The original two measures are unchanged.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Arithmetic Methods</h2><ul>
      <li><span class="num">1</span><span>plus and minus need the same dimension</span></li>
      <li><span class="num">2</span><span>times and div scale by a plain double</span></li>
      <li><span class="num">3</span><span>unaryMinus flips the sign</span></li>
      <li><span class="num">4</span><span>Each returns a new measure; the old one never changes</span></li>
    </ul></div>''',
        "speak": "A measure has methods for the usual operations. Each returns a new measure and never changes the old one. Plus and minus need the same dimension, distance and distance. Times and div scale a measure by a plain double. And unary minus flips the sign.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Comparing Across Units</div>
    <pre class="code"><code><span class="t">Distance</span> robotWidth = <span class="t">Inches</span>.<span class="me">of</span>(<span class="n">28.0</span>).<span class="me">plus</span>(<span class="t">Inches</span>.<span class="me">of</span>(<span class="n">3.25</span>).<span class="me">times</span>(<span class="n">2</span>));
<span class="t">Distance</span> doorway = <span class="t">Meters</span>.<span class="me">of</span>(<span class="n">0.9</span>);

<span class="t">System</span>.out.<span class="me">println</span>(robotWidth.<span class="me">toLongString</span>());
<span class="t">System</span>.out.<span class="me">println</span>(robotWidth.<span class="me">lt</span>(doorway));</code></pre>
    <pre class="code"><code>34.5 Inch
true</code></pre>''',
        "speak": "Comparisons work across units too, because the library converts first. The robot is thirty-four and a half inches wide with its bumpers. The doorway is point nine meters, about thirty-five point four inches. So l t, short for less than, is true. The others are g t, l t e, and g t e.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Near, Not Equal</div>
    <pre class="code"><code><span class="t">boolean</span> sameLength = <span class="t">Meters</span>.<span class="me">of</span>(<span class="n">1.0</span>).<span class="me">isNear</span>(<span class="t">Inches</span>.<span class="me">of</span>(<span class="n">39.3701</span>), <span class="t">Millimeters</span>.<span class="me">of</span>(<span class="n">1.0</span>));</code></pre>''',
        "speak": "Two measures should rarely be tested for exact equality, because converting between units leaves tiny rounding errors. Use is near instead. It takes the other measure and a tolerance. Here, one meter is near thirty-nine point three seven zero one inches, within one millimeter.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Compiler Catches Mix-Ups</div>
    <pre class="code"><code><span class="t">Distance</span> d = <span class="t">Meters</span>.<span class="me">of</span>(<span class="n">1.0</span>);
<span class="t">Time</span> t = <span class="t">Seconds</span>.<span class="me">of</span>(<span class="n">1.0</span>);

<span class="t">Distance</span> bad = d.<span class="me">plus</span>(t);</code></pre>
    <pre class="code"><code>error: method plus in record Distance cannot be applied to given types;
  required: Measure&lt;? extends DistanceUnit&gt;
  found:    Time</code></pre>''',
        "speak": "The biggest win is what you can no longer write. Adding a distance to a time is rejected before the robot ever runs. The error says method plus cannot be applied to given types, found Time. These are the mistakes that used to be silent bugs. Now they are red underlines in V S Code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Dividing Gives the Right Type</h2><ul>
      <li><span class="num">1</span><span>d.in(Seconds) does not compile for a Distance</span></li>
      <li><span class="num">2</span><span>Distance divided by Time is a LinearVelocity</span></li>
      <li><span class="num">3</span><span>It cannot be stored in a Distance</span></li>
    </ul></div>''',
        "speak": "Asking a distance for its value in seconds is the same kind of error. Division and multiplication try to give the result the right type for you. A distance divided by a time is a Linear Velocity, and the library will not let you store it in a Distance.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Printing a Measure</h2><ul>
      <li><span class="num">1</span><span>toLongString: the unit name and a plain number</span></li>
      <li><span class="num">2</span><span>toShortString: the symbol and scientific notation</span></li>
      <li><span class="num">3</span><span>println(measure) works but prints a long record</span></li>
    </ul></div>''',
        "speak": "To show a measure on a dashboard or in a log, use the formatting methods. To long string gives the unit's name and a plain number, such as twenty-five point six eight five Inch. To short string gives the symbol and scientific notation. A plain println also works in twenty twenty-seven, but prints a long record-style text, so reach for to long string when you want something readable.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Changed for 2027</h2><ul>
      <li><span class="num">1</span><span>Older measures were mutable</span></li>
      <li><span class="num">2</span><span>Mutable measures were removed for 2027</span></li>
      <li><span class="num">3</span><span>SystemCore has more memory and a better garbage collector</span></li>
      <li><span class="num">4</span><span>Every operation returns a new unchanging value</span></li>
    </ul></div>''',
        "speak": "One change for twenty twenty-seven. Earlier versions had mutable measures, objects you could change in place to avoid creating garbage. They were removed, because SystemCore has much more memory and a better garbage collector. A measure is now a plain unchanging value, and every operation returns a new one. You can write plus and times freely.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Putting the unit in a comment instead of the type.</li>
      <li><span class="check">!</span>Reading the wrong Units class.</li>
      <li><span class="check">!</span>Comparing with double equals.</li>
      <li><span class="check">!</span>Ignoring the result: measures never change.</li>
      <li><span class="check">!</span>Forgetting the static import.</li>
      <li><span class="check">!</span>Believing the library fixes bad numbers.</li>
    </ul></div>''',
        "speak": "Six pitfalls. Putting the unit in a comment instead of the type. A comment is a promise the compiler never checks. Reading the wrong Units class. Comparing with double equals, when you should use l t, g t or is near. Ignoring the result, since measures never change. Forgetting the static import. And believing the library fixes bad numbers. It stops you mixing units, but it cannot know you typed six where the C A D file said four.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>A double has no unit, so mixing meters and inches compiles silently.</li>
      <li><span class="check">&#10003;</span>The units library holds a number and its unit together in a measure.</li>
      <li><span class="check">&#10003;</span>Unit.of(number) creates one; the static import gives the unit names.</li>
      <li><span class="check">&#10003;</span>plus and minus convert for you; mixed dimensions will not compile.</li>
      <li><span class="check">&#10003;</span>Compare with lt, gt and isNear; print with toLongString.</li>
    </ul></div>''',
        "speak": "To recap. A double has no unit, so adding meters to inches compiles and gives a wrong answer without any warning. The units library holds a number and its unit together in a measure. Create one with Unit dot of number. Plus and minus convert units for you, and the compiler rejects mixing dimensions. Compare with l t, g t and is near, print with to long string, and remember every operation returns a new measure.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Create UnitsPlay.java next to Main.java</span></li>
      <li><span class="num">2</span><span>Print total.toLongString() and toShortString()</span></li>
      <li><span class="num">3</span><span>Compare Inches.of(28.0) with Meters.of(0.9)</span></li>
      <li><span class="num">4</span><span>Try a Distance plus a Time and read the error</span></li>
      <li><span class="num">5</span><span>Check Meters.of(1.0).isNear(...) is true</span></li>
    </ul></div>''',
        "speak": "The lesson page has a checklist to try on your own laptop. You create a scratch file called Units Play, and use it for the whole chapter. You print a total in two formats, compare an inch measure with a meter measure, trigger the Distance plus Time error, and check is near. Each step says what you should see. Next up, lesson 34.2: Converting Units.",
    },
]
