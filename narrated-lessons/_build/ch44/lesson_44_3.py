BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 44 &middot; Subsystems II: Advanced</div>
      <h1>Tunable Gains</h1>
      <p class="scr-sub">Changing gains without redeploying, safely, and turning tuning off for matches.</p>
    </div>''',
        "speak": "Lesson forty-four point one gave the elevator two gains as constants. To change one, you edit, build, deploy and wait. Finding good gains takes dozens of tries, and the deploy step is most of the time. Tunables let a dashboard change a number while the robot runs. This lesson wires the elevator's gains to tunables, applies a change only when there is one, protects the elevator from bad values, and turns it all off for matches.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Text Only, and Why It Is Still Testable</h2><ul>
      <li><span class="num">1</span><span>The Tunables classes (org.wpilib.tunable) use NetworkTables native libraries</span></li>
      <li><span class="num">2</span><span>So they are text only in this course: the code checker cannot run them</span></li>
      <li><span class="num">3</span><span>The elevator is written so nothing in it needs them, which also makes it testable</span></li>
    </ul></div>''',
        "speak": "The tunables classes use network tables' native libraries, so they are text only in this course. The code checker cannot run them. The elevator is written so that nothing in it needs them, which is also what makes it testable. The exercise at the end runs the logic with plain Java.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Keep the tunable out of the subsystem</span></li>
      <li><span class="num">2</span><span>Apply a change only when it changes</span></li>
      <li><span class="num">3</span><span>Apply it safely</span></li>
      <li><span class="num">4</span><span>Tuning mode for matches, and a bench shortcut</span></li>
    </ul></div>''',
        "speak": "Here is the plan. Keep the tunable out of the subsystem. Apply a change only when it changes. Apply it safely. And turn tuning off for matches, plus a bench shortcut.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Tempting Version</div>
    <pre class="code"><code>private final TunableDouble kP = Tunables.addDouble("Elevator/kP", 24.0);</code></pre>''',
        "speak": "The tempting version creates the tunable inside the elevator. It works, but then the elevator cannot be created without W P I lib's network tables machinery, so a test cannot build it, and the constants live in two places.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Gains as DoubleSuppliers</div>
    <pre class="code"><code>public Elevator(ElevatorIO io, DoubleSupplier kP, DoubleSupplier kG)
{
    this.io = io;
    this.kP = kP;
    this.kG = kG;
    // ...the side job and the default command, as in Lesson 44.2
}</code></pre>''',
        "speak": "Instead, the subsystem asks for its gains as double suppliers. This works because a tunable double is a double supplier: it implements that interface. So the code that builds the robot can pass a real tunable, and a test can pass a lambda or a variable it controls. It is the same idea as the I O layer: the subsystem depends on a small interface, not on the thing behind it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Applying a Change, Only When It Changes</div>
    <pre class="code"><code>private double appliedKp = Double.NaN;
private double appliedKg = Double.NaN;

// Apply a gain only when it has changed and is valid
private void applyGains()
{
    double newKp = kP.getAsDouble();
    if (newKp != appliedKp &amp;&amp; newKp &gt;= 0.0)
    {
        feedback.setP(newKp);
        appliedKp = newKp;
    }

    double newKg = kG.getAsDouble();
    if (newKg != appliedKg &amp;&amp; newKg &gt;= 0.0)
    {
        feedforward.setKg(newKg);
        appliedKg = newKg;
    }
}</code></pre>''',
        "speak": "The subsystem remembers what it last applied and acts only when the supplier gives something different, and valid. A new K P goes into the controller with set P. A new K G goes into the feedforward with set K G. Applied K P and applied K G start as not a number, so the very first comparison counts as a change, and the starting value is applied once.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Apply at the Top of runControl</div>
    <pre class="code"><code>private void runControl()
{
    applyGains();
    double feedbackVolts = feedback.calculate(inputs.positionMeters, goalMeters);
    double feedforwardVolts = feedforward.calculate(0.0);
    send(feedbackVolts + feedforwardVolts, true);
}</code></pre>''',
        "speak": "Run control calls apply gains first, then does the same feedback, feedforward and send as before.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Not Set the Gain Every Loop?</h2><ul>
      <li><span class="num">1</span><span>A vendor controller is different: its gain is a configuration message over CAN, wasteful fifty times a second (Lessons 41.2 and 42.3)</span></li>
      <li><span class="num">2</span><span>You can see changes: one if is the natural place to print "kP is now 30"</span></li>
      <li><span class="num">3</span><span>Never rebuild the controller: a new PIDController forgets the error and integral history. Use the setters, documented for online tuning</span></li>
    </ul></div>''',
        "speak": "Why not just set the gain every loop? For a P I D controller it would do no harm, but the habit is wrong. A vendor controller's gain is a configuration message over the C A N bus, wasteful fifty times a second. One if is a natural place to see changes. And never rebuild the controller to change a gain: a new one forgets its remembered error and integral. Use the setters, which are documented for online tuning.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Applying a Change Safely</h2><ul>
      <li><span class="num">1</span><span>A negative gain: in WPILib 2027 the setter setP does not check, only the constructor does. A negative kP is positive feedback and pushes the elevator away from its goal</span></li>
      <li><span class="num">2</span><span>NaN: not greater than or equal to 0, and never equal to anything, so the &gt;= 0.0 check rejects it; != alone would be true on every loop</span></li>
      <li><span class="num">3</span><span>A huge value: not rejected, because the private voltage method still limits what reaches the motor to 12 V</span></li>
    </ul></div>''',
        "speak": "A person types these numbers on a dashboard, sometimes with a slip of the finger. A negative gain: in W P I lib twenty twenty-seven the setter does not check, so a negative K P is positive feedback, and pushes the elevator away from its goal. Not a number: it fails the greater-or-equal-zero test, and not-equal alone would be true on every loop. A huge value: the private voltage method still caps what reaches the motor at twelve volts.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Keep the Last Good Gain</h2><ul>
      <li><span class="num">1</span><span>When a value is rejected, the subsystem keeps using the last good gain</span></li>
      <li><span class="num">2</span><span>A rejected value costs nothing; a typo cannot break a mechanism</span></li>
    </ul></div>''',
        "speak": "When a value is rejected, the subsystem simply keeps using the last good gain. A rejected value costs nothing, and a typo cannot break a mechanism.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">When a Dashboard Change Arrives</h2><ul>
      <li><span class="num">1</span><span>WPILib applies dashboard changes once per loop, after robotPeriodic (TunableRegistry.update)</span></li>
      <li><span class="num">2</span><span>A change is visible to get() on the next loop, and runControl picks it up there</span></li>
      <li><span class="num">3</span><span>Run with kP changed from 24 to 48 at 1.0 s: 0.302 m at 0.5 s, 0.446 m at 1.0 s, 0.499 m at 1.5 s, 0.500 m at 2.0 s</span></li>
      <li><span class="num">4</span><span>With the original gain it was 0.485 m at 1.5 s; which values are good is chapter 53</span></li>
    </ul></div>''',
        "speak": "W P I lib applies the dashboard's changes once per loop, after robot periodic. So a change is visible on the next loop, and run control picks it up there. In a run with K P changed from twenty-four to forty-eight at one second, the position was point four nine nine at one and a half seconds, against point four eight five with the original gain. Which values are good is chapter fifty-three.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Turning Tuning Off for Matches</h2><ul>
      <li><span class="num">1</span><span>A tunable is an ordinary NetworkTables topic: any program connected to the robot can change it (Lesson 36.3)</span></li>
      <li><span class="num">2</span><span>During a match you do not want that, and a tuned value does not survive a restart anyway</span></li>
      <li><span class="num">3</span><span>So Robot decides, once, whether the gains are tunables or plain constants</span></li>
    </ul></div>''',
        "speak": "A tunable is an ordinary network tables topic, so any program connected to the robot can change it. During a match you do not want the elevator's gains to be editable by whatever is plugged in, and a tuned value does not survive a restart anyway. So the robot class decides, once, whether the gains are tunables or plain constants.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A TUNING_MODE Switch in Robot</div>
    <pre class="code"><code>public class Robot extends OpModeRobot
{
    // Set to true on the practice field or the bench, never for a match
    private static final boolean TUNING_MODE = false;

    private static final double ELEVATOR_KP = 24.0;
    private static final double ELEVATOR_KG = 0.5;

    final Elevator elevator;

    public Robot()
    {
        DoubleSupplier kP = TUNING_MODE
            ? Tunables.addDouble("Elevator/kP", ELEVATOR_KP)
            : () -&gt; ELEVATOR_KP;
        DoubleSupplier kG = TUNING_MODE
            ? Tunables.addDouble("Elevator/kG", ELEVATOR_KG)
            : () -&gt; ELEVATOR_KG;

        elevator = new Elevator(new ElevatorIOSim(), kP, kG);
    }
}</code></pre>''',
        "speak": "Tuning mode is a constant: true on the practice field or the bench, never for a match. When it is true, each gain comes from a tunable. When false, no tunable is ever created, so there is nothing on the tunables table to change, and the subsystem receives plain suppliers of the constants. The elevator's code is identical in both modes.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Keep What You Find</h2><ul>
      <li><span class="num">1</span><span>When you find numbers you like, write them into the constants and open a pull request (Lesson 29.4)</span></li>
      <li><span class="num">2</span><span>A value left on the dashboard is lost at the next restart</span></li>
      <li><span class="num">3</span><span>Lesson 45.2 turns this pattern into a small reusable class, so every subsystem does not repeat the ?: lines</span></li>
    </ul></div>''',
        "speak": "When you find numbers you like, write them into the constants and open a pull request, as in lesson twenty-nine point four. A value left on the dashboard is lost at the next restart. Lesson forty-five point two turns this pattern into a small reusable class, so every subsystem does not repeat the same question-mark lines.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Another Option: Publish the Controller</div>
    <pre class="code"><code>Tunables.publish("Elevator/pid", feedback);</code></pre>''',
        "speak": "W P I lib's P I D controller can be published directly. The dashboard then shows P, I, D, I zone and setpoint, and edits go straight into the controller, with no supplier and no apply code. It is the quickest bench option, with costs. The setpoint is editable too, so a dashboard can fight your goal. It bypasses the validity check, does not cover K G, and brings the native-library problem back. Use it for quick experiments.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Reading a tunable once in the constructor: call getAsDouble every control pass</span></li>
      <li><span class="num">2</span><span>Applying a gain every loop: for a vendor controller that is a CAN message</span></li>
      <li><span class="num">3</span><span>Creating a new PIDController to change a gain: it forgets the error history</span></li>
      <li><span class="num">4</span><span>Trusting what is typed on a dashboard: check, and keep the old value if bad</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Reading a tunable once in the constructor, so the dashboard change is never seen. Applying a gain every loop, which for a vendor controller is a C A N message. Creating a new P I D controller to change a gain, which forgets the error history. And trusting what is typed on a dashboard: check the value, and keep the old one if it is bad.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Checking only newKp != appliedKp: NaN is not equal to itself, so it would be applied every loop</span></li>
      <li><span class="num">2</span><span>Leaving tuning on in a match: ship TUNING_MODE false</span></li>
      <li><span class="num">3</span><span>Expecting a tuned number to be saved: write the final numbers into the constants</span></li>
      <li><span class="num">4</span><span>Creating the tunable inside the subsystem: pass a DoubleSupplier</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Checking only not-equal: not a number is not equal to itself, so it would be applied on every loop. Check greater-or-equal-zero too. Leaving tuning on in a match: ship tuning mode false. Expecting a tuned number to be saved: write the final numbers into the constants. And creating the tunable inside the subsystem, so it cannot be built in a test. Pass a double supplier.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Tunables change a gain without redeploying; TunableDouble is a DoubleSupplier, so the robot passes tunables and a test passes lambdas</span></li>
      <li><span class="num">2</span><span>Read the supplier every pass, remember what you applied, call the setter only on change</span></li>
      <li><span class="num">3</span><span>Validate: setters accept negatives and NaN never compares equal; keep the last good value</span></li>
      <li><span class="num">4</span><span>Dashboard changes arrive after robotPeriodic, so runControl sees them next loop</span></li>
      <li><span class="num">5</span><span>TUNING_MODE in Robot; ship it false, and write good values into the constants</span></li>
      <li><span class="num">6</span><span>Tunables.publish on a controller is a bench option with costs</span></li>
    </ul></div>''',
        "speak": "Key takeaways. A tunable double is a double supplier, so the robot passes tunables and a test passes lambdas. Read the supplier every pass, remember what you applied, and call the setter only on change. Validate values, and keep the last good one. Dashboard changes arrive after robot periodic. Tuning mode decides in the robot class, so ship it false, and write good values into the constants. Publishing a controller is a bench option, with costs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Change the Elevator constructor, remove the gain constants, add applyGains and its call</span></li>
      <li><span class="num">2</span><span>In Robot.java use the TUNING_MODE code, set to true</span></li>
      <li><span class="num">3</span><span>Simulate: in the NetworkTables window find Tunables, Elevator: kP 24.0 and kG 0.5</span></li>
      <li><span class="num">4</span><span>Set kG to 0.0: the elevator sags to about 0.48; set it back to 0.5</span></li>
      <li><span class="num">5</span><span>Set kP to -5: nothing happens, the value is rejected</span></li>
      <li><span class="num">6</span><span>Set TUNING_MODE false: the Elevator entry under Tunables is gone</span></li>
    </ul></div>''',
        "speak": "Now try it yourself. The lesson page has a checklist for your laptop. Change the constructor and add apply gains. In the robot class, use the tuning mode code, set to true. In the simulation's network tables window, find the tunables. Set K G to zero and watch the elevator sag, then set it back. Set K P to negative five: nothing happens, because it is rejected. Finally set tuning mode to false, and the entry disappears.",
    },
]
