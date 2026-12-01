BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 41 &middot; Hardware Fundamentals</div>
      <h1>Power: Current Limits, Brownouts and the PDH</h1>
      <p class="scr-sub">One battery, shared by everything on the robot.</p>
    </div>''',
        "speak": "A robot runs on one battery. Every motor, the system core, the radio and every sensor share it, and a battery cannot deliver unlimited current without its voltage sagging. Lesson 41.5 is about the three layers that protect the robot's power system, how to set the layer you control, what a brownout is, and how to read what the Power Distribution Hub sees.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The battery and the breakers</span></li>
      <li><span class="num">2</span><span>Three layers of protection</span></li>
      <li><span class="num">3</span><span>Current limits on a SPARK</span></li>
      <li><span class="num">4</span><span>Brownouts</span></li>
      <li><span class="num">5</span><span>Reading the PDH</span></li>
    </ul></div>''',
        "speak": "The plan. The battery and the breakers. The three layers of protection. Current limits on a spark. Brownouts. And reading the P D H from code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Battery and the Breakers</h2><ul>
      <li><span class="num">1</span><span>One 12 V, 18 Ah sealed lead-acid battery</span></li>
      <li><span class="num">2</span><span>A charged battery can briefly supply over 180 A</span></li>
      <li><span class="num">3</span><span>Voltage sags as current rises, and worse as the battery runs down</span></li>
      <li><span class="num">4</span><span>120 A main breaker into the PDH; a 40 A breaker per motor circuit</span></li>
      <li><span class="num">5</span><span>PDH: 20 high-current channels (40 A), three low-current (15 A), one switchable</span></li>
      <li><span class="num">6</span><span>A breaker protects the WIRE, not the motor, and not battery voltage</span></li>
    </ul></div>''',
        "speak": "The robot runs on a single twelve volt, eighteen amp hour sealed lead acid battery. W P I lib's guide says a charged battery can briefly supply over one hundred eighty amps, but the voltage at its terminals sags as the current rises, and the sag gets worse as the battery runs down.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Battery and the Breakers</h2><ul>
      <li><span class="num">1</span><span>One 12 V, 18 Ah sealed lead-acid battery</span></li>
      <li><span class="num">2</span><span>A charged battery can briefly supply over 180 A</span></li>
      <li><span class="num">3</span><span>Voltage sags as current rises, and worse as the battery runs down</span></li>
      <li><span class="num">4</span><span>120 A main breaker into the PDH; a 40 A breaker per motor circuit</span></li>
      <li><span class="num">5</span><span>PDH: 20 high-current channels (40 A), three low-current (15 A), one switchable</span></li>
      <li><span class="num">6</span><span>A breaker protects the WIRE, not the motor, and not battery voltage</span></li>
    </ul></div>''',
        "speak": "Think of a twelve volt source with a small resistor in series: the more current the motors pull, the less voltage is left for everything else. A breaker protects the wire. It does not protect the motor from overheating, and it does nothing about battery voltage.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Breaker Layout</h2><ul>
      <li><span class="num">1</span><span>Power goes through a 120 A main breaker into the PDH</span></li>
      <li><span class="num">2</span><span>Each motor circuit: a 40 A breaker at the PDH</span></li>
      <li><span class="num">3</span><span>20 high-current channels, 40 A maximum</span></li>
      <li><span class="num">4</span><span>3 low-current channels, 15 A</span></li>
      <li><span class="num">5</span><span>1 switchable low-current channel</span></li>
    </ul></div>''',
        "speak": "On a standard robot, the power goes through a one hundred twenty amp main breaker into the P D H, and each motor circuit is protected by a forty amp breaker at the P D H. The P D H has twenty high current channels, three low current channels of fifteen amps, and one switchable low current channel.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Layers of Protection</h2><ul>
      <li><span class="num">1</span><span>Circuit breaker: the wire and PDH channel. Set by the hardware you install</span></li>
      <li><span class="num">2</span><span>SPARK current limit: the motor, mechanism and battery. Set by you, in the SPARK's config</span></li>
      <li><span class="num">3</span><span>Brownout protection: the controller and radio. Set by the controller, with thresholds you may adjust</span></li>
      <li><span class="num">4</span><span>Hardware protects against failure; limits keep the robot WORKING under load</span></li>
    </ul></div>''',
        "speak": "Three layers. The circuit breaker protects the wire and the P D H channel from a short or a long overload, and it is hardware you install. The spark current limit protects the motor, the mechanism and the battery, by capping motor current, and you set it in the spark's configuration. Brownout protection protects the controller and the radio, by cutting motor output when battery voltage collapses. Hardware protects against failure. The limits are what keep the robot working under load.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Current Limits on a SPARK</h2><ul>
      <li><span class="num">1</span><span>Smart current limit: the main one</span></li>
      <li><span class="num">2</span><span>The SPARK reduces output to keep motor current under the limit</span></li>
      <li><span class="num">3</span><span>On by default for brushless motors; REV highly recommends it for the NEO</span></li>
      <li><span class="num">4</span><span>The NEO's low resistance allows large spikes that can damage motor and controller</span></li>
      <li><span class="num">5</span><span>Secondary current limit: a simple on/off safety net</span></li>
      <li><span class="num">6</span><span>If current goes over, the output turns off briefly; enabled by default, set higher</span></li>
    </ul></div>''',
        "speak": "Every spark has two current limits. The smart current limit is the main one. The spark reduces its output to keep the motor's current from exceeding the limit. It is enabled by default for brushless motors, and rev says it is highly recommended for the knee-oh, because the knee-oh's low internal resistance allows large current spikes that can damage the motor and controller.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Current Limits on a SPARK</h2><ul>
      <li><span class="num">1</span><span>Smart current limit: the main one</span></li>
      <li><span class="num">2</span><span>The SPARK reduces output to keep motor current under the limit</span></li>
      <li><span class="num">3</span><span>On by default for brushless motors; REV highly recommends it for the NEO</span></li>
      <li><span class="num">4</span><span>The NEO's low resistance allows large spikes that can damage motor and controller</span></li>
      <li><span class="num">5</span><span>Secondary current limit: a simple on/off safety net</span></li>
      <li><span class="num">6</span><span>If current goes over, the output turns off briefly; enabled by default, set higher</span></li>
    </ul></div>''',
        "speak": "The secondary current limit is a simple on off safety net: if the current goes over, the controller turns the output off briefly. It is set higher than the default smart limit.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Setting Both Limits</div>
    <pre class="code"><code>SparkMaxConfig config = new SparkMaxConfig();
config.smartCurrentLimit(40);
config.secondaryCurrentLimit(60);</code></pre>''',
        "speak": "Both are set in the config you will meet in Lesson 42.2. Smart current limit forty, secondary current limit sixty. The limits are in amps, and they apply to the current in the motor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More on Current Limits</h2><ul>
      <li><span class="num">1</span><span>smartCurrentLimit(stallLimit, freeLimit, limitRpm): limit changes with speed</span></li>
      <li><span class="num">2</span><span>Limits apply to MOTOR current</span></li>
      <li><span class="num">3</span><span>The PDH measures BATTERY current to that SPARK: not always the same number</span></li>
      <li><span class="num">4</span><span>Presets: REV_NEO 60 A, REV_NEO_550 15 A, REV_Vortex 80 A</span></li>
      <li><span class="num">5</span><span>A preset is an upper bound for the motor, not a good value for your mechanism</span></li>
    </ul></div>''',
        "speak": "The smart current limit also has a three argument form, which lets the limit change with motor speed. The limits apply to the current in the motor. The current the P D H measures at the channel is the current the battery supplies to that spark, which is not always the same number.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">More on Current Limits</h2><ul>
      <li><span class="num">1</span><span>smartCurrentLimit(stallLimit, freeLimit, limitRpm): limit changes with speed</span></li>
      <li><span class="num">2</span><span>Limits apply to MOTOR current</span></li>
      <li><span class="num">3</span><span>The PDH measures BATTERY current to that SPARK: not always the same number</span></li>
      <li><span class="num">4</span><span>Presets: REV_NEO 60 A, REV_NEO_550 15 A, REV_Vortex 80 A</span></li>
      <li><span class="num">5</span><span>A preset is an upper bound for the motor, not a good value for your mechanism</span></li>
    </ul></div>''',
        "speak": "Rev lib's presets show starting points: the knee-oh preset sets sixty amps, the knee-oh five fifty preset fifteen, and the Vortex preset eighty. A preset is an upper bound for the motor, not a good value for your mechanism.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How Low Should You Go?</h2><ul>
      <li><span class="num">1</span><span>Many teams gear the drivetrain to slip wheels at 40 to 50 A per motor</span></li>
      <li><span class="num">2</span><span>Four drive motors then use most of the battery's sustainable current</span></li>
      <li><span class="num">3</span><span>A roller that moves a game piece needs far less</span></li>
      <li><span class="num">4</span><span>Choose the limit from the mechanism's job; ask your mentor for Shockwave's numbers</span></li>
      <li><span class="num">5</span><span>Set limits BEFORE the first enable, not after the first burned motor</span></li>
    </ul></div>''',
        "speak": "How low should you go? W P I lib's brownout guide notes that many teams gear their drivetrain to slip the wheels at forty to fifty amps per motor, and that four drive motors then use up most of the battery's sustainable current.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How Low Should You Go?</h2><ul>
      <li><span class="num">1</span><span>Many teams gear the drivetrain to slip wheels at 40 to 50 A per motor</span></li>
      <li><span class="num">2</span><span>Four drive motors then use most of the battery's sustainable current</span></li>
      <li><span class="num">3</span><span>A roller that moves a game piece needs far less</span></li>
      <li><span class="num">4</span><span>Choose the limit from the mechanism's job; ask your mentor for Shockwave's numbers</span></li>
      <li><span class="num">5</span><span>Set limits BEFORE the first enable, not after the first burned motor</span></li>
    </ul></div>''',
        "speak": "A roller that only moves a game piece needs far less, and a lower limit saves battery for everything else. Choose the limit from the mechanism's job, and ask your mentor for Shockwave's numbers. Set limits before the first enable, not after the first burned motor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Brownout Is</h2><ul>
      <li><span class="num">1</span><span>Battery voltage falls too low</span></li>
      <li><span class="num">2</span><span>The controller cuts power to outputs, to protect itself and the radio</span></li>
      <li><span class="num">3</span><span>Driver Station shows Voltage Brownout</span></li>
      <li><span class="num">4</span><span>roboRIO: staged scheme, re-enable only after voltage recovers to a higher threshold</span></li>
      <li><span class="num">5</span><span>The Systemcore has its own brownout</span></li>
    </ul></div>''',
        "speak": "When the battery voltage falls too low, the controller protects itself and the radio by cutting power to the outputs. This is a brownout, and the Driver Station shows voltage brownout when the system core's brownout is triggered.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Brownout Is</h2><ul>
      <li><span class="num">1</span><span>Battery voltage falls too low</span></li>
      <li><span class="num">2</span><span>The controller cuts power to outputs, to protect itself and the radio</span></li>
      <li><span class="num">3</span><span>Driver Station shows Voltage Brownout</span></li>
      <li><span class="num">4</span><span>roboRIO: staged scheme, re-enable only after voltage recovers to a higher threshold</span></li>
      <li><span class="num">5</span><span>The Systemcore has its own brownout</span></li>
    </ul></div>''',
        "speak": "W P I lib's guide describes the roborio's staged scheme, in which outputs are disabled below a threshold and re enabled only after the voltage recovers to a higher one, and can motor controllers are sent an explicit disable command. The system core has its own brownout too.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Setting Brownout Voltages</div>
    <pre class="code"><code>import org.wpilib.system.RobotController;

// Enter brownout below 7.0 V, and recover above 7.75 V
RobotController.setBrownoutVoltages(7.0, 7.75);

boolean browned = RobotController.isBrownedOut();
double battery = RobotController.getBatteryVoltage();</code></pre>''',
        "speak": "W P I lib twenty twenty seven lets you set the two voltages in code. Enter brownout below seven volts, recover above seven point seven five. Then is browned out asks whether the robot is browned out now, and get battery voltage reads the battery.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Brownout Rules</h2><ul>
      <li><span class="num">1</span><span>Brownout voltage: between 5 and 8 volts</span></li>
      <li><span class="num">2</span><span>Recovery voltage: at most 8.5 V, and at least 0.5 V above the brownout voltage</span></li>
      <li><span class="num">3</span><span>The gap (hysteresis) stops flipping in and out on small ripples</span></li>
      <li><span class="num">4</span><span>Systemcore defaults are not in the pages we captured</span></li>
      <li><span class="num">5</span><span>Do not copy numbers from the old roboRIO guide</span></li>
    </ul></div>''',
        "speak": "The brownout voltage must be between five and eight volts. The recovery voltage must be at most eight point five volts, and at least half a volt above the brownout voltage. That gap, called hysteresis, stops the robot from flipping in and out of brownout on every small ripple. The default values on the system core are not in the pages we captured, so do not copy numbers from the old roborio guide.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Avoiding Brownouts</h2><ul>
      <li><span class="num">1</span><span>A brownout looks like: stutter, motors cutting out under hard acceleration, a diving voltage reading</span></li>
      <li><span class="num">2</span><span>Start every match with a charged, healthy battery</span></li>
      <li><span class="num">3</span><span>Set current limits so no one mechanism takes the whole battery</span></li>
      <li><span class="num">4</span><span>Make a power budget: a share of current per mechanism; check which run together</span></li>
      <li><span class="num">5</span><span>Enforce exclusions in software</span></li>
      <li><span class="num">6</span><span>Review the Driver Station log after every match</span></li>
    </ul></div>''',
        "speak": "A brownout during a match shows up as a robot that stutters, motors that cut out under hard acceleration, and a Driver Station voltage reading that dives. To avoid it: start every match with a charged, healthy battery. Set current limits, so no one mechanism can take the whole battery.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Avoiding Brownouts</h2><ul>
      <li><span class="num">1</span><span>A brownout looks like: stutter, motors cutting out under hard acceleration, a diving voltage reading</span></li>
      <li><span class="num">2</span><span>Start every match with a charged, healthy battery</span></li>
      <li><span class="num">3</span><span>Set current limits so no one mechanism takes the whole battery</span></li>
      <li><span class="num">4</span><span>Make a power budget: a share of current per mechanism; check which run together</span></li>
      <li><span class="num">5</span><span>Enforce exclusions in software</span></li>
      <li><span class="num">6</span><span>Review the Driver Station log after every match</span></li>
    </ul></div>''',
        "speak": "Make a power budget: list the mechanisms, give each a share of the sustainable current, and check which can run at the same time. W P I lib suggests enforcing exclusions in software. And review the Driver Station log after every match.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading the PDH</h2><ul>
      <li><span class="num">1</span><span>Measures voltage, total current, and current of every channel</span></li>
      <li><span class="num">2</span><span>Reports over CAN</span></li>
      <li><span class="num">3</span><span>PowerDistribution, in org.wpilib.hardware.power</span></li>
      <li><span class="num">4</span><span>The PDH supplies power whether or not you create the object: it is only for reading</span></li>
    </ul></div>''',
        "speak": "The rev P D H measures the voltage, the total current, and the current of every channel, and reports them over can. In W P I lib you use the Power Distribution class, in org dot wpilib dot hardware dot power. You do not need to create a Power Distribution object for the P D H to supply power. It works regardless, and the object is only for reading.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading Voltage and Current</div>
    <pre class="code"><code>import org.wpilib.hardware.power.PowerDistribution;

PowerDistribution pdh = new PowerDistribution(Constants.CAN_BUS);

double volts = pdh.getVoltage();
double totalAmps = pdh.getTotalCurrent();
double elevatorAmps = pdh.getCurrent(Constants.ELEVATOR_LEADER_PDH_CHANNEL);</code></pre>''',
        "speak": "Create the Power Distribution object with your can bus. Then get voltage, get total current, and get current for a channel, here the elevator leader's channel constant. Which channel feeds which motor is wiring, so the channel numbers belong in Constants next to the can I Ds.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">PDH Details</h2><ul>
      <li><span class="num">1</span><span>Bus-only constructor finds the PDH at its default ID: 1 for REV</span></li>
      <li><span class="num">2</span><span>A different ID: new PowerDistribution(bus, id, PowerDistribution.ModuleType.REV)</span></li>
      <li><span class="num">3</span><span>24 channels, 0 to 23: getNumChannels(); getAllCurrents() returns them all</span></li>
      <li><span class="num">4</span><span>The PDH does not report temperature: getTemperature() returns 0</span></li>
    </ul></div>''',
        "speak": "With only the bus, the constructor detects the P D H at its default I D, one for rev. A P D H set to a different I D needs the longer constructor, with the bus, the I D, and the module type rev. A P D H has twenty four channels, numbered zero to twenty three, and get all currents returns the whole set. The P D H does not report a temperature. Get temperature returns zero.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Warnings From REV</h2><ul>
      <li><span class="num">1</span><span>Low-current channels 20 to 23 wrap around: wrong above about 16 A</span></li>
      <li><span class="num">2</span><span>20 A on one of those reads roughly 4 A; every current firmware version has it</span></li>
      <li><span class="num">3</span><span>A failed current-sense chip can leave four channels with no readings while still powering the robot</span></li>
      <li><span class="num">4</span><span>Current readings are a diagnostic: a stall or binding draws far more; zero means a dead motor or tripped breaker</span></li>
      <li><span class="num">5</span><span>Plot the values in AdvantageScope</span></li>
    </ul></div>''',
        "speak": "Two warnings from rev's P D H troubleshooting page. The low current channels, twenty to twenty three, wrap around and read wrongly for currents above about sixteen amps. Twenty amps on one of those reads as roughly four, and rev says every current firmware version has this issue.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Two Warnings From REV</h2><ul>
      <li><span class="num">1</span><span>Low-current channels 20 to 23 wrap around: wrong above about 16 A</span></li>
      <li><span class="num">2</span><span>20 A on one of those reads roughly 4 A; every current firmware version has it</span></li>
      <li><span class="num">3</span><span>A failed current-sense chip can leave four channels with no readings while still powering the robot</span></li>
      <li><span class="num">4</span><span>Current readings are a diagnostic: a stall or binding draws far more; zero means a dead motor or tripped breaker</span></li>
      <li><span class="num">5</span><span>Plot the values in AdvantageScope</span></li>
    </ul></div>''',
        "speak": "And a failed current sense chip can leave a group of four channels with no current readings while still powering the robot. Use current readings as a diagnostic: a channel drawing far too much shows a stall or a binding mechanism, and one drawing nothing shows a dead motor or a tripped breaker.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Enabling a mechanism before its current limit is set</span></li>
      <li><span class="num">2</span><span>Treating the breaker as the motor's protection</span></li>
      <li><span class="num">3</span><span>Copying a preset's number as the right value</span></li>
      <li><span class="num">4</span><span>Using roboRIO brownout voltages for the Systemcore</span></li>
      <li><span class="num">5</span><span>Forgetting that the PDH and the SPARK report different currents</span></li>
      <li><span class="num">6</span><span>Trusting channels 20 to 23 above about 16 A</span></li>
      <li><span class="num">7</span><span>Never looking at the logs</span></li>
    </ul></div>''',
        "speak": "The pitfalls. Enabling a mechanism before its current limit is set. Treating the breaker as the motor's protection. Copying a preset's number as the right value. Using the roborio's brownout voltages for the system core. Forgetting that the P D H and the spark report different currents. Trusting a reading from channels twenty to twenty three above about sixteen amps. And never looking at the logs, since a brownout may not be obvious from the driver's seat.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Voltage sags as current rises: every motor shares a limited budget</span></li>
      <li><span class="num">2</span><span>Breaker: the wire. SPARK limits: motor and battery. Brownout protection: the controller</span></li>
      <li><span class="num">3</span><span>Set smartCurrentLimit and secondaryCurrentLimit before the first enable</span></li>
      <li><span class="num">4</span><span>setBrownoutVoltages(brownout, recovery): 5 to 8 V, recovery at least 0.5 V higher</span></li>
      <li><span class="num">5</span><span>PowerDistribution: voltage, total and per-channel current, 24 channels; default ID 1</span></li>
      <li><span class="num">6</span><span>Power budget, healthy batteries, and checking logs prevent most brownouts</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Battery voltage sags as current rises, so every motor shares a limited budget. A breaker protects the wire, the spark's limits protect the motor and the battery, and brownout protection protects the controller. Set both current limits in every spark's config before the first enable.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Voltage sags as current rises: every motor shares a limited budget</span></li>
      <li><span class="num">2</span><span>Breaker: the wire. SPARK limits: motor and battery. Brownout protection: the controller</span></li>
      <li><span class="num">3</span><span>Set smartCurrentLimit and secondaryCurrentLimit before the first enable</span></li>
      <li><span class="num">4</span><span>setBrownoutVoltages(brownout, recovery): 5 to 8 V, recovery at least 0.5 V higher</span></li>
      <li><span class="num">5</span><span>PowerDistribution: voltage, total and per-channel current, 24 channels; default ID 1</span></li>
      <li><span class="num">6</span><span>Power budget, healthy batteries, and checking logs prevent most brownouts</span></li>
    </ul></div>''',
        "speak": "Set brownout voltages in code, with the recovery at least half a volt above the brownout voltage. The Power Distribution class reads the P D H, which defaults to can I D one. A power budget and a look at the logs prevent most brownouts.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>With a mentor; simulation for the code, the robot for readings</span></li>
      <li><span class="num">2</span><span>Find the PDH and the 120 A main breaker; count channel breakers</span></li>
      <li><span class="num">3</span><span>Find which PDH channel feeds three motors; compare to the wiring sheet</span></li>
      <li><span class="num">4</span><span>Scratch file: look at the forms of smartCurrentLimit</span></li>
      <li><span class="num">5</span><span>Simulation: print RobotController.getBatteryVoltage()</span></li>
      <li><span class="num">6</span><span>Ask for Shockwave's brownout thresholds</span></li>
      <li><span class="num">7</span><span>Open the Driver Station log (Lesson 31.4): find the lowest battery voltage</span></li>
    </ul></div>''',
        "speak": "Your turn. The lesson page has a checklist, to do with a mentor. On the robot, find the P D H and the main breaker, and find which P D H channel feeds three motors. In a scratch file, look at the three forms of smart current limit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>With a mentor; simulation for the code, the robot for readings</span></li>
      <li><span class="num">2</span><span>Find the PDH and the 120 A main breaker; count channel breakers</span></li>
      <li><span class="num">3</span><span>Find which PDH channel feeds three motors; compare to the wiring sheet</span></li>
      <li><span class="num">4</span><span>Scratch file: look at the forms of smartCurrentLimit</span></li>
      <li><span class="num">5</span><span>Simulation: print RobotController.getBatteryVoltage()</span></li>
      <li><span class="num">6</span><span>Ask for Shockwave's brownout thresholds</span></li>
      <li><span class="num">7</span><span>Open the Driver Station log (Lesson 31.4): find the lowest battery voltage</span></li>
    </ul></div>''',
        "speak": "In simulation, print the battery voltage. Ask a mentor what Shockwave's brownout thresholds are. And after the next practice, open the Driver Station log from Lesson 31.4, find the battery's lowest point, and note what the robot was doing then.",
    },
]
