BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 45 &middot; Team Utilities I</div>
      <h1>A Central Constants Class</h1>
      <p class="scr-sub">One class that holds every fixed number on the robot.</p>
    </div>''',
        "speak": "A robot program is full of numbers that never change while it runs: a gear ratio, a can I D, how far an elevator can travel. If each one is typed wherever it is used, you get the magic number problem: a ten in one file and a ten point five in another, and nobody knows which gear ratio is right. This lesson shows the team's answer: one constants class that holds every such number, so you can find any of them in seconds.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>From small files to one class</span></li>
      <li><span class="num">2</span><span>Anatomy of a constants class</span></li>
      <li><span class="num">3</span><span>Units: say what the number means</span></li>
      <li><span class="num">4</span><span>Derived constants</span></li>
      <li><span class="num">5</span><span>Using the constants</span></li>
    </ul></div>''',
        "speak": 'Here is the plan. From small files to one class. The anatomy of a constants class. Units: saying what a number means. Derived constants. And how call sites use the constants.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">From Small Files to One Class</h2><ul>
      <li><span class="num">1</span><span>Lesson 25.7: a small constants class per topic, in a constants package</span></li>
      <li><span class="num">2</span><span>A big robot: one class named Constants with a nested class per mechanism</span></li>
      <li><span class="num">3</span><span>Either way is fine; mixing styles is not</span></li>
      <li><span class="num">4</span><span>This lesson teaches the single-class style; Lesson 45.4 keeps it consistent</span></li>
    </ul></div>''',
        "speak": "Lesson twenty-five point seven showed the template's small constants classes, one per topic. That works for a small robot. As the robot grows to a dozen mechanisms, many teams gather everything in one class named constants, with a nested class for each mechanism. The outer class is just a labelled shelf for the inner ones. Either way is fine. What is not fine is mixing styles, so the team picks one and every new subsystem follows it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Anatomy of a Constants Class: Part 1</div>
    <pre class="code"><code>import static org.wpilib.units.Units.*;
import org.wpilib.units.measure.Distance;

public final class Constants
{
    private Constants() {}

    // Flip to true only while tuning (Lesson 45.2)
    public static final boolean TUNING_MODE = false;

    // Every CAN ID in one place, matching the wiring sheet (Lesson 41.2).
    // Example IDs: your team's real list lives on the wiring sheet.
    public static final class CanIds
    {
        public static final int ELEVATOR_LEADER = 10;
        public static final int ELEVATOR_FOLLOWER = 11;
        public static final int PIGEON = 20;
    }

    public static final class Driver
    {
        public static final int CONTROLLER_PORT = 0;
        public static final double DEADBAND = 0.1;
    }</code></pre>''',
        "speak": "Here is the class, in two parts. It is final with a private constructor. A tuning mode flag sits at the top, false by default. Then a nested class of can I D's, one place for every ID, matching the wiring sheet, with example values for the elevator leader, follower and the pigeon. And a driver class with the controller port and the deadband.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Anatomy of a Constants Class: Part 2</div>
    <pre class="code"><code>    public static final class Elevator
    {
        // Physical facts (example values: replace with measurements from the real mechanism)
        public static final double GEAR_RATIO = 10.0;               // motor turns per drum turn
        public static final Distance DRUM_RADIUS = Meters.of(0.02);
        public static final double MIN_METERS = 0.0;
        public static final double MAX_METERS = 1.2;

        // Behavior
        public static final double TOLERANCE_METERS = 0.02;
        public static final double KP_VOLTS_PER_METER = 24.0;
        public static final double MAX_VOLTS = 12.0;

        // Derived from the numbers above, so the gear ratio is typed only once
        public static final double METERS_PER_MOTOR_ROTATION =
            2.0 * Math.PI * DRUM_RADIUS.in(Meters) / GEAR_RATIO;
    }
}</code></pre>''',
        "speak": "Then the elevator's nested class. Physical facts first: the gear ratio, the drum radius as a distance, and the minimum and maximum travel in meters. Then behavior: tolerance, the proportional gain in volts per meter, and the maximum volts. Last, a derived constant, meters per motor rotation, computed from the drum radius and the gear ratio, so the gear ratio is typed only once.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Every Part Has a Reason, Part 1</h2><ul>
      <li><span class="num">1</span><span>public final class with a private constructor: no extending it, no new Constants(); it is only a shelf</span></li>
      <li><span class="num">2</span><span>public static final on every field: one copy, never reassigned</span></li>
      <li><span class="num">3</span><span>ALL_CAPS names tell the reader at a glance that it is a fixed number</span></li>
    </ul></div>''',
        "speak": 'Every part has a reason. Public final class with a private constructor: nobody can extend it, and nobody can write new constants. It is only a shelf, never an object. Public static final on every field: static means one copy that belongs to the class, and final means the value can never be reassigned. And the capital letter names tell a reader at a glance that a number is fixed.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Every Part Has a Reason, Part 2</h2><ul>
      <li><span class="num">1</span><span>A nested class per mechanism: Constants.Elevator.MAX_METERS reads like a sentence</span></li>
      <li><span class="num">2</span><span>A climber later gets Constants.Climber beside it</span></li>
      <li><span class="num">3</span><span>CAN IDs in one nested class of their own, so a duplicate or typo is visible at a glance</span></li>
      <li><span class="num">4</span><span>That class matches the wiring sheet line by line (Lesson 41.2)</span></li>
    </ul></div>''',
        "speak": "A nested class per mechanism keeps the elevator's numbers together, and the code reads like a sentence: constants, elevator, max meters. When the team adds a climber, a climber class goes beside it. And the can I D's sit in one nested class of their own, so a duplicate or a typo is visible in one glance, and the class matches the wiring sheet line by line.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Units: Say What the Number Means</h2><ul>
      <li><span class="num">1</span><span>A bare 1.2 could be meters, feet or seconds (Chapter 34)</span></li>
      <li><span class="num">2</span><span>The unit must be impossible to miss</span></li>
      <li><span class="num">3</span><span>Two ways, and both are fine</span></li>
    </ul></div>''',
        "speak": 'A bare one point two could be meters, feet or seconds, and chapter thirty-four showed what that costs. A constant must make its unit impossible to miss. There are two ways, and both are fine.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Unit Styles</h2><ul>
      <li><span class="num">1</span><span>The unit in the name: MAX_METERS = 1.2, KP_VOLTS_PER_METER = 24.0. Use when the number goes straight into plain double math, such as the IO layer (Lesson 43.4)</span></li>
      <li><span class="num">2</span><span>A Measure type: DRUM_RADIUS = Meters.of(0.02), a Distance. Use when people may want the value in another unit</span></li>
    </ul></div>''',
        "speak": "Style one: the unit in the name, like max meters or k P volts per meter. Use it when the number goes straight into plain double math, such as the I O layer's standard units. Style two: a measure type, like a drum radius of meters of zero point oh two, a distance. Use it when the value is a physical quantity people may want in another unit.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">State It in the Unit You Measured</div>
    <pre class="code"><code>public static final Distance DRUM_RADIUS = Millimeters.of(20.0);

double radiusMeters = DRUM_RADIUS.in(Meters);   // 0.02</code></pre>''',
        "speak": 'With a measure, you can state the number in whatever unit you measured it in, and convert only where you need a double. Both lines mean the same, and the first shows what you actually measured with the calipers: twenty millimeters. The conversion is the part lesson thirty-four point two taught.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Both Styles in One Class</h2><ul>
      <li><span class="num">1</span><span>The Elevator class uses both on purpose</span></li>
      <li><span class="num">2</span><span>A measure for the drum radius</span></li>
      <li><span class="num">3</span><span>Plain doubles with unit-ending names for limits that go into double math</span></li>
      <li><span class="num">4</span><span>Never write a number whose unit is not in its name or its type</span></li>
    </ul></div>''',
        "speak": "The elevator class uses both styles on purpose: a measure for the drum radius, and plain doubles with unit-ending names for the limits that go straight into the subsystem's double math. Pick one habit per number, and never write a number whose unit is not in its name or its type.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Derived Constants: One Source</h2><ul>
      <li><span class="num">1</span><span>METERS_PER_MOTOR_ROTATION is computed from the gear ratio and the drum radius</span></li>
      <li><span class="num">2</span><span>Nobody types its value, so it can never disagree with them</span></li>
      <li><span class="num">3</span><span>Change the gearbox: edit GEAR_RATIO, and everything that depends on it is right again</span></li>
      <li><span class="num">4</span><span>With the example values it is about 0.012566, matching Lesson 43.2</span></li>
    </ul></div>''',
        "speak": 'Meters per motor rotation is computed from the gear ratio and the drum radius. Nobody types its value, so it can never disagree with them. That is the rule: a number that depends on another is derived from it, in code. If the mechanical team changes the gearbox, you edit the gear ratio and everything that depends on it is right again. With the example values it is about zero point zero one two five six six, matching lesson forty-three point two.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Using the Constants</div>
    <pre class="code"><code>if (inputs.positionMeters &gt;= Constants.Elevator.MAX_METERS &amp;&amp; volts &gt; 0.0)
{
    volts = 0.0;
}

double forward = InputUtil.shape(raw, Constants.Driver.DEADBAND, 2.0);</code></pre>''',
        "speak": "Call sites use the full name, so a reader always sees where a number comes from. If the position is at or above the elevator's maximum and the voltage is positive, set the voltage to zero. And the forward value shapes the raw stick with the driver deadband.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Small Trap: Two Things Named Elevator</h2><ul>
      <li><span class="num">1</span><span>The nested class and the subsystem are both called Elevator</span></li>
      <li><span class="num">2</span><span>Inside Elevator.java, Constants.Elevator keeps them apart, and the code compiles</span></li>
      <li><span class="num">3</span><span>Do not import static Constants.Elevator.* or import Constants.Elevator: plain Elevator becomes ambiguous</span></li>
      <li><span class="num">4</span><span>The full path keeps the code readable</span></li>
    </ul></div>''',
        "speak": 'One small trap: the nested class is called elevator, and so is the subsystem. Inside the elevator file, the name constants dot elevator has the outer name in front, so Java keeps them apart, and the code compiles. Do not add a static import of constants elevator, or an import of constants elevator, because that would make plain elevator ambiguous. The full path is what keeps the code readable.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">One Answer to: Is Tuning On?</div>
    <pre class="code"><code>public Robot()
{
    TunableNumber.setTuningMode(Constants.TUNING_MODE);

    elevator = new Elevator(new ElevatorIOSim());
}</code></pre>''',
        "speak": 'The tuning switch from lesson forty-five point two lives at the top of the class, and Robot reads it as its first act. Now, is tuning on, has exactly one answer, in one file, and a pull request that flips it to true is easy to spot in review.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 1</h2><ul>
      <li><span class="num">1</span><span>A number typed at the call site: if (position &gt; 1.2) hides what it is and where else it appears</span></li>
      <li><span class="num">2</span><span>The same number in two places: two gear ratios drift apart</span></li>
      <li><span class="num">3</span><span>No unit: ELEVATOR_HEIGHT = 1.2 could be anything</span></li>
    </ul></div>''',
        "speak": 'Pitfalls. A number typed at the call site hides what it is and where else it appears, so give it a name. The same number in two places drifts apart the first time one is edited, so define it once and derive the rest. And no unit: an elevator height of one point two could be anything. Put the unit in the name or the type.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 2</h2><ul>
      <li><span class="num">1</span><span>A constant that is not final can be changed from any file</span></li>
      <li><span class="num">2</span><span>Hardware or logic inside Constants: numbers and names only</span></li>
      <li><span class="num">3</span><span>Guessing at a value: mark it TODO: measure</span></li>
    </ul></div>''',
        "speak": 'A constant that is not final can be changed from any file at any time, so every constant is static final. Hardware or logic inside constants is wrong: it holds numbers and names, never a motor controller or an if. And guessing at a value. A number that has not been measured is a placeholder, so mark it with to do, measure, so nobody mistakes it for a fact.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>One central Constants class with a nested class per mechanism: Constants.Elevator.MAX_METERS</span></li>
      <li><span class="num">2</span><span>Final with a private constructor; public static final fields; ALL_CAPS names</span></li>
      <li><span class="num">3</span><span>The unit is obvious in the name or the type</span></li>
      <li><span class="num">4</span><span>Derive dependent numbers from base numbers</span></li>
      <li><span class="num">5</span><span>All CAN IDs in one nested class matching the wiring sheet; the tuning switch at the top</span></li>
      <li><span class="num">6</span><span>Pick one style and keep to it</span></li>
    </ul></div>''',
        "speak": "To sum up. One central constants class, with a nested class for each mechanism. Final with a private constructor, public static final fields, and capital letter names. A unit that is obvious in the name or the type. Dependent numbers derived from base numbers. All can I D's in one class that matches the wiring sheet, with the tuning switch at the top. And one style, kept consistently.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Create Constants.java next to Robot.java and paste the class</span></li>
      <li><span class="num">2</span><span>Replace the Elevator's private constants with Constants.Elevator ones</span></li>
      <li><span class="num">3</span><span>Run the simulation: the behavior is exactly the same</span></li>
      <li><span class="num">4</span><span>Change MAX_METERS to 0.3: the position now stops near 0.28</span></li>
      <li><span class="num">5</span><span>Print METERS_PER_MOTOR_ROTATION to see a derived constant</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist to try on your own laptop. Create the constants file and paste the class. Replace the elevator's private constants with the central ones, and run the simulation: the behavior should be exactly the same. Then change the maximum from one point two to zero point three, and watch the position stop near zero point two eight. One edit in one file moved the limit.",
    },
]
