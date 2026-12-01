BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 36 &middot; NetworkTables</div>
      <h1>NetworkTables on the Network</h1>
      <p class="scr-sub">Servers, clients, and good habits.</p>
    </div>''',
        "speak": 'The first three lessons worked inside one robot program. But Network Tables exists to connect computers, so this lesson looks at the network side: who is the server, how a client finds it, and who is connected. It ends with the habits that keep Network Tables code fast and trustworthy on a real robot. This is lesson 36.4.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The robot program is the server</span></li>
      <li><span class="num">2</span><span>Clients: dashboards and coprocessors</span></li>
      <li><span class="num">3</span><span>Who is connected?</span></li>
      <li><span class="num">4</span><span>Best practices</span></li>
    </ul></div>''',
        "speak": "Here's the plan. The robot program as the server. Clients, meaning dashboards and coprocessors. How to see who is connected. And the best practices.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Robot Program Is the Server</h2><ul>
      <li><span class="num">1</span><span>WPILib starts the server on the default instance</span></li>
      <li><span class="num">2</span><span>Never call startServer() in robot code</span></li>
      <li><span class="num">3</span><span>Port: NetworkTableInstance.DEFAULT_PORT, which is 5810</span></li>
      <li><span class="num">4</span><span>Team 4546 Systemcore: 10.45.46.2</span></li>
      <li><span class="num">5</span><span>Simulation: clients connect to localhost</span></li>
    </ul></div>''',
        "speak": "When your robot program starts, W P I lib starts a Network Tables server on the default instance for you. That is why the code in lesson 36.2 needed no setup. You never call start Server in robot code. The server listens on one port, fifty eight ten, which clients use by default. The robot program is also at a known address. On team four five four six's network, the Systemcore is ten dot four five dot four six dot two. In simulation, clients connect to local host.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Coprocessor Client</div>
    <pre class="code"><code><span class="t">NetworkTableInstance</span> inst = <span class="t">NetworkTableInstance</span>.<span class="me">getDefault</span>();

<span class="t">DoubleSubscriber</span> yawSub = inst.<span class="me">getTable</span>(<span class="s">"vision"</span>).<span class="me">getDoubleTopic</span>(<span class="s">"yawDegrees"</span>).<span class="me">subscribe</span>(<span class="n">0.0</span>);

inst.<span class="me">startClient</span>(<span class="s">"vision-pi"</span>);
inst.<span class="me">setServerTeam</span>(<span class="s">"4546"</span>);</code></pre>''',
        "speak": 'A client connects to the server. Dashboards do this for you: you type the team number, or local host in simulation. A coprocessor program does it in code. Start Client gives it a name, which the server shows in its list of connections. Set Server Team tells it where the server is.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Finding the Server</h2><ul>
      <li><span class="num">1</span><span>setServerTeam("4546"): tries 10.TE.AM.2, and the USB and Wi-Fi addresses</span></li>
      <li><span class="num">2</span><span>setServer("hostname"): connect to a known address</span></li>
      <li><span class="num">3</span><span>startDSClient(): ask the Driver Station for the robot address</span></li>
      <li><span class="num">4</span><span>2026: startClient4; 2027: startClient</span></li>
      <li><span class="num">5</span><span>The team number is a String, not an int</span></li>
    </ul></div>''',
        "speak": "Set Server Team tries the robot's ten dot T E dot A M dot two address, here ten dot four five dot four six dot two, together with the addresses used over U S B and Wi-Fi. If you know the address, set Server connects directly. A program on the Driver Station laptop can call start D S Client. Two things changed from older guides. Start Client four is now start Client. And the team number is a String, in quotes, not an int.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Clients Use the Same Classes</h2><ul>
      <li><span class="num">1</span><span>No extra server setup for a client</span></li>
      <li><span class="num">2</span><span>A client does not need to know other clients</span></li>
      <li><span class="num">3</span><span>Everything from 36.1 to 36.3 works on both sides</span></li>
      <li><span class="num">4</span><span>A client outside a robot project needs the native libraries</span></li>
      <li><span class="num">5</span><span>Most teams use a camera program that already publishes</span></li>
    </ul></div>''',
        "speak": "The server needs no extra setup for a client, and the client needs no knowledge of other clients. Everything from lessons 36.1 to 36.3 works the same on both sides. A program that is only a client, outside a robot project, also needs W P I lib's native libraries on that computer. That is a project of its own, so most teams use a camera program that already publishes its results.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Is Anyone Connected?</div>
    <pre class="code"><code><span class="k">boolean</span> connected = inst.<span class="me">isConnected</span>();

<span class="k">for</span> (<span class="t">ConnectionInfo</span> connection : inst.<span class="me">getConnections</span>())
{
    <span class="t">System</span>.out.<span class="me">println</span>(connection.remoteId + <span class="s">" at "</span> + connection.remoteIp);
}</code></pre>''',
        "speak": 'The instance can tell you whether anyone is connected, and who. Is Connected returns a boolean. Get Connections returns one Connection Info for each connected client; on the robot it lists your dashboard and any coprocessor, with their ids and I P addresses.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Connection Listener</div>
    <pre class="code"><code>inst.<span class="me">addConnectionListener</span>(<span class="k">true</span>, event -&gt;
{
    <span class="k">if</span> (event.<span class="me">is</span>(<span class="t">NetworkTableEvent</span>.<span class="t">Kind</span>.CONNECTED))
    {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"Connected: "</span> + event.connInfo.remoteId);
    }
    <span class="k">else</span> <span class="k">if</span> (event.<span class="me">is</span>(<span class="t">NetworkTableEvent</span>.<span class="t">Kind</span>.DISCONNECTED))
    {
        <span class="t">System</span>.out.<span class="me">println</span>(<span class="s">"Disconnected: "</span> + event.connInfo.remoteId);
    }
});</code></pre>''',
        "speak": 'To be told when a client connects or disconnects, add a connection listener. The true asks to be told about connections that already exist. The event tells you whether it was a connect or a disconnect, and the connection info names the client.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Listeners Run on Another Thread</h2><ul>
      <li><span class="num">1</span><span>The function runs on a background thread, not your loop</span></li>
      <li><span class="num">2</span><span>Printing is fine</span></li>
      <li><span class="num">3</span><span>Changing a variable your loop uses: the threads can interfere</span></li>
      <li><span class="num">4</span><span>Use thread-safe tools such as AtomicBoolean</span></li>
      <li><span class="num">5</span><span>Or poll with get() and readQueueValues(): simplest and safest</span></li>
    </ul></div>''',
        "speak": 'Your listener function is called on a background thread, not in your robot loop. That is fine for printing. But if it changes a variable your loop also uses, the two threads can interfere. Use thread-safe tools such as Atomic Boolean, or avoid listeners and poll with get and read Queue Values in your loop. Polling is the simplest and safest. The same rule applies to listeners on values and topics.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Best Practices: Objects</h2><ul>
      <li><span class="num">1</span><span>Create once, use many times</span></li>
      <li><span class="num">2</span><span>Keep the objects alive, in fields</span></li>
      <li><span class="num">3</span><span>Pick safe defaults and check for data</span></li>
      <li><span class="num">4</span><span>Match types: publisher and subscriber must agree</span></li>
      <li><span class="num">5</span><span>Close what you create: NetworkTableInstance.create() needs close()</span></li>
    </ul></div>''',
        "speak": 'Best practices, part one. Create publishers, subscribers and tunables once, in a constructor or field. Keep them alive in fields. Pick safe defaults, so a rebooted camera means no target, not target at zero degrees. Match types. And close what you create: Network Table Instance dot create makes a separate instance, which you keep and close. Robot code should use the default instance.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Best Practices: Traffic and Names</h2><ul>
      <li><span class="num">1</span><span>Never loop waiting for a connection</span></li>
      <li><span class="num">2</span><span>Publish what someone will use</span></li>
      <li><span class="num">3</span><span>A few dozen values: cheap. Hundreds every loop: too much</span></li>
      <li><span class="num">4</span><span>Bulk data belongs in data logs</span></li>
      <li><span class="num">5</span><span>One table per mechanism; unit in the name</span></li>
      <li><span class="num">6</span><span>No clashes with /DriverStation, /Telemetry, /Tunables</span></li>
      <li><span class="num">7</span><span>Right tool: Telemetry, Tunables, or plain publishers</span></li>
    </ul></div>''',
        "speak": "Part two. Do not wait for a connection; the robot must run whether or not a dashboard is there. Publish what someone will use. A few dozen values are cheap, but hundreds every loop, or large arrays, use the shared radio link the robot needs for driving, so leave bulk data to data logs. Name things consistently: one table per mechanism, the unit in the name, and no clashes with W P I lib's tables. And use the right tool.",
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="check">!</span>Starting a second server</li>
      <li><span class="check">!</span>A client that never finds the server</li>
      <li><span class="check">!</span>Passing the team number as an int</li>
      <li><span class="check">!</span>Copying startClient4</li>
      <li><span class="check">!</span>Sharing data from a listener without protection</li>
      <li><span class="check">!</span>Trusting a value because it is there</li>
      <li><span class="check">!</span>Checking the wrong place</li>
    </ul></div>''',
        "speak": 'Seven pitfalls. Starting a second server. A client that never finds the server, because it skipped set Server Team. Passing the team number as an int. Copying start Client four. Sharing data from a listener without protection. Trusting a value because it is there; a frozen coprocessor leaves its last value, so behave safely without it. And checking the wrong place; look at the topic in a dashboard.',
    },
    {
        "screen": '''<div class="scr-recap"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="check">&#10003;</span>The robot program is the server on port 5810, started by WPILib.</li>
      <li><span class="check">&#10003;</span>Clients call startClient(name) and setServerTeam("4546"); in simulation use localhost.</li>
      <li><span class="check">&#10003;</span>isConnected(), getConnections() and addConnectionListener show who is connected; polling is safer.</li>
      <li><span class="check">&#10003;</span>Create once, keep in fields, and give subscribers defaults that mean "no data".</li>
      <li><span class="check">&#10003;</span>Small, useful values, consistent names, unit in the name.</li>
    </ul></div>''',
        "speak": 'To recap. The robot program is the server on port fifty eight ten, and robot code never starts one. Clients call start Client and set Server Team with a String. Is Connected, Get Connections and connection listeners show who is connected, and polling is safer. Create once, keep in fields, and choose defaults that mean no data. And send small, useful values with consistent names, with the unit in the name.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Add a connection listener to the Robot constructor</span></li>
      <li><span class="num">2</span><span>Print DEFAULT_PORT: you should see port 5810</span></li>
      <li><span class="num">3</span><span>Run it; point Glass at localhost: a Connected: line</span></li>
      <li><span class="num">4</span><span>Close Glass: a Disconnected: line</span></li>
      <li><span class="num">5</span><span>Write down 10.45.46.2; rename one topic to include its unit</span></li>
    </ul></div>''',
        "speak": 'The lesson page has a checklist. Add a connection listener, and print the default port; you should see port fifty eight ten. Run simulation, point Glass at local host, and the console prints a Connected line naming the client. Close Glass, and it prints Disconnected. Work out the Systemcore address for team four five four six. And rename one topic so the unit is part of its name. That finishes chapter 36.',
    },
]
