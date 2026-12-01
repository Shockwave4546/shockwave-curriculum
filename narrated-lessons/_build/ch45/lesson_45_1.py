BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 45 &middot; Team Utilities I</div>
      <h1>Why Team Utilities?</h1>
      <p class="scr-sub">Where shared helpers live, and what belongs there.</p>
    </div>''',
        "speak": 'Every robot team ends up writing the same small helpers: a joystick deadband, a close enough comparison, a number you can change from the dashboard. Without a plan, each student writes a private copy, and the copies slowly disagree. This lesson is about where such code lives, so it is written once, reviewed once and fixed once. Lessons forty-five point two to forty-five point four then build two real examples.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The same helper, three copies</span></li>
      <li><span class="num">2</span><span>What a util package is</span></li>
      <li><span class="num">3</span><span>What belongs in util, and what does not</span></li>
      <li><span class="num">4</span><span>Two rules: one-way dependencies, WPILib first</span></li>
      <li><span class="num">5</span><span>Growing the package responsibly</span></li>
    </ul></div>''',
        "speak": 'Here is the plan. The problem of the same helper in three copies. What a util package is. What belongs in it, and what does not. Two rules that sit behind that decision. And how to grow the package without turning it into a junk drawer.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Same Helper, Three Copies</div>
    <pre class="code"><code>// In ArcadeDriveCommand
double forward = Math.abs(raw) &lt; 0.1 ? 0.0 : raw;

// In TurretAimCommand
double spin = Math.abs(raw) &lt; 0.08 ? 0.0 : raw;

// In ElevatorManualCommand
double lift = Math.abs(raw) &gt; 0.1 ? raw : 0.0;</code></pre>''',
        "speak": "Picture the drive code before the season starts. Three commands read the driver's joystick, and each has its own version of ignoring small values. Arcade drive uses a threshold of zero point one. Turret aim uses zero point oh eight. Elevator manual flips the comparison around. All three look right, and none is quite the same.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Three Copies Hurt</h2><ul>
      <li><span class="num">1</span><span>One threshold is 0.08, the others 0.1</span></li>
      <li><span class="num">2</span><span>The third copy has a bug waiting: what happens when raw is exactly 0.1?</span></li>
      <li><span class="num">3</span><span>When the stick feels dead around the middle, someone must find and fix three copies</span></li>
      <li><span class="num">4</span><span>Nothing guarantees they find all of them</span></li>
    </ul></div>''',
        "speak": 'One threshold differs from the others. The third copy has a bug waiting in it: what does it do when the raw value is exactly zero point one? And when the drive team says the stick feels dead around the middle, someone has to find and fix three copies, with no guarantee they find them all. This is the problem a shared helper solves.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a util Package Is</h2><ul>
      <li><span class="num">1</span><span>A place for small, general-purpose helpers that many parts of the robot can call</span></li>
      <li><span class="num">2</span><span>By convention a package named util, next to constants and mechanisms</span></li>
      <li><span class="num">3</span><span>Only static methods, no state</span></li>
      <li><span class="num">4</span><span>Declared final with a private constructor: nobody can create one or extend it by mistake</span></li>
    </ul></div>''',
        "speak": 'A utility class, or util class, is a place for small general helpers that many parts of the robot can call. By convention they live in a package named util, next to the constants and mechanisms packages from lesson twenty-five point seven. A typical util class has only static methods and no state. It is final with a private constructor, so nobody can create an object of it or extend it by mistake.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Package Layout</div>
    <pre class="code"><code>Robot.java
constants/    small constants classes, or one central Constants (Lesson 45.3)
mechanisms/   one file per mechanism
util/         shared helpers</code></pre>''',
        "speak": 'Here is the layout. Robot dot java at the top. Constants holds small constants classes, or one central constants class, which lesson forty-five point three covers. Mechanisms has one file per mechanism. And util holds the shared helpers.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Utility Class: InputUtil</div>
    <pre class="code"><code>import org.wpilib.math.util.MathUtil;

public final class InputUtil
{
    private InputUtil() {}

    // Removes the dead zone, then curves the response. Keeps the sign of the input.
    public static double shape(double input, double deadband, double exponent)
    {
        return MathUtil.copyDirectionPow(MathUtil.applyDeadband(input, deadband), exponent);
    }
}</code></pre>''',
        "speak": "Here is a real one. Input util has a private constructor and one static method, shape. It removes the dead zone with W P I lib's apply deadband, then curves the response with copy direction pow, and it keeps the sign of the input. The helper is two lines long. What matters is that there is exactly one of it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Helper, Same Answer Everywhere</h2><ul>
      <li><span class="num">1</span><span>The three commands each call InputUtil.shape(raw, 0.1, 2.0)</span></li>
      <li><span class="num">2</span><span>Deadband 0.1, exponent 2: an input of 0.05 gives 0.0</span></li>
      <li><span class="num">3</span><span>An input of 0.55 gives 0.25</span></li>
      <li><span class="num">4</span><span>An input of -1.0 gives -1.0</span></li>
    </ul></div>''',
        "speak": 'Now the three commands each call input util shape with the stick value, a deadband of zero point one and an exponent of two, and they agree by construction. An input of zero point oh five gives zero. An input of zero point five five gives zero point two five. And minus one gives minus one.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Belongs in util: Five Tests</h2><ul>
      <li><span class="num">1</span><span>Who uses it? Two or more subsystems or commands, or clearly will. Only one class: keep it private there</span></li>
      <li><span class="num">2</span><span>What does it know? Numbers, text, time, WPILib types. Not a particular mechanism, motor controller or sensor</span></li>
      <li><span class="num">3</span><span>Does it need the robot? No, it runs on a laptop with plain Java</span></li>
      <li><span class="num">4</span><span>Does WPILib already have it? No. If yes, use WPILib's version</span></li>
      <li><span class="num">5</span><span>Can you test it alone? Yes, with a few asserts (Chapter 32)</span></li>
    </ul></div>''',
        "speak": 'A helper earns a place in util when it passes five tests. Who uses it? Two or more classes, not just one. What does it know? Only numbers, text, time and W P I lib types, never a particular mechanism or sensor. Does it need the robot? It must run on a laptop with plain Java. Does W P I lib already have it? If so, use that. And can you test it alone?',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Rule One: Dependencies Point One Way</h2><ul>
      <li><span class="num">1</span><span>Subsystems and commands may call utilities</span></li>
      <li><span class="num">2</span><span>A utility must never call a subsystem, read a robot-specific constant or import a vendor library</span></li>
      <li><span class="num">3</span><span>If InputUtil needed Elevator to work, it would be part of the elevator wearing a disguise</span></li>
    </ul></div>''',
        "speak": 'The first rule behind the tests: dependencies point one way. Subsystems and commands may call utilities. A utility must never call a subsystem, read a robot-specific constant or import a vendor library. If input util needed the elevator to work, it would be a part of the elevator wearing a disguise, and it could no longer be shared or tested alone.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Rule Two: Check WPILib First</h2><ul>
      <li><span class="num">1</span><span>InputUtil is built from MathUtil.applyDeadband and MathUtil.copyDirectionPow</span></li>
      <li><span class="num">2</span><span>MathUtil.isNear(expected, actual, tolerance) for close enough</span></li>
      <li><span class="num">3</span><span>MathUtil.inputModulus and angleModulus for wrap-around, MathUtil.lerp</span></li>
      <li><span class="num">4</span><span>Java 21 and newer has Math.clamp(value, min, max)</span></li>
      <li><span class="num">5</span><span>A helper that combines library calls into the team's standard way is a good one</span></li>
    </ul></div>''',
        "speak": "The second rule: check W P I lib first. Input util is built from two of its methods. The same class has is near for close enough comparisons of doubles, input modulus and angle modulus for wrap-around, and lerp. Java has math clamp. A team helper that copies one of these only adds a second version to keep in sync. A helper that combines library calls into the team's standard way, like shape, is a good one.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Growing the Package: Habits</h2><ul>
      <li><span class="num">1</span><span>Promote on the second use, not the first</span></li>
      <li><span class="num">2</span><span>Name it for what it does: InputUtil.shape, not Helper.fix</span></li>
      <li><span class="num">3</span><span>One class per topic: input shaping, tunables, geometry</span></li>
    </ul></div>''',
        "speak": 'A util package full of half-finished helpers becomes a junk drawer nobody trusts. A few habits keep it useful. Promote on the second use, not the first: write the helper privately, and when a second class needs it, move it to util. Name it for what it does, so shape beats fix. And keep one class per topic: input shaping, tunables, geometry.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Growing the Package: Habits, Continued</h2><ul>
      <li><span class="num">1</span><span>One comment line saying what it does, including units</span></li>
      <li><span class="num">2</span><span>Go through the normal pull request (Lesson 29.4)</span></li>
      <li><span class="num">3</span><span>Add a test when you can (Lesson 32.3): InputUtil.shape(0.05, 0.1, 2.0) should stay 0.0</span></li>
    </ul></div>''',
        "speak": 'Say what it does in one comment line, including units, so the next student does not have to read the body to know whether an angle is degrees or radians. Go through the normal pull request, because a change to a util class is bigger than it looks. And add a test when you can. A pure helper is the easiest code on the robot to test.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Writing a helper before you have two users</span></li>
      <li><span class="num">2</span><span>Copying a WPILib method into util</span></li>
      <li><span class="num">3</span><span>A util class that reaches into the robot</span></li>
    </ul></div>''',
        "speak": "Three pitfalls. Writing a helper before you have two users: a speculative helper is often the wrong shape, so start private. Copying a W P I lib method into util: your copy will not get the library's fixes. And a util class that reaches into the robot: once it imports a subsystem or a vendor class, it cannot run on a laptop. Pass the numbers in as parameters instead.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Continued</h2><ul>
      <li><span class="num">1</span><span>One giant Utils class with thirty unrelated methods</span></li>
      <li><span class="num">2</span><span>Changing a shared helper without telling anyone</span></li>
    </ul></div>''',
        "speak": 'Two more. One giant class named utils with thirty unrelated methods is hard to search and to review, so group helpers by topic. And changing a shared helper without telling anyone: everything that calls it changes too. Review it in a pull request, and test it.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A team utility package holds small shared helpers: one fix instead of three copies</span></li>
      <li><span class="num">2</span><span>It belongs in util if two or more classes use it, it needs no hardware, and WPILib lacks it</span></li>
      <li><span class="num">3</span><span>Dependencies point one way; check WPILib before writing a helper</span></li>
      <li><span class="num">4</span><span>Promote on the second use, name it for what it does, review it and test it</span></li>
    </ul></div>''',
        "speak": 'To sum up. A util package holds small shared helpers, so a change happens in one place instead of three. A helper belongs there if two or more classes use it, it knows only numbers and W P I lib types, it needs no hardware and the library does not already have it. Dependencies point one way. Promote on the second use, review it in a pull request, and test it.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It: Print the Shaped Inputs</div>
    <pre class="code"><code>double[] inputs = {0.05, 0.55, -1.0, 1.0, -0.3};
for (double input : inputs)
{
    System.out.printf("%.2f -&gt; %.3f%n", input, InputUtil.shape(input, 0.1, 2.0));
}</code></pre>''',
        "speak": 'Now try it yourself. The lesson page has a checklist to try on your own laptop. Create a util folder and an input util file, paste the class, then add this loop to the robot constructor and run the simulation. You should see five lines of shaped values. Then change the deadband to zero point three and run again, and watch one edit change every caller.',
    },
]
