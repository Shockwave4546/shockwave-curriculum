BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 41 &middot; Hardware Fundamentals</div>
      <h1>Offsets and Zeroing</h1>
      <p class="scr-sub">Deciding what zero means, for every kind of sensor.</p>
    </div>''',
        "speak": "An encoder reports a number, but the number only means something once you decide where zero is. For a robot arm, zero should be a physical position everyone agrees on, such as level, or resting on the hard stop. Lesson 41.4 covers how to tell each kind of sensor where zero is: the absolute encoder's offset, a relative encoder's zeroing, and the gyro's yaw reset.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>
      <li><span class="num">1</span><span>The absolute offset</span></li>
      <li><span class="num">2</span><span>Wrap-around</span></li>
      <li><span class="num">3</span><span>Zeroing a relative encoder</span></li>
      <li><span class="num">4</span><span>Resetting a gyro's heading</span></li>
    </ul></div>''',
        "speak": "The plan. The absolute offset. Wrap around, a trap in any circular reading. Zeroing a relative encoder. And resetting the gyro's heading.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Absolute Offset</h2><ul>
      <li><span class="num">1</span><span>Absolute reading: from 0 up to, not including, 1, in encoder rotations</span></li>
      <li><span class="num">2</span><span>The factory zero is a mark on the encoder, not where your arm is level</span></li>
      <li><span class="num">3</span><span>The zero offset: which raw reading the SPARK reports as zero</span></li>
      <li><span class="num">4</span><span>Raw position at your zero, measured with offset 0 and encoder not inverted</span></li>
      <li><span class="num">5</span><span>The setting accepts values in [0, 1)</span></li>
    </ul></div>''',
        "speak": "A Through Bore Encoder's absolute reading is a number from zero up to, but not including, one, in rotations of the encoder shaft. The factory zero is a mark on the encoder, which has nothing to do with where your arm is level.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Absolute Offset</h2><ul>
      <li><span class="num">1</span><span>Absolute reading: from 0 up to, not including, 1, in encoder rotations</span></li>
      <li><span class="num">2</span><span>The factory zero is a mark on the encoder, not where your arm is level</span></li>
      <li><span class="num">3</span><span>The zero offset: which raw reading the SPARK reports as zero</span></li>
      <li><span class="num">4</span><span>Raw position at your zero, measured with offset 0 and encoder not inverted</span></li>
      <li><span class="num">5</span><span>The setting accepts values in [0, 1)</span></li>
    </ul></div>''',
        "speak": "The zero offset tells the spark which raw reading should be reported as zero. Rev lib defines it as the raw position the encoder reports when the mechanism is at the position you want to call zero, measured as if the offset were zero and the encoder were not inverted.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Offset Procedure</h2><ul>
      <li><span class="num">1</span><span>1. Offset at default, encoder not inverted: move to zero, using a hard stop or a measured, repeatable position</span></li>
      <li><span class="num">2</span><span>2. Read the raw absolute position: Hardware Client, or print getAbsoluteEncoder().getPosition()</span></li>
      <li><span class="num">3</span><span>3. Put the number in your constants, with a comment</span></li>
      <li><span class="num">4</span><span>4. Set it in the SPARK's config</span></li>
      <li><span class="num">5</span><span>5. Move to a second known position; check the reading and direction</span></li>
    </ul></div>''',
        "speak": "The procedure. One: with the offset at its default and the encoder not inverted, move the mechanism to its zero position, using a hard stop or a measured, repeatable position. Do not eyeball level. Two: read the raw absolute position, from the Hardware Client or by printing it in code.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Offset Procedure</h2><ul>
      <li><span class="num">1</span><span>1. Offset at default, encoder not inverted: move to zero, using a hard stop or a measured, repeatable position</span></li>
      <li><span class="num">2</span><span>2. Read the raw absolute position: Hardware Client, or print getAbsoluteEncoder().getPosition()</span></li>
      <li><span class="num">3</span><span>3. Put the number in your constants, with a comment</span></li>
      <li><span class="num">4</span><span>4. Set it in the SPARK's config</span></li>
      <li><span class="num">5</span><span>5. Move to a second known position; check the reading and direction</span></li>
    </ul></div>''',
        "speak": "Three: put that number in your constants, with a comment saying what the position is. Four: set it in the spark's config. Five: move to a second known position and check that the reading and its direction make sense.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Setting the Zero Offset</div>
    <pre class="code"><code>config.absoluteEncoder
    .apply(AbsoluteEncoderConfig.Presets.REV_ThroughBoreEncoderV2)
    .zeroOffset(Constants.WRIST_ZERO_OFFSET);</code></pre>''',
        "speak": "Step four in code. The absolute encoder config applies the version two preset, then sets the zero offset to the constant you measured. An arm with a wrong offset does not fail politely. A closed loop will drive it toward a zero that is somewhere else, so fix a bad offset before you let a controller move the arm.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Wrap-Around</h2><ul>
      <li><span class="num">1</span><span>The reading is always in [0, 1), so it wraps</span></li>
      <li><span class="num">2</span><span>A little past 0.99 gives 0.00; a little below 0.00 gives 0.99</span></li>
      <li><span class="num">3</span><span>Travel crossing the wrap point: near zero can read 0.98</span></li>
      <li><span class="num">4</span><span>A controller that thinks 0.98 is far from 0.02 swings the wrong way</span></li>
    </ul></div>''',
        "speak": "Because the reading is always in zero up to one, it wraps. Moving a little past point nine nine gives zero, and moving a little below zero gives point nine nine. That is how a circle works, and it creates a trap. If your mechanism's travel crosses the wrap point, a position that is physically close to zero can read point nine eight, and a controller that thinks point nine eight is a long way from point zero two will swing the wrong way around.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Choosing Zero to Avoid the Wrap</h2><ul>
      <li><span class="num">1</span><span>Put zero at one END of the travel</span></li>
      <li><span class="num">2</span><span>Travel less than a full turn: the whole range reads smoothly from 0 up</span></li>
      <li><span class="num">3</span><span>Raw readings 0.90 around to 0.18, offset 0.90: they become 0.00 up to 0.28</span></li>
    </ul></div>''',
        "speak": "The fix is to choose the zero so that the travel never crosses the wrap point. If zero is at one end of the travel, and the travel is less than a full turn, the whole range reads smoothly from zero up. With raw readings from point nine zero around to point one eight, setting the offset to point nine zero turns them into zero up to point two eight.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Arithmetic of an Offset</div>
    <pre class="code"><code>double reported = raw - offset;
reported = reported - Math.floor(reported);   // wrap into [0, 1)</code></pre>''',
        "speak": "The wrapping arithmetic is plain math. Subtract the offset from the raw reading. Then subtract the floor of the result, which wraps it into zero up to one. Math floor rounds down, so a raw reading below the offset, a negative difference, comes out as a value just under one.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Not inputModulus?</h2><ul>
      <li><span class="num">1</span><span>MathUtil.inputModulus(input, min, max) wraps into a range</span></li>
      <li><span class="num">2</span><span>The range is greater than min, up to and including max</span></li>
      <li><span class="num">3</span><span>An input of exactly min comes out as max</span></li>
      <li><span class="num">4</span><span>For 0 to 1: an exact zero would become 1.0</span></li>
      <li><span class="num">5</span><span>Use Math.floor for [0, 1)</span></li>
    </ul></div>''',
        "speak": "W P I lib's input modulus also wraps a number into a range, but the range is greater than the minimum and up to and including the maximum. So an input of exactly the minimum comes out as the maximum. For a range of zero to one, that would turn a reading of exactly zero into one point zero. So use Math floor for zero up to one.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Zero-Centered Ranges</h2><ul>
      <li><span class="num">1</span><span>For a mechanism that swings both sides of zero, like a centered turret</span></li>
      <li><span class="num">2</span><span>Small positive and small negative numbers on either side</span></li>
      <li><span class="num">3</span><span>REVLib rangeOffset(0.0): reports in (-0.5, 0.5]</span></li>
      <li><span class="num">4</span><span>Same as MathUtil.inputModulus(x, -0.5, 0.5)</span></li>
      <li><span class="num">5</span><span>The older zeroCentered(true) is deprecated, marked for removal</span></li>
    </ul></div>''',
        "speak": "For a mechanism that swings both sides of zero, such as a turret centered on the robot, you want a zero centered range, so positions on either side read as small positive and small negative numbers. Rev lib's range offset of zero does that.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Zero-Centered Ranges</h2><ul>
      <li><span class="num">1</span><span>For a mechanism that swings both sides of zero, like a centered turret</span></li>
      <li><span class="num">2</span><span>Small positive and small negative numbers on either side</span></li>
      <li><span class="num">3</span><span>REVLib rangeOffset(0.0): reports in (-0.5, 0.5]</span></li>
      <li><span class="num">4</span><span>Same as MathUtil.inputModulus(x, -0.5, 0.5)</span></li>
      <li><span class="num">5</span><span>The older zeroCentered(true) is deprecated, marked for removal</span></li>
    </ul></div>''',
        "speak": "It reports from just above minus point five up to and including point five. That is the same range input modulus gives for minus point five to point five. The older zero centered true still exists, but it is deprecated and marked for removal.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Zeroing a Relative Encoder</h2><ul>
      <li><span class="num">1</span><span>A relative encoder forgets everything at power-off</span></li>
      <li><span class="num">2</span><span>Homing: drive slowly into a hard stop or limit switch, then say: this is zero</span></li>
      <li><span class="num">3</span><span>spark.getEncoder().setPosition(0.0) sets the built-in encoder to a chosen value</span></li>
      <li><span class="num">4</span><span>A limit switch inside the SPARK can load a position when it triggers</span></li>
      <li><span class="num">5</span><span>Seeding from an absolute encoder: read it at boot, set the relative encoder to match</span></li>
    </ul></div>''',
        "speak": "A relative encoder forgets everything at power off, so it needs to be told where it is. The first way is homing: drive the mechanism slowly into a hard stop or a limit switch, then tell the encoder this is zero. In rev lib, set position, zero point zero, on the built in encoder does it. The second is a limit switch inside the spark, shown next. The third is seeding from an absolute encoder.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Limit Switch That Zeroes</div>
    <pre class="code"><code>config.limitSwitch
    .reverseLimitSwitchTriggerBehavior(LimitSwitchConfig.Behavior.kStopMovingMotorAndSetPosition)
    .reverseLimitSwitchPosition(0.0);</code></pre>''',
        "speak": "This config uses a reverse limit switch. Its trigger behavior is stop moving the motor and set position, and the position it loads is zero. When the switch triggers, the spark stops the motor and loads the position you chose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Seeding, and the Zero That Lasts Only Until Reboot</h2><ul>
      <li><span class="num">1</span><span>Seeding: multiply by the gear ratio (Lesson 34.3)</span></li>
      <li><span class="num">2</span><span>Check the absolute reading is valid first (Lesson 42.4)</span></li>
      <li><span class="num">3</span><span>The zero lasts only until the SPARK reboots</span></li>
      <li><span class="num">4</span><span>Brownout, tripped breaker, power cycle: back to zero</span></li>
      <li><span class="num">5</span><span>The mechanism needs a way to re-zero itself</span></li>
    </ul></div>''',
        "speak": "To seed from an absolute encoder, read it at boot and set the relative encoder to match, multiplying by the gear ratio from Lesson 34.3. Be careful that the absolute reading is valid first. Lesson 42.4 shows how. Whatever you choose, remember the zero lasts only until the spark reboots. A brownout, a tripped breaker or a power cycle puts the relative encoder back at zero, so a mechanism that must stay accurate needs a way to re-zero itself.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Gyro's Yaw</h2><ul>
      <li><span class="num">1</span><span>CTRE Pigeon 2 measures yaw: the robot's heading</span></li>
      <li><span class="num">2</span><span>Increases counter-clockwise, matching Rotation2d</span></li>
      <li><span class="num">3</span><span>Continuous: three full turns read about 1080 degrees</span></li>
      <li><span class="num">4</span><span>Rotation2d wraps it into -180 to 180 for you</span></li>
    </ul></div>''',
        "speak": "The C T R E Pigeon two measures yaw, the robot's heading. Yaw increases counter clockwise, which matches W P I lib's Rotation two D. And it is continuous: if the robot spins three full turns, the raw yaw reads about one thousand eighty degrees, not zero. Rotation two D wraps it back into minus one eighty to one eighty degrees for you.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Resetting Yaw</h2><ul>
      <li><span class="num">1</span><span>pigeon.setYaw(0.0) or pigeon.reset(): heading is zero right now</span></li>
      <li><span class="num">2</span><span>C T R E: use it when the gyro needs recalibrating after running a while</span></li>
      <li><span class="num">3</span><span>setYaw is a CAN request that waits up to 100 ms for a reply</span></li>
      <li><span class="num">4</span><span>Never call it in a loop that runs every 20 ms</span></li>
    </ul></div>''',
        "speak": "Two things set what zero heading means. Set yaw to zero, or reset, which does the same, tells the Pigeon that the robot's heading is zero right now. C T R E's own note says to use it when the gyro needs recalibrating after running a while. But set yaw is a can request that waits up to a hundred milliseconds for a reply by default, so never call it in a loop that runs every twenty milliseconds.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Software Heading Offset</div>
    <pre class="code"><code>Rotation2d zeroPoint = pigeon.getRotation2d();                 // remember "forward" now
Rotation2d heading = pigeon.getRotation2d().minus(zeroPoint);  // heading relative to that point</code></pre>''',
        "speak": "For a heading you need to re-zero during a match, say face away from the driver, leave the Pigeon alone and keep a software offset in a Rotation two D. Remember the current rotation as the zero point. Then the heading is the current rotation minus the zero point.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why the Software Offset Works</h2><ul>
      <li><span class="num">1</span><span>Rotation2d.minus handles the wrap</span></li>
      <li><span class="num">2</span><span>Raw yaw 170, zero point -170: heading -20, not 340</span></li>
      <li><span class="num">3</span><span>Field-relative driving: zero heading means facing the field's X axis (Lesson 33.1)</span></li>
      <li><span class="num">4</span><span>The reset belongs in a known starting pose</span></li>
      <li><span class="num">5</span><span>Mount calibration in Tuner X: run once the Pigeon is fixed to the robot</span></li>
    </ul></div>''',
        "speak": "Rotation two D minus handles the wrap, so a robot whose raw yaw is one seventy, with a zero point of minus one seventy, has a heading of minus twenty degrees, not three forty.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why the Software Offset Works</h2><ul>
      <li><span class="num">1</span><span>Rotation2d.minus handles the wrap</span></li>
      <li><span class="num">2</span><span>Raw yaw 170, zero point -170: heading -20, not 340</span></li>
      <li><span class="num">3</span><span>Field-relative driving: zero heading means facing the field's X axis (Lesson 33.1)</span></li>
      <li><span class="num">4</span><span>The reset belongs in a known starting pose</span></li>
      <li><span class="num">5</span><span>Mount calibration in Tuner X: run once the Pigeon is fixed to the robot</span></li>
    </ul></div>''',
        "speak": "For field relative driving, zero heading has to mean facing the same way the field's X axis points, so the reset belongs in a known starting pose. C T R E also has a mount calibration in Tuner X. Run it once the Pigeon is fixed to the robot, so yaw, pitch and roll read zero when the robot is flat.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Eyeballing the zero position</span></li>
      <li><span class="num">2</span><span>Zero mid-travel without thinking about the wrap point</span></li>
      <li><span class="num">3</span><span>inputModulus(x, 0.0, 1.0) for [0, 1)</span></li>
      <li><span class="num">4</span><span>Changing inversion after measuring the offset</span></li>
      <li><span class="num">5</span><span>Trusting a relative zero after a brownout</span></li>
      <li><span class="num">6</span><span>Calling setYaw every loop</span></li>
      <li><span class="num">7</span><span>Not re-measuring after the mechanism changes</span></li>
    </ul></div>''',
        "speak": "The pitfalls. Eyeballing the zero position. Choosing a zero in the middle of the travel without thinking about the wrap point. Wrapping with input modulus, whose range includes the maximum, so an exact zero comes out as one. Changing the encoder's inversion after measuring the offset. Trusting a relative encoder's zero after a brownout. Calling set yaw every loop. And forgetting to re-measure after a replaced encoder or a re mounted arm.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Offset: the raw reading at your zero, with offset 0 and not inverted, in [0, 1)</span></li>
      <li><span class="num">2</span><span>Zero at one end of the travel, or use a zero-centered range</span></li>
      <li><span class="num">3</span><span>Math.floor wraps into [0, 1); inputModulus(x, -0.5, 0.5) gives the zero-centered range</span></li>
      <li><span class="num">4</span><span>Relative: homing, a limit-switch behavior, or seeding. Lost on every reboot</span></li>
      <li><span class="num">5</span><span>setYaw blocks up to 100 ms; a Rotation2d offset is better during a match</span></li>
      <li><span class="num">6</span><span>Measure at a hard stop; check a second position before any closed loop</span></li>
    </ul></div>''',
        "speak": "Key takeaways. An offset is the raw reading at your chosen zero, measured with the offset at zero and the encoder not inverted. Put zero at one end of the travel, or use a zero centered range, so the mechanism never crosses the wrap point.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Offset: the raw reading at your zero, with offset 0 and not inverted, in [0, 1)</span></li>
      <li><span class="num">2</span><span>Zero at one end of the travel, or use a zero-centered range</span></li>
      <li><span class="num">3</span><span>Math.floor wraps into [0, 1); inputModulus(x, -0.5, 0.5) gives the zero-centered range</span></li>
      <li><span class="num">4</span><span>Relative: homing, a limit-switch behavior, or seeding. Lost on every reboot</span></li>
      <li><span class="num">5</span><span>setYaw blocks up to 100 ms; a Rotation2d offset is better during a match</span></li>
      <li><span class="num">6</span><span>Measure at a hard stop; check a second position before any closed loop</span></li>
    </ul></div>''',
        "speak": "A relative encoder is zeroed by homing, a limit switch, or seeding, and loses its zero on every reboot. Set yaw blocks up to a hundred milliseconds, so use a software offset during a match. And check a second position before any closed loop runs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>With a mentor; motor NOT driven by code</span></li>
      <li><span class="num">2</span><span>Read the raw absolute value at the hard stop; tape the number and date on</span></li>
      <li><span class="num">3</span><span>Read the far end; the difference is about 0.28 for a 100-degree arm</span></li>
      <li><span class="num">4</span><span>Are the two readings on opposite sides of the wrap point?</span></li>
      <li><span class="num">5</span><span>Scratch file: d = 0.2 - 0.9, then d - Math.floor(d): about 0.3</span></li>
      <li><span class="num">6</span><span>Pigeon 2: turn by hand, watch yaw increase counter-clockwise</span></li>
    </ul></div>''',
        "speak": "Your turn. The lesson page has a checklist, to do with a mentor, with the motor not driven by code. Move the mechanism by hand to its hard stop and read the raw absolute position. Write the number and date on tape.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>With a mentor; motor NOT driven by code</span></li>
      <li><span class="num">2</span><span>Read the raw absolute value at the hard stop; tape the number and date on</span></li>
      <li><span class="num">3</span><span>Read the far end; the difference is about 0.28 for a 100-degree arm</span></li>
      <li><span class="num">4</span><span>Are the two readings on opposite sides of the wrap point?</span></li>
      <li><span class="num">5</span><span>Scratch file: d = 0.2 - 0.9, then d - Math.floor(d): about 0.3</span></li>
      <li><span class="num">6</span><span>Pigeon 2: turn by hand, watch yaw increase counter-clockwise</span></li>
    </ul></div>''',
        "speak": "Read the far end, and work out the difference. Check whether the two readings sit on opposite sides of the wrap point. Try the floor arithmetic in a scratch file. And if there is a Pigeon two, turn the robot by hand and watch yaw increase counter clockwise.",
    },
]
