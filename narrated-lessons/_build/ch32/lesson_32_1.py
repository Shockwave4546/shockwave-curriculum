BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 32 &middot; Unit Testing</div>
      <h1>Why Test?</h1>
      <p class="scr-sub">Prove your code works without the robot.</p>
    </div>''',
        "speak": "The robot is the scarcest thing your team owns. It's in pieces half the week, and when it's ready, everybody wants it at once. This chapter is about proving your code works without the robot, using small programs that check your code automatically. They're called unit tests, and they're how you change code in January and know by lunch whether the October code still works.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Unit Test Is</h2><ul>
      <li><span class="num">1</span><span>A unit is one small piece of your program: a method or a small class</span></li>
      <li><span class="num">2</span><span>A unit test calls that piece with an input you chose</span></li>
      <li><span class="num">3</span><span>It checks that the result is the one you expected</span></li>
      <li><span class="num">4</span><span>The test passes or fails by itself, in a fraction of a second</span></li>
      <li><span class="num">5</span><span>A group of tests run together is a test suite</span></li>
    </ul></div>''',
        "speak": "A unit is one small piece of your program, like a method or a small class. A unit test is a small program that calls that piece with an input you chose, and checks that the result is the one you expected. It either passes or fails, by itself, in a fraction of a second. A group of tests you run together is a test suite. Nobody has to wire, enable, or watch a robot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Robot Teams Test</h2><ul>
      <li><span class="num">1</span><span>Find breakage fast: a test that passed Tuesday and fails Thursday tells you right away</span></li>
      <li><span class="num">2</span><span>No hardware needed, so anyone can check their work while the robot is busy</span></li>
      <li><span class="num">3</span><span>Clean up code with confidence</span></li>
      <li><span class="num">4</span><span>Pull requests can be checked automatically (Lesson 32.4)</span></li>
      <li><span class="num">5</span><span>Limit: tests prove your logic, not your gearbox</span></li>
    </ul></div>''',
        "speak": "Tests find breakage fast. In Chapter 29 you asked who changed it. A test that passed on Tuesday and fails on Thursday answers that the moment you run it. Tests need no hardware, so anyone can check their work while the robot is busy. They let you tidy code with confidence, and pull requests can be checked automatically. But tests prove only your logic. They can't tell you a gearbox is too weak, so the robot still needs real testing.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">JUnit 5 and Where Tests Live</h2><ul>
      <li><span class="num">1</span><span>JUnit 5 is already in Java robot projects; the 2027 template uses 5.10.1</span></li>
      <li><span class="num">2</span><span>Tests go in src/test/java, which mirrors src/main/java</span></li>
      <li><span class="num">3</span><span>Deadband.java in src/main/java/frc/robot gets DeadbandTest.java in src/test/java/frc/robot</span></li>
      <li><span class="num">4</span><span>A test class is named after the class it tests, plus Test</span></li>
      <li><span class="num">5</span><span>Tests in the wrong folder fail to compile</span></li>
    </ul></div>''',
        "speak": "Java robot projects come with a test library already available, JUnit 5. JUnit finds the tests in your project, runs them, and reports which passed. You install nothing. Tests don't go next to your robot code. They go in their own folder, source, test, java, which mirrors the main folder, in the same package. By convention, a test class is named after the class it tests, with Test on the end. Code outside that folder can't use JUnit, and won't compile.",
    },
    {
        "screen": '''<pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Deadband</span>
{
    <span class="k">public</span> <span class="k">static</span> <span class="t">double</span> <span class="me">apply</span>(<span class="t">double</span> value, <span class="t">double</span> threshold)
    {
        <span class="k">if</span> (<span class="t">Math</span>.<span class="me">abs</span>(value) &lt; threshold)
        {
            <span class="k">return</span> <span class="n">0.0</span>;
        }
        <span class="k">return</span> value;
    }
}</code></pre>''',
        "speak": "Here's a tiny class to test. A joystick you aren't touching still reports a small number like zero point zero three. A deadband turns values that small into exactly zero, so the robot doesn't creep. If the absolute value is below the threshold, it returns zero. Otherwise it returns the value unchanged.",
    },
    {
        "screen": '''<pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertEquals;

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
    <span class="k">void</span> <span class="me">largeValuePassesThrough</span>()
    {
        <span class="me">assertEquals</span>(<span class="n">0.8</span>, <span class="t">Deadband</span>.<span class="me">apply</span>(<span class="n">0.8</span>, <span class="n">0.05</span>));
    }
}</code></pre>''',
        "speak": "And here's its test class. Each test has the at Test label, which tells JUnit to run that method. The first calls apply with zero point zero three and a threshold of zero point zero five, and asserts the result is zero. The second checks that a large value, point eight, passes through untouched.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading a Test</h2><ul>
      <li><span class="num">1</span><span>import org.junit.jupiter.api.Test brings in the @Test annotation</span></li>
      <li><span class="num">2</span><span>The static import brings in assertEquals, so you skip typing Assertions first</span></li>
      <li><span class="num">3</span><span>@Test marks a test method: no parameters, returns nothing, not private</span></li>
      <li><span class="num">4</span><span>The name says what the test proves</span></li>
      <li><span class="num">5</span><span>Arrange, act, assert, and test one behavior per method</span></li>
    </ul></div>''',
        "speak": "Read it from the top. The Test import brings in the at Test annotation, a label that tells a tool something about the code under it. The static import brings in assertEquals so you can use it by name. A test method takes no parameters, returns nothing, and must not be private. Name it for what it proves. Every test has three steps: arrange the inputs, act by calling your code, and assert the result. Test one behavior per method.",
    },
    {
        "screen": '''<h2 class="scr-h2">Expected First, Actual Second</h2>
<pre class="code"><code><span class="me">assertEquals</span>(expected, actual);</code></pre>
<pre class="code"><code>expected: &lt;0.0&gt; but was: &lt;0.03&gt;</code></pre>''',
        "speak": "An assertion is a check that fails the test when it isn't true. In assertEquals, expected is the answer you know is right, and actual is what your code gave back. Put them in that order, because JUnit uses it in the failure message. If someone breaks Deadband, the test fails with this message: expected zero point zero, but was zero point zero three. That reads exactly right.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Order Matters</h2><ul>
      <li><span class="num">1</span><span>Swap the arguments and the message says expected 0.03 but was 0.0</span></li>
      <li><span class="num">2</span><span>That sends you looking at the wrong value</span></li>
      <li><span class="num">3</span><span>A test passes if it finishes with no failed assertion</span></li>
      <li><span class="num">4</span><span>The first failed assertion stops the test; later ones never run</span></li>
    </ul></div>''',
        "speak": "If you swap the two arguments, the message says expected zero point zero three but was zero point zero, which sends you looking at the wrong value. A test passes if it finishes with no failed assertion. And if a test has several assertions, the first failure stops it, so the later ones never run.",
    },
    {
        "screen": '''<h2 class="scr-h2">Comparing Doubles: the Delta</h2>
<pre class="code"><code><span class="me">assertEquals</span>(<span class="n">0.3</span>, <span class="n">0.1</span> + <span class="n">0.2</span>);</code></pre>
<pre class="code"><code>expected: &lt;0.3&gt; but was: &lt;0.30000000000000004&gt;</code></pre>''',
        "speak": "Numbers like zero point one can't be stored exactly in a double, so results are often a hair off. This line fails, even though the two numbers are equal for every practical purpose. The message shows the actual value is zero point three, followed by a long tail of zeros and a four at the end. For doubles, you need a third argument.",
    },
    {
        "screen": '''<pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">DriveMath</span>
{
    <span class="k">public</span> <span class="k">static</span> <span class="t">double</span> <span class="me">rotationsToMeters</span>(<span class="t">double</span> rotations, <span class="t">double</span> wheelDiameterMeters)
    {
        <span class="k">return</span> rotations * <span class="t">Math</span>.PI * wheelDiameterMeters;
    }
}</code></pre>''',
        "speak": "That third argument is the delta: how far apart the two numbers may be and still count as equal. Here's a class that turns wheel rotations into meters. One turn of a wheel rolls pi times its diameter.",
    },
    {
        "screen": '''<pre class="code"><code><span class="k">import</span> <span class="k">static</span> org.junit.jupiter.api.<span class="t">Assertions</span>.assertEquals;

<span class="k">import</span> org.junit.jupiter.api.<span class="t">Test</span>;

<span class="k">class</span> <span class="t">DriveMathTest</span>
{
    <span class="k">@Test</span>
    <span class="k">void</span> <span class="me">oneRotationOfFourInchWheel</span>()
    {
        <span class="t">double</span> meters = <span class="t">DriveMath</span>.<span class="me">rotationsToMeters</span>(<span class="n">1.0</span>, <span class="n">0.1016</span>);
        <span class="me">assertEquals</span>(<span class="n">0.3192</span>, meters, <span class="n">0.001</span>);
    }
}</code></pre>''',
        "speak": "And a test for a four-inch wheel, zero point one oh one six meters across, where one turn is about zero point three one nine two meters. The third argument, point zero zero one, is the delta. The test passes if the answer is within that of the expected value.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Choosing a Delta</h2><ul>
      <li><span class="num">1</span><span>Small enough to catch a real mistake</span></li>
      <li><span class="num">2</span><span>Big enough to ignore rounding</span></li>
      <li><span class="num">3</span><span>Without a delta, this test fails with a long decimal tail</span></li>
    </ul></div>''',
        "speak": "Choose a delta small enough to catch a real mistake, and big enough to ignore rounding. Without the delta, this same test fails, because the actual value is a long decimal that doesn't exactly match point three one nine two.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Swapping expected and actual</span></li>
      <li><span class="num">2</span><span>Comparing doubles without a delta</span></li>
      <li><span class="num">3</span><span>Putting tests in src/main/java</span></li>
      <li><span class="num">4</span><span>A test with no assertion passes whatever the code does</span></li>
      <li><span class="num">5</span><span>Several behaviors in one method hide which one broke</span></li>
    </ul></div>''',
        "speak": "Watch for these pitfalls. Swapping expected and actual wastes time with a misleading message. Comparing doubles without a delta fails for no good reason. Tests in the main folder fail to compile. A test with no assertion passes whatever your code does, so every test needs at least one. And testing several behaviors in one method hides which one broke.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A unit test calls one piece of code with a known input and checks the result</span></li>
      <li><span class="num">2</span><span>JUnit 5 comes with the project; tests live in src/test/java</span></li>
      <li><span class="num">3</span><span>A test is a @Test method: arrange, act, assert</span></li>
      <li><span class="num">4</span><span>assertEquals(expected, actual), plus a delta for doubles</span></li>
      <li><span class="num">5</span><span>Tests prove your logic, not your mechanism</span></li>
    </ul></div>''',
        "speak": "To sum up. A unit test calls one piece of your code with a known input and checks the result. JUnit 5 comes with the project, and tests live in the test folder. A test is a method marked at Test that arranges, acts, and asserts. assertEquals takes the known-good answer first, with a delta for doubles. And tests prove your logic, not your mechanism.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add Deadband.java and DeadbandTest.java to a WPILib project</span></li>
      <li><span class="num">2</span><span>Run WPILib: Test Robot Code: both tests PASSED</span></li>
      <li><span class="num">3</span><span>Change &lt; to &gt; and watch both FAIL</span></li>
      <li><span class="num">4</span><span>Put it back, then add a test for a negative input</span></li>
    </ul></div>''',
        "speak": "The lesson page has steps to try on your own laptop, in a WPILib project. Create Deadband and its test, run the tests, and watch both pass. Then break the code on purpose, see the failure message, put the code back, and add a test for a negative input.",
    },
]
