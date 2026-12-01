BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 36 &middot; NetworkTables</div>
      <h1>Publishers and Subscribers</h1>
      <p class="scr-sub">The Java code, in robot-program shape.</p>
    </div>''',
        "speak": 'Lesson 36.1 explained the idea: publishers write to topics, subscribers read them. This lesson shows the Java code, in the shape it takes in a robot program. Create the objects once, keep them in fields, and use them every loop. This is lesson 36.2.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>Publishing a value</span></li>
      <li><span class="num">2</span><span>Subscribing, and the default value</span></li>
      <li><span class="num">3</span><span>Noticing a change</span></li>
      <li><span class="num">4</span><span>Entries</span></li>
      <li><span class="num">5</span><span>Options, and where the code goes</span></li>
    </ul></div>''',
        "speak": "Here's the plan. Publishing a value. Subscribing, and why the default value matters. Noticing a change. Entries, which do both. Then two useful options, and where all of this goes in a robot project.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Chain</h2><ul>
      <li><span class="num">1</span><span>instance</span></li>
      <li><span class="num">2</span><span>table</span></li>
      <li><span class="num">3</span><span>topic</span></li>
      <li><span class="num">4</span><span>publisher</span></li>
    </ul></div>''',
        "speak": "A publisher comes from a topic, and a topic comes from a table. The chain is always the same: instance, table, topic, publisher. Here is a small class that publishes a shooter's speed and whether it is ready to shoot.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Imports</div>
    <pre class="code"><code><span class="k">import</span> org.wpilib.networktables.<span class="t">BooleanPublisher</span>;
<span class="k">import</span> org.wpilib.networktables.<span class="t">DoublePublisher</span>;
<span class="k">import</span> org.wpilib.networktables.<span class="t">NetworkTable</span>;
<span class="k">import</span> org.wpilib.networktables.<span class="t">NetworkTableInstance</span>;</code></pre>''',
        "speak": 'First, the imports. A double publisher, a boolean publisher, the Network Table class, and the Network Table Instance.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Publishing: ShooterTelemetry</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">ShooterTelemetry</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">DoublePublisher</span> rpmPub;
    <span class="k">private</span> <span class="k">final</span> <span class="t">BooleanPublisher</span> atSpeedPub;

    <span class="k">public</span> <span class="t">ShooterTelemetry</span>()
    {
        <span class="t">NetworkTable</span> table = <span class="t">NetworkTableInstance</span>.<span class="me">getDefault</span>().<span class="me">getTable</span>(<span class="s">"Shooter"</span>);
        rpmPub = table.<span class="me">getDoubleTopic</span>(<span class="s">"rpm"</span>).<span class="me">publish</span>();
        atSpeedPub = table.<span class="me">getBooleanTopic</span>(<span class="s">"atSpeed"</span>).<span class="me">publish</span>();
    }

    <span class="k">public</span> <span class="k">void</span> <span class="me">update</span>(<span class="k">double</span> rpm, <span class="k">boolean</span> atSpeed)
    {
        rpmPub.<span class="me">set</span>(rpm);
        atSpeedPub.<span class="me">set</span>(atSpeed);
    }
}</code></pre>''',
        "speak": 'The constructor runs once, when the robot program starts. It gets the Shooter table, then creates two publishers and stores them in fields. Publish is what creates the topic on the server, so slash Shooter slash R P M and slash Shooter slash at Speed exist from that moment. Update is called every loop, and calls set, which sends the new value.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Typed Publishers</h2><ul>
      <li><span class="num">1</span><span>getDoubleTopic gives a DoublePublisher</span></li>
      <li><span class="num">2</span><span>getBooleanTopic gives a BooleanPublisher</span></li>
      <li><span class="num">3</span><span>Also IntegerPublisher, StringPublisher, DoubleArrayPublisher</span></li>
      <li><span class="num">4</span><span>Wrong type: a compile error</span></li>
      <li><span class="num">5</span><span>setDefault(value) and close()</span></li>
    </ul></div>''',
        "speak": "The publisher's class name tells you its type. Double Publisher for get Double Topic, Boolean Publisher for get Boolean Topic, and so on. Because the type is in the class, passing a boolean to a Double Publisher does not compile. Set Default publishes a starting value, and close stops publishing, though a publisher you keep for the whole program never needs close.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Units Are Not in the Value</h2><ul>
      <li><span class="num">1</span><span>A number is just a number</span></li>
      <li><span class="num">2</span><span>Put the unit in the name: heightMeters</span></li>
      <li><span class="num">3</span><span>Convert a measure from Chapter 34 yourself</span></li>
      <li><span class="num">4</span><span>height.in(Meters)</span></li>
    </ul></div>''',
        "speak": 'Units are not part of a Network Tables value. Put the unit in the topic name, such as height Meters, and convert a measure from Chapter 34 yourself, for example height dot in Meters.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Subscribing: Imports</div>
    <pre class="code"><code><span class="k">import</span> org.wpilib.networktables.<span class="t">BooleanSubscriber</span>;
<span class="k">import</span> org.wpilib.networktables.<span class="t">DoubleSubscriber</span>;
<span class="k">import</span> org.wpilib.networktables.<span class="t">NetworkTable</span>;
<span class="k">import</span> org.wpilib.networktables.<span class="t">NetworkTableInstance</span>;</code></pre>''',
        "speak": 'A subscriber is created the same way, with subscribe and a default value. First the imports.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Subscribing: VisionInput</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">VisionInput</span>
{
    <span class="k">private</span> <span class="k">final</span> <span class="t">BooleanSubscriber</span> hasTargetSub;
    <span class="k">private</span> <span class="k">final</span> <span class="t">DoubleSubscriber</span> yawSub;

    <span class="k">public</span> <span class="t">VisionInput</span>()
    {
        <span class="t">NetworkTable</span> table = <span class="t">NetworkTableInstance</span>.<span class="me">getDefault</span>().<span class="me">getTable</span>(<span class="s">"vision"</span>);
        hasTargetSub = table.<span class="me">getBooleanTopic</span>(<span class="s">"hasTarget"</span>).<span class="me">subscribe</span>(<span class="k">false</span>);
        yawSub = table.<span class="me">getDoubleTopic</span>(<span class="s">"yawDegrees"</span>).<span class="me">subscribe</span>(<span class="n">0.0</span>);
    }

    <span class="k">public</span> <span class="k">boolean</span> <span class="me">hasTarget</span>()
    {
        <span class="k">return</span> hasTargetSub.<span class="me">get</span>();
    }

    <span class="k">public</span> <span class="k">double</span> <span class="me">getYawDegrees</span>()
    {
        <span class="k">return</span> yawSub.<span class="me">get</span>();
    }
}</code></pre>''',
        "speak": 'Subscribe takes the default value, false for the target flag and zero point zero for the yaw. Get returns the most recent value. If nothing has been published, it returns the default you gave.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Default Trap</h2><ul>
      <li><span class="num">1</span><span>Camera off: hasTarget() is false, yaw is 0.0</span></li>
      <li><span class="num">2</span><span>0.0 looks like "target straight ahead"</span></li>
      <li><span class="num">3</span><span>Check hasTarget() before reading yaw</span></li>
      <li><span class="num">4</span><span>Choose defaults that mean "no data"</span></li>
      <li><span class="num">5</span><span>exists(): is anyone publishing this topic?</span></li>
    </ul></div>''',
        "speak": 'That is why the default matters. If the camera program is off, has Target returns false and get Yaw Degrees returns zero. A yaw of zero looks like target straight ahead, so code that skips the flag would aim at nothing. Choose defaults that mean no data, and check the flag. A subscriber also has exists, which says whether anyone is publishing the topic. It does not prove the data is fresh.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Noticing a Change</div>
    <pre class="code"><code><span class="k">double</span> value = yawSub.<span class="me">get</span>();
<span class="k">if</span> (value != previousYaw)
{
    previousYaw = value;
    <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"yaw is now "</span> + value);
}</code></pre>''',
        "speak": 'Get always returns the latest value, not whether it is new. The simplest way to notice a change is to compare with the previous value in your loop. If the value differs, remember it and react.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading Every Change</div>
    <pre class="code"><code><span class="k">for</span> (<span class="k">double</span> yaw : yawSub.<span class="me">readQueueValues</span>())
{
    <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"new yaw "</span> + yaw);
}</code></pre>''',
        "speak": 'A subscriber can also hand you everything that changed since you last asked. Read Queue Values returns the new values in order, so a fast update cannot slip between two of your loops. Read Queue returns each value with its timestamp.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Queues and Atomic Reads</h2><ul>
      <li><span class="num">1</span><span>By default: only a few updates stored; newest value per batch</span></li>
      <li><span class="num">2</span><span>More: subscribe(0.0, PubSubOption.SEND_ALL, PubSubOption.pollStorage(20))</span></li>
      <li><span class="num">3</span><span>getAtomic(): latest value plus its timestamp</span></li>
      <li><span class="num">4</span><span>Most robot code just needs get()</span></li>
    </ul></div>''',
        "speak": 'By default a subscriber stores only a few updates, and the network sends only the newest value in each batch. Ask for more with options when you create the subscriber, as on screen. Get Atomic returns the latest value together with its timestamp. Most robot code just needs get.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Entries</div>
    <pre class="code"><code><span class="t">DoubleEntry</span> targetRpm = table.<span class="me">getDoubleTopic</span>(<span class="s">"targetRpm"</span>).<span class="me">getEntry</span>(<span class="n">3000.0</span>);

targetRpm.<span class="me">set</span>(<span class="n">3200.0</span>);
<span class="k">double</span> rpm = targetRpm.<span class="me">get</span>();</code></pre>''',
        "speak": 'An entry is a subscriber and a publisher on one topic. Use it when your program both sets and reads a value. The subscriber half is active from the start. The publisher half is created the first time you call set or set Default, and unpublish stops publishing while keeping the subscriber.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Options Worth Knowing</h2><ul>
      <li><span class="num">1</span><span>Default: only changes are sent</span></li>
      <li><span class="num">2</span><span>PubSubOption.KEEP_DUPLICATES sends every set</span></li>
      <li><span class="num">3</span><span>Batched: about every 0.1 seconds</span></li>
      <li><span class="num">4</span><span>A value set at 50 Hz reaches a dashboard about 10 times a second</span></li>
      <li><span class="num">5</span><span>PubSubOption.periodic(seconds) changes it</span></li>
    </ul></div>''',
        "speak": 'Two options are worth knowing now. By default only changes are sent, so setting the same value fifty times a second sends it once. Keep Duplicates sends every set, which you need only if a repeated value has meaning. And updates are batched about every tenth of a second, so a value set at fifty hertz reaches a dashboard about ten times a second. That is plenty for a human. Periodic changes it.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Where the Code Goes</div>
    <pre class="code"><code><span class="k">public</span> <span class="k">class</span> <span class="t">Robot</span> <span class="k">extends</span> <span class="t">OpModeRobot</span>
{
    <span class="k">final</span> <span class="t">ShooterTelemetry</span> shooterTelemetry = <span class="k">new</span> <span class="t">ShooterTelemetry</span>();
    <span class="k">final</span> <span class="t">VisionInput</span> vision = <span class="k">new</span> <span class="t">VisionInput</span>();

    @<span class="t">Override</span>
    <span class="k">public</span> <span class="k">void</span> <span class="me">robotPeriodic</span>()
    {
        <span class="t">Scheduler</span>.<span class="me">getDefault</span>().<span class="me">run</span>();
        shooterTelemetry.<span class="me">update</span>(<span class="me">shooterRpm</span>(), <span class="me">shooterAtSpeed</span>());
    }
}</code></pre>''',
        "speak": 'In a robot project, create publishers and subscribers once, in a constructor or a field initializer, and use them from the loop. With the Op Mode Robot template from lesson 25.7, the shooter telemetry and the vision input are fields. Robot periodic runs the scheduler, then updates the telemetry. The Robot class is built once at startup, so the publishers live for the whole program, and the server is already running.',
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Creating a publisher every loop</li>
      <li><span class="check">!</span>Letting the object go out of scope</li>
      <li><span class="check">!</span>Trusting the default value</li>
      <li><span class="check">!</span>Using the wrong type</li>
      <li><span class="check">!</span>Expecting every set to be sent</li>
      <li><span class="check">!</span>Ignoring the unit</li>
    </ul></div>''',
        "speak": 'Six pitfalls. Creating a publisher every loop; create it once in a field. Letting a publisher or subscriber go out of scope. Trusting the default value, which cannot tell you nothing was published. Using the wrong type, such as an integer topic read by a Double Subscriber. Expecting every set to be sent, when duplicates are dropped and updates are batched. And ignoring the unit.',
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>Build instance, table, topic, publisher once; keep it in a field.</li>
      <li><span class="check">&#10003;</span>Publisher and subscriber classes are typed, so a wrong type is a compile error.</li>
      <li><span class="check">&#10003;</span>subscribe(default) returns the default when nothing is published.</li>
      <li><span class="check">&#10003;</span>Compare with the previous value, or use readQueueValues(); getAtomic() adds a timestamp.</li>
      <li><span class="check">&#10003;</span>An entry is both; KEEP_DUPLICATES and periodic change how values are sent.</li>
    </ul></div>''',
        "speak": 'To recap. Build the chain once and keep the result in a field. The classes are typed, so a wrong type is a compile error. Subscribe returns the default when nothing is published, so choose a default that means no data. Detect changes by comparing, or read every change with read Queue Values. And an entry is a publisher and subscriber together.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add a counter publisher and subscriber to Robot.java</span></li>
      <li><span class="num">2</span><span>Publish loops in robotPeriodic(); print the subscriber every 50 loops</span></li>
      <li><span class="num">3</span><span>Run it: loops 0, loops 50, loops 100</span></li>
      <li><span class="num">4</span><span>Find Practice/loops in the NetworkTables window</span></li>
      <li><span class="num">5</span><span>Move publish() into the loop on purpose, then put it back</span></li>
    </ul></div>''',
        "speak": 'The lesson page has a checklist. You publish a counter in the Practice table and read it back in the same program. Run it, and the console prints loops zero, loops fifty, loops one hundred, about one line per second. Find the topic in the Network Tables window. Then move publish into robot periodic on purpose to see the pitfall, and put it back. Next up, lesson 36.3: dashboard inputs, choosers and struct topics.',
    },
]
