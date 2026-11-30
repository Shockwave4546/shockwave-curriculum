BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 32 &middot; Unit Testing</div>
      <h1>Testing Pure Logic</h1>
      <p class="scr-sub">The easiest code to test.</p>
    </div>''',
        "speak": "The easiest code to test takes values in and gives values out, with nothing else involved: no motor, no sensor, no scheduler. That's called pure logic, and a surprising amount of a robot program is made of it. Start here. These tests are short, they run in a blink, and they catch the mistakes that hide best.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Counts as Pure Logic</h2><ul>
      <li><span class="num">1</span><span>Unit conversions: rotations to meters, degrees to radians, RPM to radians per second</span></li>
      <li><span class="num">2</span><span>Input shaping: deadbands, squaring a joystick value, limiting change</span></li>
      <li><span class="num">3</span><span>Geometry math: distance to a target, wrapping an angle</span></li>
      <li><span class="num">4</span><span>State logic: current state plus an input gives the next state (Lesson 25.4)</span></li>
      <li><span class="num">5</span><span>Small bookkeeping classes: a counter, a timer, a hopper</span></li>
      <li><span class="num">6</span><span>If a method needs a real motor, it is not pure (Lesson 32.4)</span></li>
    </ul></div>''',
        "speak": "The answer depends only on what you pass in. On a robot that includes unit conversions, like wheel rotations to meters. Input shaping, like deadbands. Geometry math, like the distance to a target. State logic, where the current state and an input give the next state, as in the state machine of Lesson twenty-five point four. And small bookkeeping classes, like a counter or a hopper. If a method needs a real motor, it isn't pure. Lesson 32.4 covers those.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Choose Inputs That Catch Mistakes</h2><ul>
      <li><span class="num">1</span><span>A typical value</span></li>
      <li><span class="num">2</span><span>Zero</span></li>
      <li><span class="num">3</span><span>A negative value</span></li>
      <li><span class="num">4</span><span>The boundary: the exact value where behavior changes</span></li>
      <li><span class="num">5</span><span>The boundary is where &lt; and &lt;= get mixed up</span></li>
    </ul></div>''',
        "speak": "One test with one friendly input proves little. Good tests probe the places where code goes wrong. A typical value. Zero. A negative value. And the boundary, the exact value where behavior changes. The boundary is where less-than and less-than-or-equal get mixed up. For the deadband, a value exactly equal to the threshold isn't smaller than it, so the code lets it through. A test for that makes the decision official.",
    },
    {
        "screen": '''<h2 class="scr-h2">Testing the Deadband</h2>
<pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertEquals;

<span class="k">import</span> org.junit.jupiter.api.<span class="t">Test</span>;

<span class="k">class</span> <span class="t">DeadbandTest</span>
{
    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">smallStickNoiseBecomesZero</span>()
    {
        <span class="t">double</span> result = <span class="t">Deadband</span>.<span class="me">apply</span>(<span class="n">0.03</span>, <span class="n">0.05</span>);
        <span class="me">assertEquals</span>(<span class="n">0.0</span>, result);
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">smallNegativeNoiseBecomesZero</span>()
    {
        <span class="me">assertEquals</span>(<span class="n">0.0</span>, <span class="t">Deadband</span>.<span class="me">apply</span>(-<span class="n">0.03</span>, <span class="n">0.05</span>));
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">valueExactlyAtThresholdPassesThrough</span>()
    {
        <span class="me">assertEquals</span>(<span class="n">0.05</span>, <span class="t">Deadband</span>.<span class="me">apply</span>(<span class="n">0.05</span>, <span class="n">0.05</span>));
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">largeValuePassesThrough</span>()
    {
        <span class="me">assertEquals</span>(<span class="n">0.8</span>, <span class="t">Deadband</span>.<span class="me">apply</span>(<span class="n">0.8</span>, <span class="n">0.05</span>));
    }
}</code></pre>''',
        "speak": "Here's the deadband test class, grown to four tests. Small noise becomes zero. Small negative noise becomes zero. A value exactly at the threshold passes through. A large value passes through. Each name states one rule, so when a teammate changes the deadband and a test fails, they know right away which rule they changed, and can decide whether the rule or the test should be updated.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Many Inputs, One Test</h2><ul>
      <li><span class="num">1</span><span>Parameterized test: one method run once per row of a table</span></li>
      <li><span class="num">2</span><span>@ParameterizedTest instead of @Test, plus a source of rows</span></li>
      <li><span class="num">3</span><span>@CsvSource: each string is one row of comma-separated values</span></li>
      <li><span class="num">4</span><span>Each row is reported as its own result</span></li>
      <li><span class="num">5</span><span>Expected values come from hand math, never from the code under test</span></li>
    </ul></div>''',
        "speak": "Unit conversions need many cases, and copying a test ten times is tedious. A parameterized test runs one method once for each row of a table. It uses ParameterizedTest instead of Test, plus a source of rows. The simplest source is CsvSource, where each string is one row of comma-separated values that become the method's parameters. Each row is reported as its own result. Take expected values from hand math, never from running the code under test.",
    },
    {
        "screen": '''<h2 class="scr-h2">A Parameterized Test</h2>
<pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertEquals;

<span class="k">import</span> org.junit.jupiter.api.<span class="t">Test</span>;
<span class="k">import</span> org.junit.jupiter.params.<span class="t">ParameterizedTest</span>;
<span class="k">import</span> org.junit.jupiter.params.provider.<span class="t">CsvSource</span>;

<span class="k">class</span> <span class="t">DriveMathTest</span>
{
    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">oneRotationOfFourInchWheel</span>()
    {
        <span class="t">double</span> meters = <span class="t">DriveMath</span>.<span class="me">rotationsToMeters</span>(<span class="n">1.0</span>, <span class="n">0.1016</span>);
        <span class="me">assertEquals</span>(<span class="n">0.3192</span>, meters, <span class="n">0.001</span>);
    }

    <span class="k">@ParameterizedTest</span>
    <span class="k">@CsvSource</span>({<span class="s">"0.0, 0.0"</span>, <span class="s">"1.0, 0.3192"</span>, <span class="s">"2.0, 0.6384"</span>})
    <span class="k">void</span> <span class="me">rotationsToMetersMatchesHandMath</span>(<span class="t">double</span> rotations, <span class="t">double</span> expectedMeters)
    {
        <span class="me">assertEquals</span>(expectedMeters, <span class="t">DriveMath</span>.<span class="me">rotationsToMeters</span>(rotations, <span class="n">0.1016</span>), <span class="n">0.001</span>);
    }
}</code></pre>''',
        "speak": "Here's the drive math test. The first test is the one from Lesson 32.1. The second is parameterized, with three rows: zero rotations gives zero meters, one gives point three one nine two, two gives point six three eight four. JUnit converts each row's text to doubles. The parameterized support comes with the library the W P I lib template already uses, so there's nothing to add.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Clean Slate for Every Test</h2><ul>
      <li><span class="num">1</span><span>Tests must not affect each other</span></li>
      <li><span class="num">2</span><span>JUnit makes a new instance of the test class for every test method</span></li>
      <li><span class="num">3</span><span>@BeforeEach runs before each test: build the objects it needs</span></li>
      <li><span class="num">4</span><span>@AfterEach runs after each test: clean up</span></li>
    </ul></div>''',
        "speak": "Tests must not affect each other. If one test leaves a hopper half full, and the next assumes an empty one, you get failures that depend on which test ran first. JUnit helps in two ways. It creates a new instance of your test class for every test method, so fields start fresh. And it gives you methods that run around every test. BeforeEach runs before each test, to build what the tests need. AfterEach runs after each test, to clean up.",
    },
    {
        "screen": '''<h2 class="scr-h2">Hopper Tests with @BeforeEach</h2>
<pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertEquals;
<span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertFalse;
<span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertTrue;

<span class="k">import</span> org.junit.jupiter.api.<span class="t">BeforeEach</span>;
<span class="k">import</span> org.junit.jupiter.api.<span class="t">Test</span>;

<span class="k">class</span> <span class="t">HopperTest</span>
{
    <span class="k">private</span> <span class="t">Hopper</span> hopper;

    <span class="k">@BeforeEach</span>
    <span class="k">void</span> <span class="me">setUp</span>()
    {
        hopper = <span class="k">new</span> <span class="t">Hopper</span>(<span class="n">2</span>);
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">startsEmpty</span>()
    {
        <span class="me">assertEquals</span>(<span class="n">0</span>, hopper.<span class="me">getCount</span>());
        <span class="me">assertFalse</span>(hopper.<span class="me">isFull</span>());
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">secondPieceFillsIt</span>()
    {
        hopper.<span class="me">add</span>();
        hopper.<span class="me">add</span>();
        <span class="me">assertTrue</span>(hopper.<span class="me">isFull</span>());
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">thirdPieceIsRejected</span>()
    {
        hopper.<span class="me">add</span>();
        hopper.<span class="me">add</span>();
        <span class="me">assertFalse</span>(hopper.<span class="me">add</span>());
        <span class="me">assertEquals</span>(<span class="n">2</span>, hopper.<span class="me">getCount</span>());
    }
}</code></pre>''',
        "speak": "Here's the hopper tested with a fresh hopper every time. The setup method, marked BeforeEach, builds a two-piece hopper. The setup lives in one place, and each test begins with an empty hopper. If a test needs something different, such as a capacity of one, it can build its own.",
    },
    {
        "screen": '''<h2 class="scr-h2">Static State: MatchStats</h2>
<pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">MatchStats</span>
{
    <span class="k">private</span> <span class="k">static</span> <span class="t">int</span> piecesScored = <span class="n">0</span>;

    <span class="k">public</span> <span class="k">static</span> <span class="k">void</span> <span class="me">addPiece</span>()
    {
        piecesScored++;
    }

    <span class="k">public</span> <span class="k">static</span> <span class="t">int</span> <span class="me">getPiecesScored</span>()
    {
        <span class="k">return</span> piecesScored;
    }

    <span class="k">public</span> <span class="k">static</span> <span class="k">void</span> <span class="me">reset</span>()
    {
        piecesScored = <span class="n">0</span>;
    }
}</code></pre>''',
        "speak": "Fields are fresh for each test, but static state belongs to the class, not to a test object, and it is not reset. Here's a class that counts the pieces scored in a match, using a static counter. It has a way to add a piece, a getter, and a reset method.",
    },
    {
        "screen": '''<h2 class="scr-h2">Resetting with @AfterEach</h2>
<pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertEquals;

<span class="k">import</span> org.junit.jupiter.api.<span class="t">AfterEach</span>;
<span class="k">import</span> org.junit.jupiter.api.<span class="t">Test</span>;

<span class="k">class</span> <span class="t">MatchStatsTest</span>
{
    <span class="k">@AfterEach</span>
    <span class="k">void</span> <span class="me">tearDown</span>()
    {
        <span class="t">MatchStats</span>.<span class="me">reset</span>();
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">countsOnePiece</span>()
    {
        <span class="t">MatchStats</span>.<span class="me">addPiece</span>();
        <span class="me">assertEquals</span>(<span class="n">1</span>, <span class="t">MatchStats</span>.<span class="me">getPiecesScored</span>());
    }

    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">startsAtZero</span>()
    {
        <span class="me">assertEquals</span>(<span class="n">0</span>, <span class="t">MatchStats</span>.<span class="me">getPiecesScored</span>());
    }
}</code></pre>''',
        "speak": "Its tests reset the counter after each test, so a test that counts a piece can't leak into the next one. AfterEach is also where you close anything you opened, such as simulated hardware. Lesson 32.4 does that. Often the best fix is to avoid static state in the code you write, so there's nothing to reset.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Testing only the friendly case</span></li>
      <li><span class="num">2</span><span>Computing the expected value with the code under test</span></li>
      <li><span class="num">3</span><span>Tests that depend on each other</span></li>
      <li><span class="num">4</span><span>Leaving static state behind</span></li>
      <li><span class="num">5</span><span>Building one object and reusing it in every test</span></li>
    </ul></div>''',
        "speak": "Pitfalls. Testing only the friendly case lets a wrong boundary slip by. Computing the expected value with the code under test always passes, so work it out by hand. Tests that depend on each other fail at a bad moment, so build what each test needs in BeforeEach. Static fields are not reset between tests, so reset them in AfterEach. And don't share one object across tests, because it keeps whatever the last test did.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Pure logic takes values in and gives values out: easiest and fastest to test</span></li>
      <li><span class="num">2</span><span>Test typical, zero, negative, and the boundary</span></li>
      <li><span class="num">3</span><span>@ParameterizedTest with @CsvSource runs one test per row</span></li>
      <li><span class="num">4</span><span>@BeforeEach builds fresh objects; @AfterEach cleans up</span></li>
      <li><span class="num">5</span><span>static state is shared and not reset: reset it in @AfterEach</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Pure logic is the easiest and fastest code to test. Test a typical value, zero, a negative value, and the boundary. ParameterizedTest with CsvSource runs one test per row of a table. BeforeEach builds fresh objects, and AfterEach cleans up. And static state is shared by all tests and not reset for you, so reset it in AfterEach.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Use the four-test DeadbandTest; change &lt; to &lt;= and watch the boundary test fail</span></li>
      <li><span class="num">2</span><span>Add DriveMathTest and see three extra results</span></li>
      <li><span class="num">3</span><span>Add a row for 10 rotations, worked out by hand</span></li>
      <li><span class="num">4</span><span>Use @BeforeEach in HopperTest, then remove its body line and see the failure</span></li>
    </ul></div>''',
        "speak": "The lesson page has steps to try on your own laptop. Run the four deadband tests, then change less-than to less-than-or-equal and watch the boundary test fail. Add the drive math test and see three extra results. Add a row of your own, worked out by hand. Finally, use BeforeEach in the hopper tests, then delete its body line to see what a missing setup looks like.",
    },
]
