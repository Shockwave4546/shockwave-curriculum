BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 32 &middot; Unit Testing</div>
      <h1>Running Tests</h1>
      <p class="scr-sub">Run them in V S Code or a terminal, and read what comes back.</p>
    </div>''',
        "speak": "A test that nobody runs protects nothing. This lesson shows how to run your tests in V S Code and from a terminal, how to read what comes back, and then fills out your toolbox of checks beyond assertEquals.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Run Tests from VS Code</h2><ul>
      <li><span class="num">1</span><span>Ctrl+Shift+P (Cmd+Shift+P on macOS), type WPILib</span></li>
      <li><span class="num">2</span><span>Choose WPILib: Test Robot Code</span></li>
      <li><span class="num">3</span><span>The WPILib logo menu has it too</span></li>
      <li><span class="num">4</span><span>Every test in src/test/java runs; results appear in the terminal</span></li>
      <li><span class="num">5</span><span>Tests run on your laptop in simulation; no robot needed</span></li>
    </ul></div>''',
        "speak": "The W P I lib extension has a command for this. Open the Command Palette, type W P I lib, and choose Test Robot Code. The logo menu has it too. V S Code runs every test in the test folder, and the results appear in the terminal output. The tests run on your laptop, in simulation, never on the robot, and you don't need a robot connected.",
    },
    {
        "screen": '''<h2 class="scr-h2">Run Tests from a Terminal</h2>
<pre class="code"><code>./gradlew test</code></pre>''',
        "speak": "Behind the scenes, that command runs Gradle's test task. You can run the same task yourself from a terminal opened in your project's folder. On Windows, in PowerShell, type dot backslash gradlew test.",
    },
    {
        "screen": '''<h2 class="scr-h2">Run One Test Class</h2>
<pre class="code"><code>./gradlew test --tests "*DeadbandTest"</code></pre>''',
        "speak": "To run only one test class while you work on it, add a filter. The star matches any package name in front of the class name.",
    },
    {
        "screen": '''<h2 class="scr-h2">Reading the Results</h2>
<pre class="code"><code>DeadbandTest &gt; smallStickNoiseBecomesZero() PASSED
DeadbandTest &gt; largeValuePassesThrough() PASSED</code></pre>''',
        "speak": "WPILib's Gradle setup prints a line for every test as it finishes, with the class, the method, and a label. Here, both tests show PASSED.",
    },
    {
        "screen": '''<h2 class="scr-h2">When a Test Fails</h2>
<pre class="code"><code>DeadbandTest &gt; smallStickNoiseBecomesZero() FAILED
    org.opentest4j.AssertionFailedError: expected: &lt;0.0&gt; but was: &lt;0.03&gt;</code></pre>''',
        "speak": "When a test fails, its line says FAILED, and under it Gradle prints the failure message. To read a failure, find the test name, which says which behavior broke. Read the expected and but was values. Then open the test and the code it calls. A failed test is information: it tells you exactly which promise your code broke.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reports and Skipped Runs</h2><ul>
      <li><span class="num">1</span><span>Nothing changed since the last run: Gradle prints UP-TO-DATE and skips the tests</span></li>
      <li><span class="num">2</span><span>Force a fresh run with gradlew cleanTest test</span></li>
      <li><span class="num">3</span><span>JUnit writes an HTML report: build/reports/tests/test/index.html</span></li>
      <li><span class="num">4</span><span>When a test fails, the terminal prints a link to the report</span></li>
    </ul></div>''',
        "speak": "Gradle remembers its last run. If nothing in your project has changed, it skips the tests and prints UP-TO-DATE. To force a fresh run, type gradlew clean test, then test. JUnit also writes an HTML report for every run, in the build folder, under reports, tests, test, index dot html. It gives more detail than the terminal, and when a test fails, the terminal prints a link that opens it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Tests Run When You Build</h2><ul>
      <li><span class="num">1</span><span>Gradle runs your tests whenever the robot code is built, including deploys</span></li>
      <li><span class="num">2</span><span>A failing test makes the build and the deploy fail</span></li>
      <li><span class="num">3</span><span>WPILib: Change Skip Tests On Deploy Setting chooses whether tests run</span></li>
      <li><span class="num">4</span><span>Ask a mentor before turning tests off</span></li>
    </ul></div>''',
        "speak": "By default, Gradle runs your tests whenever the robot code is built, including deploys. That makes deploys slower, and a failing test makes the build and the deploy fail. If you need to deploy anyway, the Command Palette has Change Skip Tests On Deploy Setting. But ask a mentor before turning tests off for the team's robot code.",
    },
    {
        "screen": '''<h2 class="scr-h2">The Assertion Toolbox</h2>
<pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.*;</code></pre>''',
        "speak": "assertEquals is not the only check. All of them are static methods in JUnit's Assertions class, so one import line, with a star on the end, brings them all in.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Checks</h2><ul>
      <li><span class="num">1</span><span>assertEquals / assertNotEquals: equal or different (delta for doubles)</span></li>
      <li><span class="num">2</span><span>assertTrue / assertFalse: a boolean, like is the hopper full</span></li>
      <li><span class="num">3</span><span>assertNull / assertNotNull: is a reference null</span></li>
      <li><span class="num">4</span><span>assertThrows: the code throws that exception</span></li>
      <li><span class="num">5</span><span>assertAll: report every failure, not just the first</span></li>
    </ul></div>''',
        "speak": "Here is the toolbox. assertEquals and assertNotEquals compare values. assertTrue and assertFalse check a boolean, for yes or no questions like is the hopper full. assertNull and assertNotNull check a reference. assertThrows checks that code throws a given exception, and proves your guard checks fire on bad input. assertAll runs several checks and reports every failure. Each also accepts a message as the last argument.",
    },
    {
        "screen": '''<h2 class="scr-h2">A Class to Practice On</h2>
<pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Hopper</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">int</span> capacity;
    <span class="k">private</span> <span class="t">int</span> count = <span class="n">0</span>;

    <span class="k">public</span> <span class="t">Hopper</span>(<span class="t">int</span> capacity)
    {
        <span class="k">if</span> (capacity &lt; <span class="n">1</span>)
        {
            <span class="k">throw</span> <span class="k">new</span> <span class="t">IllegalArgumentException</span>(<span class="s">"capacity must be at least 1"</span>);
        }
        <span class="k">this</span>.capacity = capacity;
    }

    <span class="k">public</span> <span class="t">boolean</span> <span class="me">add</span>()
    {
        <span class="k">if</span> (count &gt;= capacity)
        {
            <span class="k">return</span> <span class="k">false</span>;
        }
        count++;
        <span class="k">return</span> <span class="k">true</span>;
    }

    <span class="k">public</span> <span class="t">int</span> <span class="me">getCount</span>()
    {
        <span class="k">return</span> count;
    }

    <span class="k">public</span> <span class="t">boolean</span> <span class="me">isFull</span>()
    {
        <span class="k">return</span> count &gt;= capacity;
    }
}</code></pre>''',
        "speak": "Here's a class to practice on. A hopper holds game pieces up to a limit. The constructor throws an exception if the capacity is less than one. Add returns false when the hopper is full, and otherwise counts the piece and returns true. There's a getter for the count, and an isFull method.",
    },
    {
        "screen": '''<h2 class="scr-h2">Tests Using the Toolbox</h2>
<pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertAll;
<span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertEquals;
<span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertFalse;
<span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertThrows;
<span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertTrue;

<span class="k">import</span> org.junit.jupiter.api.<span class="t">Test</span>;

<span class="k">class</span> <span class="t">HopperTest</span>
{
    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">newHopperIsEmpty</span>()
    {
        <span class="t">Hopper</span> hopper = <span class="k">new</span> <span class="t">Hopper</span>(<span class="n">2</span>);
        <span class="me">assertEquals</span>(<span class="n">0</span>, hopper.<span class="me">getCount</span>());
        <span class="me">assertFalse</span>(hopper.<span class="me">isFull</span>());
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">secondPieceFillsATwoPieceHopper</span>()
    {
        <span class="t">Hopper</span> hopper = <span class="k">new</span> <span class="t">Hopper</span>(<span class="n">2</span>);
        <span class="me">assertTrue</span>(hopper.<span class="me">add</span>());
        <span class="me">assertTrue</span>(hopper.<span class="me">add</span>());
        <span class="me">assertTrue</span>(hopper.<span class="me">isFull</span>());
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">fullHopperRejectsAnotherPiece</span>()
    {
        <span class="t">Hopper</span> hopper = <span class="k">new</span> <span class="t">Hopper</span>(<span class="n">1</span>);
        hopper.<span class="me">add</span>();
        <span class="me">assertFalse</span>(hopper.<span class="me">add</span>());
        <span class="me">assertEquals</span>(<span class="n">1</span>, hopper.<span class="me">getCount</span>());
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">zeroCapacityIsRejected</span>()
    {
        <span class="t">IllegalArgumentException</span> error =
            <span class="me">assertThrows</span>(<span class="t">IllegalArgumentException</span>.<span class="k">class</span>, () -&gt; <span class="k">new</span> <span class="t">Hopper</span>(<span class="n">0</span>));
        <span class="me">assertEquals</span>(<span class="s">"capacity must be at least 1"</span>, error.<span class="me">getMessage</span>());
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">fullHopperReportsEverything</span>()
    {
        <span class="t">Hopper</span> hopper = <span class="k">new</span> <span class="t">Hopper</span>(<span class="n">1</span>);
        hopper.<span class="me">add</span>();
        <span class="me">assertAll</span>(
            () -&gt; <span class="me">assertEquals</span>(<span class="n">1</span>, hopper.<span class="me">getCount</span>()),
            () -&gt; <span class="me">assertTrue</span>(hopper.<span class="me">isFull</span>()));
    }
}</code></pre>''',
        "speak": "And tests that use most of the toolbox. A new hopper is empty. The second piece fills a two-piece hopper. A full hopper rejects another piece and its count doesn't change. Zero capacity throws, and assertThrows lets us check the message. The last test uses assertAll to check two things and report both failures. Each test reads like a sentence about the hopper.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading Failures</h2><ul>
      <li><span class="num">1</span><span>assertTrue on an empty hopper: expected true but was false</span></li>
      <li><span class="num">2</span><span>assertThrows with nothing thrown: Expected IllegalArgumentException to be thrown, but nothing was thrown</span></li>
      <li><span class="num">3</span><span>assertAll with two failures: Multiple Failures (2 failures)</span></li>
      <li><span class="num">4</span><span>Use the most specific check: assertEquals shows both values</span></li>
    </ul></div>''',
        "speak": "JUnit's failure messages are short and specific. A failed assertTrue says expected true but was false. An assertThrows on code that doesn't throw says the exception was expected, but nothing was thrown. And assertAll with two failing checks reports Multiple Failures, followed by both messages. Use the most specific check you can. assertEquals shows both values, while assertTrue shows only true and false.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Only running tests when something looks wrong: run before every commit</span></li>
      <li><span class="num">2</span><span>No test lines? Gradle said UP-TO-DATE: use cleanTest</span></li>
      <li><span class="num">3</span><span>Ignoring a failed test or turning tests off to get a deploy through</span></li>
      <li><span class="num">4</span><span>Not testing that errors happen: use assertThrows</span></li>
      <li><span class="num">5</span><span>Several assertEquals in a row hide later failures: use assertAll</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Run the tests after every change, before you commit, not only when something looks wrong. If no test lines appear, Gradle probably skipped them. Don't ignore a failed test, or turn tests off, to get a deploy through. If a method should reject bad input, test it with assertThrows. And several assertEquals in a row hide later failures, so use assertAll or split the tests.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Test Robot Code, or gradlew test, runs every test on your laptop</span></li>
      <li><span class="num">2</span><span>Read PASSED or FAILED, then expected and but was</span></li>
      <li><span class="num">3</span><span>HTML report: build/reports/tests/test/index.html</span></li>
      <li><span class="num">4</span><span>Tests run on build and deploy; ask a mentor before changing that</span></li>
      <li><span class="num">5</span><span>The toolbox: assertEquals, assertTrue, assertFalse, assertNull, assertNotNull, assertThrows, assertAll</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Test Robot Code, or gradlew test, runs every test on your laptop. Each test prints PASSED or FAILED, so read the test name and the expected and but was values first. JUnit writes an HTML report. Gradle runs tests on every build and deploy, and failing tests fail the build. And you now have the whole toolbox of assertions.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Run gradlew cleanTest test and open the HTML report</span></li>
      <li><span class="num">2</span><span>Add Hopper and HopperTest; all five pass</span></li>
      <li><span class="num">3</span><span>Break add() on purpose, then put it back</span></li>
      <li><span class="num">4</span><span>Add your own test and run it with the filter</span></li>
    </ul></div>''',
        "speak": "The lesson page has steps to try on your own laptop. Run the tests from a terminal and open the HTML report in a browser. Add the hopper classes and run the five tests. Break the add method on purpose, read which tests failed, and put the code back. Then add a test of your own and run it with the filter.",
    },
]
