BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 51 &middot; Troubleshooting I: Runtime Debug</div>
      <h1>Reading a Stack Trace</h1>
      <p class="scr-sub">The robot tells you what went wrong and where</p>
    </div>''',
        "speak": "When robot code crashes, the console fills with red text, and the instinct is to look away. Do the opposite. A stack trace is the robot telling you, in a fixed format, what went wrong and where. Chapter twelve taught you to throw and catch exceptions. This lesson is the other half: reading one you did not expect. The class and method names in the examples, Intake, Elevator and Robot, are made up.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>What an unhandled exception is</span></li>
      <li><span class="num">2</span><span>The parts of a stack trace</span></li>
      <li><span class="num">3</span><span>A three-step method for reading one</span></li>
      <li><span class="num">4</span><span>The common exceptions</span></li>
      <li><span class="num">5</span><span>Long traces and Caused by chains</span></li>
    </ul></div>''',
        "speak": "By the end you will be able to find the line of your own code that crashed, name the common exceptions on sight, and untangle a long trace that has a Caused by chain.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What an Unhandled Exception Is</h2><ul>
      <li><span class="num">1</span><span>An exception that nothing in your program caught</span></li>
      <li><span class="num">2</span><span>It travels up to WPILib, which reports it, and then the program ends</span></li>
      <li><span class="num">3</span><span>WPILib's guide: it almost never means that hardware has malfunctioned</span></li>
      <li><span class="num">4</span><span>A bug is something you can find by reading</span></li>
    </ul></div>''',
        "speak": "An unhandled exception is an exception that nothing in your program caught. It travels up through the code that called yours until it reaches WPILib, which reports it, and then the program ends. WPILib's guide is blunt about what it means: your code has one or more bugs, and it almost never means that hardware has malfunctioned. That is good news, because a bug is something you can find by reading.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What WPILib Prints</h2><ul>
      <li><span class="num">1</span><span>A message that begins Unhandled exception: followed by the exception and its stack trace</span></li>
      <li><span class="num">2</span><span>Then a second message: the robot program quit unexpectedly, usually a code error</span></li>
      <li><span class="num">3</span><span>Seen in the Logs tab, RioLog, and the log file's ErrorInfo and ProgramCrashInfo</span></li>
      <li><span class="num">4</span><span>Robot just stops, or never moves? Look for this message first</span></li>
    </ul></div>''',
        "speak": "On a 2027 robot, the framework prints a message that begins Unhandled exception, followed by the exception with its stack trace. Then it prints a second message saying the robot program quit unexpectedly, that this is usually due to a code error, and that the stack trace above can help find where it happened. These go to the logs tab, RioLog and the log file. When your robot just stops, or never moves, look for this message first.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where It Happens Matters</h2><ul>
      <li><span class="num">1</span><span>While the Robot class is built: Unhandled exception instantiating robot</span></li>
      <li><span class="num">2</span><span>The robot never runs a single loop</span></li>
      <li><span class="num">3</span><span>Inside a periodic method: the robot runs for a while, then stops</span></li>
      <li><span class="num">4</span><span>Start-up code or code that runs every loop?</span></li>
    </ul></div>''',
        "speak": "Where the exception happens decides what you see. If it happens while the Robot class is being built, the message begins Unhandled exception instantiating robot, and the robot never runs a single loop. If it happens inside a periodic method, the robot runs for a while and then stops. That difference alone tells you whether to look at start-up code or at code that runs every loop.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Real Trace</div>
    <pre class="code"><code>java.lang.NullPointerException: Cannot invoke "frc.robot.subsystems.Intake$RollerIO.getCurrentAmps()" because "this.roller" is null
    at frc.robot.subsystems.Intake.periodic(Intake.java:10)
    at frc.robot.Robot.robotPeriodic(Robot.java:13)
    at frc.robot.Robot.run(Robot.java:23)
    at frc.robot.Robot.main(Robot.java:47)</code></pre>''',
        "speak": "Here is a trace from a test program, in which the Intake class declares a field for its roller and never assigns it. The first line is the exception's type, null pointer exception, and after a colon, its message. Java names the very thing that was null: this dot roller, a field of the Intake object. The lines that start with at are the stack: the methods that were running when it happened.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Parts of a Stack Trace</h2><ul>
      <li><span class="num">1</span><span>First line: the type, then a colon, then the message</span></li>
      <li><span class="num">2</span><span>Each at line: class and method, then file and line number in parentheses</span></li>
      <li><span class="num">3</span><span>The top at line is where the exception happened</span></li>
      <li><span class="num">4</span><span>Each line below it is the method that called the one above</span></li>
    </ul></div>''',
        "speak": "Each at line is the class and method, and then in parentheses the file and line number. The top line is where the exception happened. Each line below it is the method that called the one above. So Intake periodic was called by Robot robot periodic, which was called by Robot run, and so on down to where the program started.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Steps for Reading One</h2><ul>
      <li><span class="num">1</span><span>Read the type and the message</span></li>
      <li><span class="num">2</span><span>Find the first line of your own code: the first class that starts with your package</span></li>
      <li><span class="num">3</span><span>Open that file at that line and ask what is wrong on this line</span></li>
    </ul></div>''',
        "speak": "Three steps, in this order, solve most traces. One: read the type and the message. Null pointer exception and this dot roller is null already say what is wrong: a variable that was never given an object. Two: scan the at lines from the top for the first one whose class starts with your package, here frc dot robot. Lines from Java itself and from WPILib are code that called yours, or that you called. Three: open that file at that line. Intake dot java line ten reads double amps equals roller dot get current amps. The only thing that can be null on that line is roller. A search for where roller is assigned finds nothing, so the fix is to create the object.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Then Ask Again</h2><ul>
      <li><span class="num">1</span><span>When did this last work, and what has changed since?</span></li>
      <li><span class="num">2</span><span>A step-through debugger can help: Breakpoints in Simulation, next chapter</span></li>
      <li><span class="num">3</span><span>If you must ask for help, give the full text of the trace</span></li>
    </ul></div>''',
        "speak": "Then use WPILib's two questions: when did this last work, and what has changed since? If the single step debugger would help, the lesson called Breakpoints in Simulation, in the next chapter, shows how. And if you must ask for help, give the full text of the trace, never a description of it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Skip the Frames You Did Not Write</div>
    <pre class="code"><code>java.util.ConcurrentModificationException
    at java.base/java.util.ArrayList$Itr.checkForComodification(ArrayList.java:1096)
    at java.base/java.util.ArrayList$Itr.next(ArrayList.java:1050)
    at frc.robot.Robot.run(Robot.java:30)
    at frc.robot.Robot.main(Robot.java:47)</code></pre>''',
        "speak": "The top line is usually yours, but not always. An exception that happens inside Java's own code puts those frames on top. Here the failing method is inside Array List, but the bug is not. The first line of your code, Robot dot java line thirty, is where a for loop was reading a list that something else had changed. Skip the frames you did not write.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Common Exceptions (1)</h2><ul>
      <li><span class="num">1</span><span>NullPointerException: a variable never given an object. Where is it assigned?</span></li>
      <li><span class="num">2</span><span>ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 4. The last valid index is length minus one</span></li>
      <li><span class="num">3</span><span>IndexOutOfBoundsException: the same mistake, with a list's get</span></li>
      <li><span class="num">4</span><span>ClassCastException: a cast to a type the object does not have</span></li>
    </ul></div>''',
        "speak": "A short list covers most crashes. Null pointer exception: a variable declared but never given an object. Check the name inside the quotes: where is it assigned, and is it assigned before this line runs? Array index out of bounds: a message like index five out of bounds for length four, an index past the end. The last valid index is length minus one, or a loop used less than or equal. Index out of bounds is the same mistake with a list's get. Class cast exception means a cast to a type the object does not have; the first type in the message is what it really is.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Common Exceptions (2)</h2><ul>
      <li><span class="num">1</span><span>ArithmeticException: / by zero, an integer divided by zero</span></li>
      <li><span class="num">2</span><span>ConcurrentModificationException: a list changed while a for loop reads it</span></li>
      <li><span class="num">3</span><span>NoSuchElementException: No value present, get on an empty Optional</span></li>
      <li><span class="num">4</span><span>StackOverflowError: a method that calls itself without stopping</span></li>
      <li><span class="num">5</span><span>OutOfMemoryError: objects kept forever, such as a list that only grows</span></li>
    </ul></div>''',
        "speak": "Arithmetic exception, with the message slash by zero: an integer divided by zero. Check the divisor. Concurrent modification exception, with no message: a list changed while a for loop reads it, so look for an add or remove inside the loop. No such element exception, no value present: get on an empty Optional, so use is present or or else. Stack overflow error: the same one or two lines repeat, because a method calls itself without stopping. And out of memory error: objects kept forever, such as a list that only grows.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Hardware Message That Is Really Code</h2><ul>
      <li><span class="num">1</span><span>PWM or DIO 0 previously allocated</span></li>
      <li><span class="num">2</span><span>Two objects claim the same hardware, or a subsystem was built twice</span></li>
      <li><span class="num">3</span><span>Check your wiring sheet and the places that construct the object</span></li>
      <li><span class="num">4</span><span>WPILib 2027 class: AllocationException</span></li>
    </ul></div>''',
        "speak": "One more from WPILib's guide: a message like P W M or D I O zero previously allocated. It names a hardware resource. It means two objects claim the same hardware, or the same subsystem was built twice. Check your wiring sheet and the places that construct the object. WPILib 2027 has a class for it, called Allocation Exception.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">No Exception at All</h2><ul>
      <li><span class="num">1</span><span>A double divided by zero does not crash</span></li>
      <li><span class="num">2</span><span>1.0 / 0 becomes Infinity; 0.0 / 0.0 becomes NaN</span></li>
      <li><span class="num">3</span><span>A NaN reaching a motor or a pose spreads through every calculation it touches</span></li>
      <li><span class="num">4</span><span>Signs: strange mechanisms and NaN in the log, not a trace</span></li>
    </ul></div>''',
        "speak": "One mistake gives no exception at all. A double divided by zero does not crash. It quietly becomes infinity, or not a number. A not a number that reaches a motor or a pose does not stop the program, and it spreads through every calculation it touches. The signs are mechanisms that behave strangely, and numbers in the log that read N a N, not a trace.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Caused by Chain</div>
    <pre class="code"><code>java.lang.IllegalStateException: intake setup failed
    at frc.robot.Robot.run(Robot.java:38)
    at frc.robot.Robot.main(Robot.java:47)
Caused by: java.lang.NullPointerException: ... "this.roller" is null
    at frc.robot.subsystems.Intake.periodic(Intake.java:10)
    at frc.robot.Robot.robotPeriodic(Robot.java:13)
    at frc.robot.Robot.run(Robot.java:37)
    ... 1 more</code></pre>''',
        "speak": "Real traces are longer. First, read Caused by from the bottom. A program often catches one exception and throws another that describes it better, and Java prints the whole chain. The top exception here only says that setup failed. The last Caused by is the original problem, and it has its own stack. Read that block with the three steps: null pointer exception, first line of your code Intake dot java line ten. A line that says dot dot dot one more means the last frames are the same as those in the trace above, so Java does not repeat them.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Skim for Your Package</h2><ul>
      <li><span class="num">1</span><span>Scan the left edge for the first line of your code</span></li>
      <li><span class="num">2</span><span>java.base, WPILib and lambda lines are noise until you know why you need them</span></li>
      <li><span class="num">3</span><span>A lambda shows as Robot.lambda$new$0; the file and line after it are real and point into your code</span></li>
    </ul></div>''',
        "speak": "Second, skim for your package. In a long trace, scan the left edge for the first line of your code. Lines for Java, for WPILib and for lambdas are noise until you know why you need them. A lambda appears as a generated name such as Robot dot lambda new zero. The number is a counter, but the file and line after it are real and point into your code.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Wrap With Context, Keep the Cause</div>
    <pre class="code"><code>try
{
    robot.robotPeriodic();
}
catch (RuntimeException e)
{
    throw new IllegalStateException("intake setup failed", e);
}</code></pre>''',
        "speak": "Third, wrap with context, and keep the cause. Catch an exception where you can say more than the exception can, and throw a new one that includes the original as its second argument. The e is what produces the Caused by block. Without it, the new exception has no cause, and the original trace is lost. For the same reason, never write an empty catch block. It swallows the exception, and the robot continues in a broken state with nothing in the log.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What the Framework Hides</h2><ul>
      <li><span class="num">1</span><span>Commands v3 reports a command that throws as CompletedWithError</span></li>
      <li><span class="num">2</span><span>The exception still travels on, so you get a trace</span></li>
      <li><span class="num">3</span><span>Generated classes, such as those from @AutoLog, may show names you did not write</span></li>
      <li><span class="num">4</span><span>The first line of your code still marks your line</span></li>
    </ul></div>''',
        "speak": "Fourth, know what the framework hides. Commands version three reports a command whose body throws as completed with error, and the exception still travels on, so you get a trace. Generated classes, such as the ones made for auto log, may show names you did not write, but the first line of your code still marks your line.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>
      <li><span class="num">1</span><span>Reading the bottom of the trace first; in a Caused by chain, the last block holds the original problem</span></li>
      <li><span class="num">2</span><span>Fixing the wrapper instead of the cause</span></li>
      <li><span class="num">3</span><span>Ignoring the message: Index 3 out of bounds for length 3 gives both numbers</span></li>
      <li><span class="num">4</span><span>Opening a WPILib or Java file: the bug is on the first line of your code</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Reading the bottom of the trace first. In one block, the bottom is where the program started and the top is where it failed. In a Caused by chain, it is the last block that holds the original problem. Fixing the wrapper instead of the cause. Ignoring the message; index three out of bounds for length three already gives both numbers. And opening a WPILib or Java file. The failing method may be in a library, but the bug is on the first line of your code in the trace.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>
      <li><span class="num">1</span><span>Describing instead of copying: paste the whole trace</span></li>
      <li><span class="num">2</span><span>Writing an empty catch</span></li>
      <li><span class="num">3</span><span>Throwing a new exception without the cause</span></li>
      <li><span class="num">4</span><span>Blaming the hardware</span></li>
      <li><span class="num">5</span><span>Dividing doubles and expecting a crash</span></li>
    </ul></div>''',
        "speak": "More pitfalls. Describing instead of copying; it crashed with a null error cannot be debugged by anyone, so paste the whole trace. Writing an empty catch, which hides the trace. Throwing a new exception without the cause; pass e as the second argument. Blaming the hardware; read your code first. And dividing doubles and expecting a crash. Doubles give infinity or not a number, so check for them where the number is used.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>First line: type and message. Then at lines; the top is where it failed</span></li>
      <li><span class="num">2</span><span>Read: type and message, first line of your own package, that file and line</span></li>
      <li><span class="num">3</span><span>Learn the common exceptions on sight</span></li>
      <li><span class="num">4</span><span>In a Caused by chain, the last block is the original problem</span></li>
      <li><span class="num">5</span><span>Wrap with context, pass the cause, never leave a catch empty</span></li>
    </ul></div>''',
        "speak": "Takeaways. A stack trace has the type and message on its first line, then at lines, and the top line is where it failed. Read in three steps: the type and message, the first line of your own package, then that file and line. Learn the common exceptions. In a Caused by chain, the last block is the original problem. A crash while the Robot is built says unhandled exception instantiating robot, and a double divided by zero gives infinity or not a number, and no trace. Wrap with context, pass the original as the cause, and never leave a catch block empty.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add a null String and call length in the Robot constructor; find the first line in your package</span></li>
      <li><span class="num">2</span><span>Fix it, and run again</span></li>
      <li><span class="num">3</span><span>Try an array index past the end: which two numbers does the message give?</span></li>
      <li><span class="num">4</span><span>Compare 1.0 / 0 with 1 / 0</span></li>
      <li><span class="num">5</span><span>In a scratch file, wrap an exception with and without the cause</span></li>
    </ul></div>''',
        "speak": "The lesson page has steps to try in simulation and in a scratch file. Make a deliberate null pointer exception in your Robot constructor and find the first line in your own package. Fix it. Try an array index past the end, and see which two numbers the message gives. Compare one point zero divided by zero with one divided by zero. Then, in a scratch file, wrap an exception with and without the cause, and see what changes. Do not commit these changes.",
    },
]
