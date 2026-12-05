import html as _h

EYEBROW = "Ch. 56 &middot; Drivetrain I"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


DEAD = """double shaped = Math.copySign(value * value, value);

// MathUtil.applyDeadband(value, 0.1):
//  0.05 -> 0.0     0.11 -> 0.0111
//  0.50 -> 0.4444  1.00 -> 1.0    -0.50 -> -0.4444"""

STICK = """// treat the translation stick as ONE vector
// 1. magnitude = Math.hypot(x, y), capped at 1.0
// 2. inside the deadband: the answer is 0
// 3. deadband and squaring on the magnitude only
// 4. direction (x / magnitude, y / magnitude)
//      times the new magnitude times the top speed"""

SCALE = """vx = shapedForward * MAX_SPEED_METERS_PER_SECOND;
vy = shapedLeft * MAX_SPEED_METERS_PER_SECOND;
omega = shapedSpin * MAX_SPIN_RADIANS_PER_SECOND;"""

SLEW = """private final SlewRateLimiter forwardLimiter = new SlewRateLimiter(3.0);  // units per second

double limited = forwardLimiter.calculate(requestedForward);"""

CMD = """public Command driveCommand(DoubleSupplier forward, DoubleSupplier left, DoubleSupplier spin)
{
    return runRepeatedly(() -> {
        double[] translation = Stick.shape(forward.getAsDouble(), left.getAsDouble());
        double rotation = Stick.shapeOne(spin.getAsDouble());

        ChassisVelocities field = new ChassisVelocities(
            translation[0] * MAX_SPEED, translation[1] * MAX_SPEED, rotation * MAX_SPIN);

        drive(field.toRobotRelative(heading()));
    }).whenCanceled(() -> drive(new ChassisVelocities())).named("Teleop Drive");
}"""

DEFAULT = """CommandXboxController driver = new CommandXboxController(0);

drivetrain.setDefaultCommand(drivetrain.driveCommand(
    () -> -driver.getLeftY(),
    () -> -driver.getLeftX(),
    () -> -driver.getRightX()));"""

BEATS = [
    {
        'screen': '<div class="scr-title">\n      <div class="scr-eyebrow">Ch. 56 &middot; Drivetrain I</div>\n      <h1>The Teleop Drive Command</h1>\n      <p class="scr-sub">From two joysticks to a ChassisVelocities</p>\n    </div>',
        'speak': 'The last piece of this chapter is the one the driver touches: turning two joysticks into a chassis velocities. Lessons fifty-six point one to fifty-six point three gave you everything after that point: the alliance, the heading, the kinematics, the limits. This lesson builds the front of the pipe. Reading the sticks, throwing away the noise, shaping the response, scaling to real speeds, limiting how fast it can change, and putting all of it in a command that runs whenever nobody else is driving.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>\n      <li><span class="num">1</span><span>The pipeline of seven stages</span></li>\n      <li><span class="num">2</span><span>Signs</span></li>\n      <li><span class="num">3</span><span>Deadband and shaping, for the stick as a vector</span></li>\n      <li><span class="num">4</span><span>Scaling to real speeds</span></li>\n      <li><span class="num">5</span><span>Slew limiting</span></li>\n      <li><span class="num">6</span><span>The command, and the default command</span></li>\n    </ul></div>',
        'speak': "Here is the plan. The pipeline of stages every drive command follows. The signs of the sticks. Deadband and shaping, and why the translation stick must be treated as one vector. Scaling to real speeds. Slew limiting. And finally the command itself, and why it is the drivetrain's default command. Drivetrain two owns the motors that this command sends to.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">The Pipeline (1)</h2><ul>\n      <li><span class="num">1</span><span>1. Read and fix the signs (Lesson 39.2)</span></li>\n      <li><span class="num">2</span><span>2. Deadband: ignore the rest position and drift (Lesson 39.2)</span></li>\n      <li><span class="num">3</span><span>3. Shape: make small pushes gentle, by squaring</span></li>\n      <li><span class="num">4</span><span>4. Scale: minus 1 to 1 into meters and radians per second</span></li>\n    </ul></div>',
        'speak': "Every loop, a drive command takes the driver's sticks through the same stages. One: read the sticks and fix the signs. Two: deadband, which ignores the stick's rest position and drift. Three: shape, making small pushes gentle by squaring. Four: scale, turning minus one to one into meters per second and radians per second.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">The Pipeline (2)</h2><ul>\n      <li><span class="num">1</span><span>5. Slew limit: limit how quickly the speed may change</span></li>\n      <li><span class="num">2</span><span>6. Alliance and heading: driver stick to field velocity to robot velocity (Lesson 56.3)</span></li>\n      <li><span class="num">3</span><span>7. Kinematics: robot velocity to module velocities, desaturated (Lessons 56.1, 56.2)</span></li>\n      <li><span class="num">4</span><span>Stages 1 to 5: the driver\'s hands. Stages 6 and 7: physics</span></li>\n    </ul></div>',
        'speak': "Five: slew limit, limiting how quickly the speed may change. Six: alliance and heading, from the driver's stick to a field velocity to a robot velocity, lesson fifty-six point three. Seven: kinematics, robot velocity to module velocities, desaturated, lessons fifty-six point one and fifty-six point two. Stages one to five are about the driver's hands. Stages six and seven are physics. Keep them in this order: shape the driver's request first and then convert it, never the other way around.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Stage 1: The Signs</h2><ul>\n      <li><span class="num">1</span><span>WPILib sticks: pushed forward or left reads NEGATIVE</span></li>\n      <li><span class="num">2</span><span>WPILib robot frame: forward, left and counter-clockwise are POSITIVE</span></li>\n      <li><span class="num">3</span><span>Forward: -driver.getLeftY()</span></li>\n      <li><span class="num">4</span><span>Left: -driver.getLeftX()</span></li>\n      <li><span class="num">5</span><span>Spin: -driver.getRightX()</span></li>\n    </ul></div>',
        'speak': "Lesson thirty-nine point two explained that on WPILib's controllers, a stick pushed forward or left reads negative, while the robot frame has forward, left and counter-clockwise as positive. So drive code negates the readings. Forward is minus get left Y, because stick up reads negative. Left is minus get left X. And spin is minus get right X, because stick left should mean a counter-clockwise, positive spin.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Signs Are Not a Choice</h2><ul>\n      <li><span class="num">1</span><span>Which stick does what is a team and driver choice</span></li>\n      <li><span class="num">2</span><span>Left stick to move, right stick to turn is most common</span></li>\n      <li><span class="num">3</span><span>The signs follow from Lesson 33.1</span></li>\n      <li><span class="num">4</span><span>When in doubt, print the three numbers and push the sticks</span></li>\n    </ul></div>',
        'speak': 'Which stick does what is a design choice for the team and the driver. Left stick to move and right stick to turn is the most common. The signs are not a choice: they follow from lesson thirty-three point one. When in doubt, print the three numbers and push the sticks.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Stage 2: The Deadband</h2><ul>\n      <li><span class="num">1</span><span>A stick at rest does not read exactly 0</span></li>\n      <li><span class="num">2</span><span>The getters already apply a 0.1 deadband per axis</span></li>\n      <li><span class="num">3</span><span>MathUtil.applyDeadband(value, deadband): same calculation for your numbers</span></li>\n      <li><span class="num">4</span><span>Returns 0 inside the dead zone</span></li>\n      <li><span class="num">5</span><span>Rescales the rest so full push still reaches 1.0</span></li>\n    </ul></div>',
        'speak': "A stick at rest does not read exactly zero. The controller's getters already apply a deadband of point one to each axis, and math util apply deadband is the same calculation for your own numbers. It returns zero inside the dead zone, and it rescales what is left, so the output still reaches one at full push.",
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">Deadband Values and Squaring</div>\n    <pre class="code"><code>double shaped = Math.copySign(value * value, value);\n\n// MathUtil.applyDeadband(value, 0.1):\n//  0.05 -&gt; 0.0     0.11 -&gt; 0.0111\n//  0.50 -&gt; 0.4444  1.00 -&gt; 1.0    -0.50 -&gt; -0.4444</code></pre>',
        'speak': "Here are values from a run on the course's code checker, with a deadband of point one. Point zero five and point one both give zero. Point one one gives point zero one one one. Point five gives point four four four four. One gives one. And negative values work the same as positive ones. Below, the second step is squaring, which we look at next.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Stage 3: Squaring</h2><ul>\n      <li><span class="num">1</span><span>A one-to-one drive is hard to drive slowly</span></li>\n      <li><span class="num">2</span><span>Half stick is half speed: the slow range is squeezed</span></li>\n      <li><span class="num">3</span><span>Square it, keeping the sign: half a push becomes a quarter</span></li>\n      <li><span class="num">4</span><span>A full push is still a full push</span></li>\n      <li><span class="num">5</span><span>Stick 0.5: 0.4444 after deadband, 0.1975 after squaring</span></li>\n    </ul></div>',
        'speak': 'A drive that follows the stick one to one is hard to drive slowly. Half the stick means half the speed, and the useful slow range is squeezed into the first small part of the travel. If you square the value, keeping the sign, half a push becomes a quarter of the speed. The slow range gets much more room, while a full push is still a full push. A stick at point five becomes point four four four four after the deadband, and point one nine seven five after squaring.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Why copySign</h2><ul>\n      <li><span class="num">1</span><span>Math.copySign(value * value, value)</span></li>\n      <li><span class="num">2</span><span>It puts the sign of value back after squaring</span></li>\n      <li><span class="num">3</span><span>Without it, a stick pushed backward squares to a POSITIVE number</span></li>\n      <li><span class="num">4</span><span>The robot would drive FORWARD</span></li>\n    </ul></div>',
        'speak': 'Math dot copy sign puts the sign of the value back after squaring. Without it, a stick pushed backward would square to a positive number, and the robot would drive forward.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">The Stick Is a Vector</h2><ul>\n      <li><span class="num">1</span><span>The two translation axes are really one direction and one size</span></li>\n      <li><span class="num">2</span><span>Per-axis deadband and squaring treat a diagonal differently</span></li>\n      <li><span class="num">3</span><span>Checker, 4.0 m/s top speed: per axis, about 1.78 m/s each, 2.51 total</span></li>\n      <li><span class="num">4</span><span>As one vector: about 2.77 m/s each, 3.91 total</span></li>\n      <li><span class="num">5</span><span>36 percent slower on the diagonal when done per axis</span></li>\n    </ul></div>',
        'speak': "Now a trap. The two translation axes are really one direction and a size. If the deadband and the squaring are applied to the X and Y axes one at a time, a diagonal push is treated differently from a straight one. On the course's code checker, with a top speed of four meters per second, treating each axis alone gave about one point seven eight in each axis, two point five one in total. Treating the stick as one vector gave about two point seven seven in each axis, three point nine one in total. The robot was thirty-six percent slower on the diagonal.",
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">The Cure: Work on the Magnitude</div>\n    <pre class="code"><code>// treat the translation stick as ONE vector\n// 1. magnitude = Math.hypot(x, y), capped at 1.0\n// 2. inside the deadband: the answer is 0\n// 3. deadband and squaring on the magnitude only\n// 4. direction (x / magnitude, y / magnitude)\n//      times the new magnitude times the top speed</code></pre>',
        'speak': "The cure is to work on the stick's magnitude and keep its direction. Take the magnitude, with hypot, capped at one, because the corners of a square gate read up to one point four one. If it is inside the deadband, the answer is zero. Apply the deadband and the squaring to the magnitude only. Then multiply the direction by the new magnitude and by the top speed.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">The Rotation Stick</h2><ul>\n      <li><span class="num">1</span><span>A single axis: the one-axis version is enough</span></li>\n      <li><span class="num">2</span><span>The getters already removed a small per-axis dead zone (Lesson 39.2)</span></li>\n      <li><span class="num">3</span><span>Your own deadband on top is harmless</span></li>\n      <li><span class="num">4</span><span>The real dead zone is a bit bigger than the number you wrote</span></li>\n    </ul></div>',
        'speak': "The rotation stick is a single axis, so it needs only the one-axis version. The controller's own getters already removed a small dead zone from each reading before your code sees it. Doing your own deadband on top is harmless, but the real dead zone is a bit bigger than the number you wrote.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Stage 4: Scale to Real Speeds</h2><ul>\n      <li><span class="num">1</span><span>Shaped values are fractions of full speed</span></li>\n      <li><span class="num">2</span><span>Top speeds are facts about YOUR robot: named constants (Lesson 45.3)</span></li>\n      <li><span class="num">3</span><span>Never typed into the middle of a command</span></li>\n      <li><span class="num">4</span><span>First value a little BELOW what the drivetrain can really do (Lesson 54.1)</span></li>\n      <li><span class="num">5</span><span>This chapter\'s made-up values: 4.0 m/s and 6.0 rad/s</span></li>\n    </ul></div>',
        'speak': "The shaped values are fractions of full speed. The drivetrain's real top speeds are facts about your robot, so they are named constants, never typed into the middle of a command. A good first value for the max speed is a little below what the drivetrain can really do, as lesson fifty-four point one said about profile limits. At the top speed there is no voltage left to correct anything. This chapter's examples use made-up values of four meters per second and six radians per second.",
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">Scaling in Code</div>\n    <pre class="code"><code>vx = shapedForward * MAX_SPEED_METERS_PER_SECOND;\nvy = shapedLeft * MAX_SPEED_METERS_PER_SECOND;\nomega = shapedSpin * MAX_SPIN_RADIANS_PER_SECOND;</code></pre>',
        'speak': 'In code, each shaped value is multiplied by its named constant. Forward and left use the max speed in meters per second, and the spin uses the max spin in radians per second.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Stage 5: Slew Limiting</h2><ul>\n      <li><span class="num">1</span><span>A driver can slam the stick from 0 to full in a few loops</span></li>\n      <li><span class="num">2</span><span>A robot that follows exactly lurches, spins its wheels, pulls lots of current (Lesson 51.4)</span></li>\n      <li><span class="num">3</span><span>SlewRateLimiter in org.wpilib.math.filter</span></li>\n      <li><span class="num">4</span><span>Limits change in units per SECOND</span></li>\n    </ul></div>',
        'speak': 'Even a shaped stick can jump. A driver can slam the stick from zero to full in a few loops, and a robot that follows exactly will lurch, spin its wheels, and pull a lot of current from the battery. A slew rate limiter limits how fast a value may change, in units per second.',
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">SlewRateLimiter</div>\n    <pre class="code"><code>private final SlewRateLimiter forwardLimiter = new SlewRateLimiter(3.0);  // units per second\n\ndouble limited = forwardLimiter.calculate(requestedForward);</code></pre>',
        'speak': 'With a limit of three per second, a request that jumps from zero to one takes about a third of a second to arrive. Each loop, the output moves toward the request by at most three times point zero two, which is point zero six. By default it limits changes in both directions, and a longer constructor takes a rising limit, a falling limit given as a negative number, and a starting value.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Three Slew Details</h2><ul>\n      <li><span class="num">1</span><span>Make it ONCE, not every loop: a new limiter has no memory</span></li>\n      <li><span class="num">2</span><span>Each value gets its own limiter: forward, left, spin</span></li>\n      <li><span class="num">3</span><span>Or limit the magnitude if you shaped the stick as a vector</span></li>\n      <li><span class="num">4</span><span>Call reset(value) when the command starts</span></li>\n      <li><span class="num">5</span><span>reset also restarts its clock</span></li>\n    </ul></div>',
        'speak': 'Three details matter. Make it once, not every loop. A new limiter has no memory, so one created inside the loop does nothing. Each value gets its own limiter, one for forward, one for left, one for spin, or limit the magnitude if you shaped the stick as a vector. And call reset when the command starts, otherwise the limiter remembers the value from the last time and begins from there. Reset also restarts its clock.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Slew Limiter Units, and Text Only</h2><ul>\n      <li><span class="num">1</span><span>Limit 3.0 on a stick value from -1 to 1: up to three full sticks per second</span></li>\n      <li><span class="num">2</span><span>The same 3.0 on meters per second means something very different</span></li>\n      <li><span class="num">3</span><span>Say which one in a comment</span></li>\n      <li><span class="num">4</span><span>Text only: it reads the robot\'s clock, which needs a native library</span></li>\n      <li><span class="num">5</span><span>Practice it in simulation</span></li>\n    </ul></div>',
        'speak': "The unit matters. A limit of three on a stick value from minus one to one means up to three full sticks per second. The same limit on a value already scaled to meters per second would mean something very different, so say which one in a comment. The slew rate limiter reads the robot's clock, which needs a native library, so it is text only here and has no coding exercise. Practice it in simulation.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Putting It in a Command</h2><ul>\n      <li><span class="num">1</span><span>Commands v3: the drivetrain is a mechanism (Lesson 43.4)</span></li>\n      <li><span class="num">2</span><span>A drive command keeps running and reading the sticks</span></li>\n      <li><span class="num">3</span><span>runRepeatedly runs its body every loop</span></li>\n      <li><span class="num">4</span><span>drive(ChassisVelocities): the one door into the drivetrain</span></li>\n      <li><span class="num">5</span><span>Drivetrain II fills it in with kinematics and modules</span></li>\n    </ul></div>',
        'speak': 'In Commands version three, the drivetrain is a mechanism, from lesson forty-three point four, and a drive command keeps running and reading the sticks. Run repeatedly is the right tool, because it runs its body every loop. The drive method is the one door through which the drivetrain accepts a chassis motion, and drivetrain two fills it in with the kinematics and the modules.',
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">The Drive Command</div>\n    <pre class="code"><code>public Command driveCommand(DoubleSupplier forward, DoubleSupplier left, DoubleSupplier spin)\n{\n    return runRepeatedly(() -&gt; {\n        double[] translation = Stick.shape(forward.getAsDouble(), left.getAsDouble());\n        double rotation = Stick.shapeOne(spin.getAsDouble());\n\n        ChassisVelocities field = new ChassisVelocities(\n            translation[0] * MAX_SPEED, translation[1] * MAX_SPEED, rotation * MAX_SPIN);\n\n        drive(field.toRobotRelative(heading()));\n    }).whenCanceled(() -&gt; drive(new ChassisVelocities())).named("Teleop Drive");\n}</code></pre>',
        'speak': 'Here is the shape. The body shapes the translation stick, then the rotation, builds the field chassis velocities scaled by the max speeds, and calls drive with to robot relative and the heading. When canceled, it drives a zero chassis velocities, so the robot stops. Stick shape and stick shape one are our own small helpers for stages two and three. The alliance step from lesson fifty-six point three goes where the field object is built.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Suppliers, Not Values</h2><ul>\n      <li><span class="num">1</span><span>The command takes the SUPPLIERS: DoubleSupplier forward, left, spin</span></li>\n      <li><span class="num">2</span><span>The sticks must be read again every loop (Lesson 39.2)</span></li>\n      <li><span class="num">3</span><span>A value passed once would be frozen at command creation</span></li>\n      <li><span class="num">4</span><span>heading() is the Lesson 56.3 heading</span></li>\n    </ul></div>',
        'speak': 'The command hands the suppliers to the drivetrain, as lesson thirty-nine point two described, because the sticks must be read again every loop. A plain number passed in would be frozen at the moment the command was made. Heading is the heading from lesson fifty-six point three.',
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">The Default Command</div>\n    <pre class="code"><code>// in the teleop opmode\'s bindControls() (Lesson 38.5)\nCommandXboxController driver = new CommandXboxController(0);\n\ndrivetrain.setDefaultCommand(drivetrain.driveCommand(\n    () -&gt; -driver.getLeftY(),\n    () -&gt; -driver.getLeftX(),\n    () -&gt; -driver.getRightX()));</code></pre>',
        'speak': "The robot's code makes it the default command, the one the scheduler runs whenever nothing else needs the drivetrain. Set it for teleop only, in your teleop op mode's bind controls, from lesson thirty-eight point five. The three suppliers are the negated sticks, from the signs we saw. This is why the default command is the natural home. Autonomous commands and drive to this spot commands also need the drivetrain. When one is scheduled, it takes over, and when it finishes the sticks are back in charge, without any code saying so.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">No Default Command, No Driving</h2><ul>\n      <li><span class="num">1</span><span>If nothing is set as the default, the drivetrain sits still in teleop</span></li>\n      <li><span class="num">2</span><span>Symptom: my sticks do nothing</span></li>\n      <li><span class="num">3</span><span>Check setDefaultCommand first</span></li>\n    </ul></div>',
        'speak': 'If nothing is set as the default command, the drivetrain simply sits still in teleop. My sticks do nothing is the symptom. Check that the default command is set before looking anywhere else.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">One Last Refinement: discretize</h2><ul>\n      <li><span class="num">1</span><span>Translating and spinning at once curves the path slightly</span></li>\n      <li><span class="num">2</span><span>The chassis keeps moving while the modules take a step</span></li>\n      <li><span class="num">3</span><span>ChassisVelocities.discretize(0.02) adjusts for a 20 ms loop</span></li>\n      <li><span class="num">4</span><span>On the checker (2, 0, 1) became (1.9999, -0.0200, 1.0000)</span></li>\n      <li><span class="num">5</span><span>Use on robot-relative velocities, just before the kinematics</span></li>\n      <li><span class="num">6</span><span>A later refinement, not a bug fix</span></li>\n    </ul></div>',
        'speak': "One last improvement. When a swerve robot translates and spins at once, the path curves slightly, because the chassis keeps moving while the modules take a step. Discretize with zero point zero two adjusts the velocities for a twenty millisecond loop. On the course's code checker, two, zero, one became one point nine nine nine nine, minus point zero two, one: a tiny sideways correction. Use it on the robot-relative velocities just before the kinematics. It is a refinement for later tuning, not something to rely on to fix a driving bug.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>\n      <li><span class="num">1</span><span>Forgetting the minus signs</span></li>\n      <li><span class="num">2</span><span>Squaring without copySign</span></li>\n      <li><span class="num">3</span><span>Shaping X and Y separately</span></li>\n      <li><span class="num">4</span><span>Not capping the magnitude at 1</span></li>\n    </ul></div>',
        'speak': 'Pitfalls. Forgetting the minus signs: a robot that drives backward when the stick is pushed forward is the lesson thirty-nine point two sign, and a robot that turns right when the stick is pushed left is the same mistake on the spin axis. Squaring without copy sign. Shaping X and Y separately, so the diagonal is slower. And not capping the magnitude at one, since the corners of a square gate read more than one.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>\n      <li><span class="num">1</span><span>Applying the deadband after scaling</span></li>\n      <li><span class="num">2</span><span>Making a SlewRateLimiter inside the loop</span></li>\n      <li><span class="num">3</span><span>Not desaturating (Lesson 56.2)</span></li>\n      <li><span class="num">4</span><span>Never setting the default command</span></li>\n      <li><span class="num">5</span><span>Speed limits in the middle of the command</span></li>\n    </ul></div>',
        'speak': 'More pitfalls. Applying the deadband after scaling: a deadband of point one on a value in meters per second is a dead zone of point one meters per second, not ten percent of the stick. Making a slew rate limiter inside the loop. Not desaturating, since a fast move plus a spin can ask the modules for more than they can do. Never setting the default command. And putting speed limits in the middle of the command instead of in constants.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>\n      <li><span class="num">1</span><span>A drive command is a pipeline: signs, deadband, shape, scale, slew limit, alliance and heading, kinematics</span></li>\n      <li><span class="num">2</span><span>Sticks read forward, left and left-spin as negative: negate them</span></li>\n      <li><span class="num">3</span><span>applyDeadband returns 0 in the dead zone and rescales the rest</span></li>\n      <li><span class="num">4</span><span>Square with copySign; shape the translation stick as one vector</span></li>\n    </ul></div>',
        'speak': 'Takeaways. A drive command is a pipeline: read the sticks and fix the signs, deadband, shape, scale to real speeds, slew limit, then the alliance and heading step and the kinematics. The sticks read forward, left and left spin as negative, so the code negates them. Apply deadband returns zero in the dead zone and rescales the rest. Squaring gives finer control at low speed, and copy sign keeps the direction. Shape the translation stick as one vector, or the diagonal is slower.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Takeaways: The Command</h2><ul>\n      <li><span class="num">1</span><span>SlewRateLimiter(rate): units per second, one per value, made once, reset at start</span></li>\n      <li><span class="num">2</span><span>Text only: it needs a native library</span></li>\n      <li><span class="num">3</span><span>The command is runRepeatedly, reading sticks through suppliers</span></li>\n      <li><span class="num">4</span><span>As the default command, others take over and give control back</span></li>\n    </ul></div>',
        'speak': "And for the command. A slew rate limiter limits change in units per second. Make one per value, once, and reset it when the command starts. It is text only here, because it needs a native library. The drive command is a run repeatedly command that reads the sticks through suppliers, and it is the drivetrain's default command, so any other command takes over and gives control back.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>\n      <li><span class="num">1</span><span>Your robot project, in simulation, scratch changes only</span></li>\n      <li><span class="num">2</span><span>Print applyDeadband for 0.05, 0.11, 0.5, -0.5, 1.0</span></li>\n      <li><span class="num">3</span><span>Print copySign of 0.4444 squared with a negative sign, then without copySign</span></li>\n      <li><span class="num">4</span><span>Add a SlewRateLimiter(3.0) printed every loop in teleop: climbs about 0.06 per loop</span></li>\n      <li><span class="num">5</span><span>With a gamepad, print -driver.getLeftY(): forward is positive</span></li>\n    </ul></div>',
        'speak': 'The lesson page has steps to try, in simulation. Print apply deadband for point zero five, point one one, point five, minus point five and one, and compare with the table. Print copy sign of point four four four four squared with a negative sign, then try it without copy sign to see the sign vanish. Add a slew rate limiter of three and print it every loop in teleop; it should climb by about point zero six per loop. And with a gamepad, check that pushing forward prints positive numbers. Delete your lines, and do not commit them.',
    },
]
