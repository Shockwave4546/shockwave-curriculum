BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 45 &middot; Team Utilities I</div>
      <h1>Tunable Numbers</h1>
      <p class="scr-sub">A small, safe team utility that reports when a value has changed.</p>
    </div>''',
        "speak": "Lesson thirty-six point three showed that W P I lib's tunables let a dashboard change a number while the robot runs. This lesson turns that idea into a small, safe team utility: a tunable number class that reports whether its value has changed, so a subsystem applies a new gain only when there is one. It also covers a tuning mode switch, and the rules for using tunables without causing trouble at a competition.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>What Tunables give you, and what they do not</span></li>
      <li><span class="num">2</span><span>Why apply a change only when it changes</span></li>
      <li><span class="num">3</span><span>The TunableNumber class</span></li>
      <li><span class="num">4</span><span>Using it in a subsystem</span></li>
      <li><span class="num">5</span><span>Tuning mode, and using tunables responsibly</span></li>
    </ul></div>''',
        "speak": 'Here is the plan. What tunables give you and what they do not. Why you apply a change only when it changes. The tunable number class itself. How a subsystem uses it. And the tuning mode switch, with the rules for tuning responsibly.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Tunables Give You</h2><ul>
      <li><span class="num">1</span><span>Tunables.addDouble(name, initialValue) returns a TunableDouble</span></li>
      <li><span class="num">2</span><span>get() always returns the current value, including dashboard changes</span></li>
      <li><span class="num">3</span><span>A TunableDouble is a DoubleSupplier, so a lambda parameter accepts it directly</span></li>
    </ul></div>''',
        "speak": 'Tunables add double takes a name and an initial value and returns a tunable double. Calling get always gives the current value, including any change made from a dashboard. A tunable double is also a double supplier, so anything that wants a double supplier, such as a lambda parameter, accepts it directly.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What They Do Not Give You</h2><ul>
      <li><span class="num">1</span><span>Every tunable has hasChanged(), but it is not what you want here</span></li>
      <li><span class="num">2</span><span>The flag is set when the value is set, and reset by the backend that publishes the tunable</span></li>
      <li><span class="num">3</span><span>On the code checker, with no backend, it answers true a second time after one set</span></li>
      <li><span class="num">4</span><span>A subsystem cannot use it to answer: have I already applied this gain?</span></li>
    </ul></div>''',
        "speak": "Every tunable also has a has changed method, but it does not do what you want. The source says the flag is set when the value is set, and is reset by the backend that publishes the tunable. On the course's code checker, which has no backend, it still says true the second time you ask after one set. So the subsystem has to remember for itself what it last applied. That small memory is the reason for a tunable number class.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Applying Every Loop</div>
    <pre class="code"><code>// Works, but it does the same work 50 times a second for a value that almost never changes
controller.setP(kP.get());</code></pre>''',
        "speak": 'You could read the gain every loop and push it into the controller every loop. It works, but it does the same work fifty times a second for a value that almost never changes.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Apply Only When It Changes</h2><ul>
      <li><span class="num">1</span><span>For a PID controller, setting a gain is cheap</span></li>
      <li><span class="num">2</span><span>On the CAN bus, a gain is a configuration message (Lesson 42.2)</span></li>
      <li><span class="num">3</span><span>Fifty identical messages a second waste bus time (Lesson 41.2)</span></li>
      <li><span class="num">4</span><span>The rule: apply a value to hardware only when it changes</span></li>
      <li><span class="num">5</span><span>TunableNumber makes that rule one line</span></li>
    </ul></div>''',
        "speak": 'For a W P I lib P I D controller that is cheap. But for a motor controller on the can bus, setting a gain means sending a configuration message, and sending the same message fifty times a second wastes bus time. So the usual rule is: apply a value to hardware only when it changes. The tunable number makes that rule one line.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The TunableNumber Class: Setup</div>
    <pre class="code"><code>import java.util.IdentityHashMap;
import java.util.Map;
import java.util.function.DoubleSupplier;
import org.wpilib.tunable.TunableDouble;
import org.wpilib.tunable.Tunables;

public class TunableNumber implements DoubleSupplier
{
    private static boolean tuningMode = false;

    private final double defaultValue;
    private final TunableDouble tunable;   // null when tuning mode is off
    private final Map&lt;Object, Double&gt; lastSeen = new IdentityHashMap&lt;&gt;();

    // Call once, first thing in Robot's constructor, before any TunableNumber exists
    public static void setTuningMode(boolean enabled)
    {
        tuningMode = enabled;
    }

    public TunableNumber(String name, double defaultValue)
    {
        this.defaultValue = defaultValue;
        this.tunable = tuningMode ? Tunables.addDouble("Tuning/" + name, defaultValue) : null;
    }

    public double get()
    {
        return tunable == null ? defaultValue : tunable.get();
    }</code></pre>''',
        "speak": "Here is the whole class, in two parts. It is a utility, so it knows numbers and W P I lib's tunables, and nothing about any mechanism. It holds a static tuning mode flag, a default value, a tunable that is null when tuning mode is off, and a map of what each owner last saw. Set tuning mode flips the flag. The constructor creates a real tunable only if tuning mode is on, and get falls back to the default.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The TunableNumber Class: hasChanged</div>
    <pre class="code"><code>    @Override
    public double getAsDouble()
    {
        return get();
    }

    // True the first time each owner asks, and again whenever the value differs
    // from what that owner saw last time
    public boolean hasChanged(Object owner)
    {
        double current = get();
        Double previous = lastSeen.get(owner);

        if (previous == null || Double.compare(previous, current) != 0)
        {
            lastSeen.put(owner, current);
            return true;
        }
        return false;
    }
}</code></pre>''',
        "speak": 'Get as double lets the class act as a double supplier. Then has changed, which takes an owner. It reads the current value and looks up the previous one for that owner. If there is no previous value, or the two differ, it stores the current value and returns true. Otherwise it returns false.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Design Decision 1: The Default Is the Truth</h2><ul>
      <li><span class="num">1</span><span>The value in your code is what the robot uses, and falls back to</span></li>
      <li><span class="num">2</span><span>With tuning mode off, no tunable is even created</span></li>
      <li><span class="num">3</span><span>get() returns the default, and no dashboard can change anything</span></li>
    </ul></div>''',
        "speak": 'Three design decisions are worth reading slowly. First, the default is the truth. The value in your code is what the robot uses, and what it falls back to. When tuning mode is off, no tunable is even created: get returns the default, and no dashboard can change anything.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Design Decision 2: hasChanged Takes an Owner</h2><ul>
      <li><span class="num">1</span><span>Suppose the elevator and a logger both watch kP</span></li>
      <li><span class="num">2</span><span>With one last value, the first to ask would use up the change</span></li>
      <li><span class="num">3</span><span>Each owner gets its own memory, in an IdentityHashMap</span></li>
      <li><span class="num">4</span><span>It compares keys by identity (==), not with equals</span></li>
    </ul></div>''',
        "speak": 'Second, has changed takes an owner. Suppose the elevator and a logger both watch the gain. If the class kept just one last value, the first one to ask would use up the change and the second would never see it. So each owner, the this of the subsystem that asks, gets its own memory, kept in an identity hash map, which compares keys by identity instead of with equals.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Design Decision 3: The First Answer Is true</h2><ul>
      <li><span class="num">1</span><span>A new owner has no previous value, so its first call returns true</span></li>
      <li><span class="num">2</span><span>The subsystem applies the starting gain once, at start-up</span></li>
      <li><span class="num">3</span><span>The number is never repeated in two places</span></li>
      <li><span class="num">4</span><span>Tuning mode off: one true, then false forever</span></li>
    </ul></div>''',
        "speak": 'Third, the first answer is true. A new owner has no previous value, so its first call returns true. That is on purpose: the subsystem applies the starting gain to the hardware once, at start-up, and never repeats the number in two places. When tuning mode is off, you still get one true, then false forever, because the value never changes.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">It Was Run on the Course's Code Checker</h2><ul>
      <li><span class="num">1</span><span>Tuning on: owner a saw true, false, then true after the value became 30.0, then false</span></li>
      <li><span class="num">2</span><span>Owner b independently saw true first, and true after the change</span></li>
      <li><span class="num">3</span><span>Tuning off: get() stayed at the default; hasChanged answered true, then false</span></li>
    </ul></div>''',
        "speak": "This class was run on the course's code checker. With tuning on, owner a saw true, false, then true after the value became thirty, and false again. Owner b saw true for its first call, and true after the change, independently. With tuning off, get stayed at the default, and has changed answered true, then false.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Using It in a Subsystem</div>
    <pre class="code"><code>private static final double DEFAULT_KP = 24.0;
private static final double MAX_KP = 60.0;

private final PIDController controller = new PIDController(DEFAULT_KP, 0.0, 0.0);
private final TunableNumber kP = new TunableNumber("Elevator/kP", DEFAULT_KP);

// In the constructor, next to the side job that refreshes the inputs:
// Scheduler.getDefault().addPeriodic(this::applyTunables);

private void applyTunables()
{
    if (kP.hasChanged(this))
    {
        controller.setP(Math.clamp(kP.get(), 0.0, MAX_KP));
    }
}</code></pre>''',
        "speak": "The subsystem creates its tunable once, in a field, with a default from its constants. A side job checks it each loop and applies it when it changes. If the gain has changed for this owner, set the controller's P to the value, clamped between zero and a maximum of sixty. The add periodic line in the comment shows where the side job is registered.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Habits in the Subsystem</h2><ul>
      <li><span class="num">1</span><span>The tunable lives in a field, created once: never inside a command or a loop</span></li>
      <li><span class="num">2</span><span>Applying a gain is data, not motion, so an addPeriodic side job is allowed (Lesson 25.3)</span></li>
      <li><span class="num">3</span><span>The value is clamped to a sane range: typing 600 instead of 60.0 must not slam the elevator</span></li>
      <li><span class="num">4</span><span>Math.clamp needs Java 21 or newer; the tuning range is a decision with a mentor</span></li>
    </ul></div>''',
        "speak": 'Three habits are visible. The tunable lives in a field, created once, because making a new one inside a command or a loop creates a new tunable every call. Applying a gain is data, not motion, so a side job is allowed. And the value is clamped: if someone types six hundred instead of sixty, the elevator does not slam into its stop. Your tuning range is a decision to make with a mentor.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Tuning Mode: One Switch</div>
    <pre class="code"><code>public Robot()
{
    TunableNumber.setTuningMode(true);   // true only while tuning, in a branch, never merged

    elevator = new Elevator(new ElevatorIOSim());
}</code></pre>''',
        "speak": 'Tuning mode is one static switch for the whole robot. Robot flips it once, before any subsystem is built, because each tunable number decides whether to create its tunable when it is constructed. The comment says it: true only while tuning, in a branch, never merged.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why a Method, and Why Off Is Safe</h2><ul>
      <li><span class="num">1</span><span>The utility stays independent of the robot's own code (Lesson 45.1)</span></li>
      <li><span class="num">2</span><span>Forget to call it, and tuning is off: the safe state</span></li>
      <li><span class="num">3</span><span>Dashboard path: /Tunables/Tuning/ followed by your name</span></li>
      <li><span class="num">4</span><span>A tuned value is lost when the program restarts: write the final number into the default in code, and open a pull request</span></li>
    </ul></div>''',
        "speak": "Putting the switch in a method keeps the utility independent of the robot's own code. And if someone forgets to call it, tuning is off, which is the safe state. Tunables show on the dashboard under tunables, tuning, then your name. A tuned value is lost when the program restarts, so when you find the number you like, write it into the default in code, and open a pull request.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Using Tunables Responsibly, Part 1</h2><ul>
      <li><span class="num">1</span><span>Tuning mode is off unless you are tuning: any connected dashboard can change a tunable</span></li>
      <li><span class="num">2</span><span>The default in code is a safe, working value</span></li>
      <li><span class="num">3</span><span>Apply a change only when it changes: saves can traffic</span></li>
    </ul></div>''',
        "speak": 'Changing numbers on a running robot is powerful, and that is why it needs rules. Tuning mode is off unless you are tuning, because any dashboard connected to the robot can change a tunable. The default in code is a safe, working value, so the robot behaves if the dashboard is gone. And apply a change only when it changes, which saves can traffic and keeps the loop short.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Using Tunables Responsibly, Part 2</h2><ul>
      <li><span class="num">1</span><span>Clamp what you apply: a typo becomes a limit, not a crash</span></li>
      <li><span class="num">2</span><span>Write the final number back into code</span></li>
      <li><span class="num">3</span><span>Keep tuning off at competition: a mistyped value on the field cannot be undone mid-match</span></li>
    </ul></div>''',
        "speak": 'Clamp what you apply, so a typo on the dashboard becomes a limit, not a crash. Write the final number back into code, because a tuned value that lives only on the dashboard disappears at the next restart. And keep tuning off at competition, since a mistyped value on the field cannot be undone mid-match.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Locking Tunables on the Field</div>
    <pre class="code"><code>public double get()
{
    if (tunable == null || RobotState.isFMSAttached())
    {
        return defaultValue;
    }
    return tunable.get();
}</code></pre>''',
        "speak": "For that last rule, a second layer can lock the numbers when the field system is connected. W P I lib's is F M S attached is true on a real competition field. The connection is not known when subsystems are constructed, so the check is made each time the value is read. A match then always runs on the defaults in code, whatever the switch says. This version is text only: it needs W P I lib's native library, so check it on your robot first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 1</h2><ul>
      <li><span class="num">1</span><span>Leaving tuning mode on at a competition: put it on the pre-match checklist</span></li>
      <li><span class="num">2</span><span>Forgetting to write the tuned value back</span></li>
      <li><span class="num">3</span><span>Creating a TunableNumber inside a command or a loop</span></li>
      <li><span class="num">4</span><span>Calling setTuningMode after the subsystems are built</span></li>
    </ul></div>''',
        "speak": 'Pitfalls. Leaving tuning mode on at a competition: make tuning mode off an item on the pre-match checklist. Forgetting to write the tuned value back, so the next restart returns to the old default. Creating a tunable number inside a command or a loop. And calling set tuning mode after the subsystems are built, which has no effect on the ones already made.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls, Part 2</h2><ul>
      <li><span class="num">1</span><span>Using the built-in hasChanged() as apply once</span></li>
      <li><span class="num">2</span><span>Applying a tuned value without limits</span></li>
      <li><span class="num">3</span><span>Tuning two things at once: change one number at a time</span></li>
    </ul></div>''',
        "speak": 'Three more. Using the built-in has changed as apply once, when its flag belongs to the backend. Applying a tuned value without limits: clamp it to a range a mentor has approved. And tuning two things at once. If you change the proportional and derivative gains in the same minute, you cannot tell which one helped. Change one number at a time.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A TunableDouble is a DoubleSupplier; its own hasChanged flag belongs to the backend</span></li>
      <li><span class="num">2</span><span>TunableNumber adds a default and hasChanged(owner): true first, then whenever the value differs</span></li>
      <li><span class="num">3</span><span>Apply to hardware only when it changes, in a side job, and clamp first</span></li>
      <li><span class="num">4</span><span>Tuning mode is one static switch at the top of Robot; off fails safe</span></li>
      <li><span class="num">5</span><span>Responsible tuning: off by default, one change at a time, write it back, off at competition</span></li>
    </ul></div>''',
        "speak": 'To sum up. A tunable double is a double supplier, and its own changed flag is for the backend, so a subsystem needs its own memory. The tunable number adds a default and has changed per owner. Apply a tuned value only when it changes, in a side job, and clamp it first. Tuning mode is one static switch, and forgetting it fails safe. And tune responsibly: off by default, one change at a time, and off at competition.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Try It: Print When kP Changes</div>
    <pre class="code"><code>Scheduler.getDefault().addPeriodic(() -&gt; {
    if (kP.hasChanged(this))
    {
        System.out.println("kP now " + kP.get());
    }
});</code></pre>''',
        "speak": 'Now try it yourself. The lesson page has a checklist to try on your own laptop. Create the tunable number file, turn tuning mode on at the start of the robot constructor, and add this side job. In simulation you should see the starting value printed once. Then change the value in the network tables window, and the console prints it once per real change. Turn tuning off, and the tuning folder disappears.',
    },
]
