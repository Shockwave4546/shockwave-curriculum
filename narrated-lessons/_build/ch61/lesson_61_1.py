import html as _h

EYEBROW = "Ch. 61 &middot; Aiming &amp; Drive-to-Pose"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


PID = """PIDController turn = new PIDController(4.0, 0.0, 0.0);   // example kP
turn.enableContinuousInput(-Math.PI, Math.PI);

double omega = turn.calculate(headingRadians, goalRadians);   // measurement first
omega = Math.clamp(omega, -6.0, 6.0);                         // example limit, rad/s"""

TRANSLATION = """// The translation half of Lesson 57.4's driveCommand: field-relative velocity from the left stick
private ChassisVelocities driverTranslation(double forward, double left)
{
    double[] translation = Stick.shape(forward, left);
    double side = AllianceFlip.isRed() ? 1.0 : -1.0;   // Lesson 56.3: blue's sticks point the other way
    return new ChassisVelocities(
        side * translation[0] * MAX_SPEED_METERS_PER_SECOND,
        side * translation[1] * MAX_SPEED_METERS_PER_SECOND,
        0.0);
}"""

COMMAND_A = """public Command headingLockCommand(DoubleSupplier forward, DoubleSupplier left, Supplier<Rotation2d> goalHeading)
{
    PIDController turn = new PIDController(HEADING_KP, 0.0, 0.0);
    turn.enableContinuousInput(-Math.PI, Math.PI);

    return run(coroutine -> {
        turn.reset();
        while (true)
        {
            Rotation2d heading = getPose().getRotation();
            Rotation2d goal = goalHeading.get();           // asked every loop"""

COMMAND_B = """            double omega = Math.clamp(
                turn.calculate(heading.getRadians(), goal.getRadians()),
                -MAX_AIM_OMEGA, MAX_AIM_OMEGA);

            ChassisVelocities field = driverTranslation(forward.getAsDouble(), left.getAsDouble());
            field.omega = omega;
            runVelocity(field.toRobotRelative(heading));

            Logger.recordOutput("HeadingLock/Goal", goal);
            coroutine.yield();
        }
    })
    .whenExited(() -> runVelocity(new ChassisVelocities()))
    .named("Heading Lock");
}"""

BIND = """driver.rightBumper().whileTrue(drive.headingLockCommand(
    () -> -driver.getLeftY(),
    () -> -driver.getLeftX(),
    () -> AllianceFlip.isRed() ? Rotation2d.ZERO : Rotation2d.PI));"""

BEATS = [
    {
        'screen': '<div class="scr-title">\n      <div class="scr-eyebrow">Ch. 61 &middot; Aiming &amp; Drive-to-Pose</div>\n      <h1>Heading Lock</h1>\n      <p class="scr-sub">The driver moves, the code does the turning</p>\n    </div>',
        'speak': "The robot can now say where it is and which way it faces, from chapters fifty-eight and sixty. This chapter uses that knowledge to help the driver. The first helper is small and very useful: heading lock. While a button is held, the driver still moves the robot around with the left stick, and the code does the turning, holding the robot's front at a chosen direction on the field. Later lessons point the robot at a target, in lesson sixty-one point two, and drive it all the way to a spot, in lessons sixty-one point three and sixty-one point four. This chapter does not cover autonomous routines or path following. Those are the chapters Autonomous one and Autonomous two. All the gains, limits and speeds in this chapter are made-up example numbers, and the field is the made-up example field of lesson forty-six point one.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">The Road Ahead</h2><ul>\n      <li><span class="num">1</span><span>What heading lock does</span></li>\n      <li><span class="num">2</span><span>A PID controller on the heading</span></li>\n      <li><span class="num">3</span><span>Choosing kP</span></li>\n      <li><span class="num">4</span><span>The command</span></li>\n      <li><span class="num">5</span><span>Facing a fixed direction</span></li>\n      <li><span class="num">6</span><span>The handoff and the cancel</span></li>\n    </ul></div>',
        'speak': 'Here is the plan. What heading lock does. A P I D controller on the heading. Choosing k P. The command. Facing a fixed direction. And the handoff and the cancel.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">What Heading Lock Does</h2><ul>\n      <li><span class="num">1</span><span>A drive command asks for three numbers (Lesson 56.1): forward, sideways and spin</span></li>\n      <li><span class="num">2</span><span>vx, vy (translation): the driver\'s left stick, field-relative (Lesson 56.3)</span></li>\n      <li><span class="num">3</span><span>omega (spin): a controller comparing the robot\'s heading with a goal heading</span></li>\n      <li><span class="num">4</span><span>The goal: a Rotation2d on the field; 2027 frame: heading 0 faces +X, counter-clockwise positive</span></li>\n      <li><span class="num">5</span><span>The measurement: getPose().getRotation() from the pose estimator (Lesson 58.2)</span></li>\n    </ul></div>',
        'speak': "A drive command asks for three numbers, as in lesson fifty-six point one: forward velocity, sideways velocity and spin. Heading lock keeps the first two coming from the driver and replaces the third. The translation, v x and v y, is decided by the driver's left stick, field-relative. The spin, omega, is decided by a controller that compares the robot's heading with a goal heading. The goal is a direction on the field, a Rotation two D in the twenty twenty-seven frame, where heading zero faces plus X and counter-clockwise is positive. The measurement is the heading from the pose estimator, get pose, get rotation, from lesson fifty-eight point two.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">A PID Controller on the Heading</h2><ul>\n      <li><span class="num">1</span><span>A PIDController (Lesson 53.2): measurement and setpoint are angles in radians</span></li>\n      <li><span class="num">2</span><span>The output is not a voltage: it is a spin rate in rad/s</span></li>\n      <li><span class="num">3</span><span>The drive already turns a requested spin into module commands (Lesson 57.3)</span></li>\n      <li><span class="num">4</span><span>So kP is rad/s of spin for each radian of error</span></li>\n      <li><span class="num">5</span><span>No feedforward: on target with a still goal, the right spin is zero</span></li>\n    </ul></div>',
        'speak': 'This is a P I D controller, from lesson fifty-three point two, whose measurement and setpoint are angles in radians. Its output is not a voltage this time. It is a spin rate in radians per second, because the drive subsystem already knows how to turn a requested spin into module commands, from lesson fifty-seven point three. So k P is radians per second of spin for each radian of error. There is no feedforward here: when the robot is on target and the goal is still, the right spin is zero.',
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">The Heading Controller</div>\n    <pre class="code"><code>PIDController turn = new PIDController(4.0, 0.0, 0.0);   // example kP\nturn.enableContinuousInput(-Math.PI, Math.PI);\n\ndouble omega = turn.calculate(headingRadians, goalRadians);   // measurement first\nomega = Math.clamp(omega, -6.0, 6.0);                         // example limit, rad/s</code></pre>',
        'speak': 'In code, we make a P I D controller named turn, with an example k P of four and zero for the other two gains. We enable continuous input from minus pi to pi. Then calculate takes the heading in radians and the goal in radians, with the measurement first, and returns omega. Finally we clamp omega between minus six and six radians per second, an example limit. The two lines that make it a heading controller are enable continuous input and the clamp.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Continuous Input</h2><ul>\n      <li><span class="num">1</span><span>Headings wrap: +180 and -180 degrees are the same direction</span></li>\n      <li><span class="num">2</span><span>Facing 170, goal -170: without it the error is -340 degrees</span></li>\n      <li><span class="num">3</span><span>With it: +20 degrees, the short way (Lesson 53.2)</span></li>\n      <li><span class="num">4</span><span>A heading has no hard stop, so this is the right place for it</span></li>\n      <li><span class="num">5</span><span>Made-up drivetrain: with it, 20 degrees in 24 loops; without it, 340 degrees in 69 loops</span></li>\n    </ul></div>',
        'speak': "Continuous input. Headings wrap around: plus one hundred eighty and minus one hundred eighty degrees are the same direction. Suppose the robot faces one hundred seventy degrees and the goal is minus one seventy. Without continuous input the error is minus three hundred forty degrees, and the robot spins almost all the way round. With it, the error is plus twenty degrees, the short way. A robot's heading has no hard stop, so this is the right place for it. On the course's code checker with a made-up drivetrain, the same move from one seventy to minus one seventy turned the robot twenty degrees and arrived in twenty-four loops with continuous input, and three hundred forty degrees in sixty-nine loops without it.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">The Clamp</h2><ul>\n      <li><span class="num">1</span><span>calculate does not clamp (Lesson 53.2)</span></li>\n      <li><span class="num">2</span><span>90 degrees of error with kP = 4 asks for 6.3 rad/s; 180 degrees asks for twice that</span></li>\n      <li><span class="num">3</span><span>Keep the spin at something the drivers are comfortable with</span></li>\n      <li><span class="num">4</span><span>runVelocity desaturates module speeds (Lesson 57.3), but that slows the translation too</span></li>\n      <li><span class="num">5</span><span>So limit the spin yourself</span></li>\n    </ul></div>',
        'speak': 'The clamp. Calculate does not clamp. A ninety degree error with k P equal to four asks for six point three radians per second, and a one hundred eighty degree error asks for twice that. The limit keeps the spin at something the drivers are comfortable with. The module speeds are still desaturated inside run velocity, from lesson fifty-seven point three, but that would slow the translation too, so limit the spin yourself.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Choosing kP: a Made-Up Drivetrain</h2><ul>\n      <li><span class="num">1</span><span>Actual spin moves a quarter of the way to the requested spin each 20 ms loop</span></li>\n      <li><span class="num">2</span><span>90-degree turn from rest, 6 rad/s clamp; arrived = first time error is under 2 degrees</span></li>\n      <li><span class="num">3</span><span>kP 2: 84 loops (1.68 s), no overshoot</span></li>\n      <li><span class="num">4</span><span>kP 4: 34 loops (0.68 s), no overshoot</span></li>\n      <li><span class="num">5</span><span>kP 8: 19 loops (0.38 s), 3.8 degrees overshoot</span></li>\n      <li><span class="num">6</span><span>kP 12: 17 loops (0.34 s), 6.3 degrees overshoot</span></li>\n    </ul></div>',
        'speak': "To see how the gain behaves, here is a made-up drivetrain: the spin the robot actually has moves a quarter of the way toward the spin you asked for in every twenty millisecond loop, a stand-in for the module loops and the robot's weight. The goal is a ninety degree turn from rest, with a six radians per second clamp, and arrived is the first time the error is under two degrees. With k P of two it took eighty-four loops, one point six eight seconds, with no overshoot. With four, thirty-four loops, zero point six eight seconds, with no overshoot. With eight, nineteen loops, zero point three eight seconds, with three point eight degrees of overshoot. And with twelve, seventeen loops, zero point three four seconds, with six point three degrees of overshoot.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Tuning on the Real Robot</h2><ul>\n      <li><span class="num">1</span><span>A bigger kP is faster up to a point, then the robot swings past the goal</span></li>\n      <li><span class="num">2</span><span>Your robot is not the made-up one: tune it as in Lesson 53.3, starting low</span></li>\n      <li><span class="num">3</span><span>Need damping? Add a small kD, remembering the D kick (Lesson 53.2)</span></li>\n      <li><span class="num">4</span><span>Skip kI: rarely needed, and it winds up whenever the robot is blocked</span></li>\n    </ul></div>',
        'speak': 'A bigger k P is faster up to a point, and then the robot swings past the goal. Your robot is not this made-up one, so tune on the real drivetrain the way lesson fifty-three point three describes, starting low. If it needs damping, add a small k D, remembering the D kick of lesson fifty-three point two. Skip k I: it is rarely needed here, and it winds up whenever the robot is blocked.',
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">The Translation Half</div>\n    <pre class="code"><code>// The translation half of Lesson 57.4\'s driveCommand: field-relative velocity from the left stick\nprivate ChassisVelocities driverTranslation(double forward, double left)\n{\n    double[] translation = Stick.shape(forward, left);\n    double side = AllianceFlip.isRed() ? 1.0 : -1.0;   // Lesson 56.3: blue\'s sticks point the other way\n    return new ChassisVelocities(\n        side * translation[0] * MAX_SPEED_METERS_PER_SECOND,\n        side * translation[1] * MAX_SPEED_METERS_PER_SECOND,\n        0.0);\n}</code></pre>',
        'speak': "Now the command. Heading lock is a command on the drive subsystem. The translation half is the same code as the driver's command of lesson fifty-seven point four, so move it into a small helper in Drive and let both commands use it. Driver translation takes the forward and left stick values and shapes them with Stick dot shape. The side is one when the alliance is red and minus one otherwise, because blue's sticks point the other way, from lesson fifty-six point three. It returns chassis velocities: side times each shaped value times the maximum speed in meters per second, and zero for the spin.",
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">The Heading Lock Command (1)</div>\n    <pre class="code"><code>public Command headingLockCommand(DoubleSupplier forward, DoubleSupplier left, Supplier&lt;Rotation2d&gt; goalHeading)\n{\n    PIDController turn = new PIDController(HEADING_KP, 0.0, 0.0);\n    turn.enableContinuousInput(-Math.PI, Math.PI);\n\n    return run(coroutine -&gt; {\n        turn.reset();\n        while (true)\n        {\n            Rotation2d heading = getPose().getRotation();\n            Rotation2d goal = goalHeading.get();           // asked every loop</code></pre>',
        'speak': 'Then the command. Heading lock command takes the forward and left suppliers, and the goal as a supplier of Rotation two D, so it is read again every loop. It makes the controller with the heading k P and turns on continuous input. Inside run, it first resets the controller, then loops forever. Each time round it reads the heading from the pose, and asks the supplier for the goal.',
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">The Heading Lock Command (2)</div>\n    <pre class="code"><code>            double omega = Math.clamp(\n                turn.calculate(heading.getRadians(), goal.getRadians()),\n                -MAX_AIM_OMEGA, MAX_AIM_OMEGA);\n\n            ChassisVelocities field = driverTranslation(forward.getAsDouble(), left.getAsDouble());\n            field.omega = omega;\n            runVelocity(field.toRobotRelative(heading));\n\n            Logger.recordOutput("HeadingLock/Goal", goal);\n            coroutine.yield();\n        }\n    })\n    .whenExited(() -&gt; runVelocity(new ChassisVelocities()))\n    .named("Heading Lock");\n}</code></pre>',
        'speak': "Next, omega is the controller's output for the heading and the goal, both in radians, clamped to plus or minus the maximum aim omega. The driver's translation comes from the helper, and its omega is replaced with ours. Run velocity gets that field velocity converted to robot-relative with the heading. The goal is logged under Heading Lock slash Goal, and the coroutine yields. When the command exits, it sends a stop. Its name is Heading Lock. The two constants live in your drive constants, from lesson forty-five point three, and the record output call is lesson forty-seven point three's. This is text only: it needs the drive subsystem and the logging library.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Read These Slowly</h2><ul>\n      <li><span class="num">1</span><span>The controller is made once, outside the body, and reset at the start of each run</span></li>\n      <li><span class="num">2</span><span>The command never ends by itself: it runs until something cancels it</span></li>\n      <li><span class="num">3</span><span>The driver\'s rotation stick is ignored while it runs (Lesson 61.4 shows a stick push taking control back)</span></li>\n      <li><span class="num">4</span><span>Translation uses toRobotRelative(heading); the spin is not changed by that conversion</span></li>\n    </ul></div>',
        'speak': "Points worth reading slowly. The controller is made once, outside the body, and reset at the start of each run, so nothing from the last press leaks in. The command never ends by itself. It runs until something cancels it. The driver's rotation stick is ignored while it runs. That is a design choice, and lesson sixty-one point four shows how to let a stick push take control back. And the translation uses to robot relative with the heading, exactly as in field-relative driving. The spin is not changed by that conversion.",
    },
    {
        'screen': '<div class="scr-h2" style="text-align:center;">Facing a Fixed Direction</div>\n    <pre class="code"><code>// in the teleop opmode\'s bindControls() (Lesson 38.5)\ndriver.rightBumper().whileTrue(drive.headingLockCommand(\n    () -&gt; -driver.getLeftY(),\n    () -&gt; -driver.getLeftX(),\n    () -&gt; AllianceFlip.isRed() ? Rotation2d.ZERO : Rotation2d.PI));</code></pre>',
        'speak': "The simplest goal is a constant direction. A direction written for the blue alliance gets flipped for red with lesson forty-six point four's rule, asked each time. For face away from my driver, from lesson fifty-six point three, red faces zero degrees and blue one hundred eighty. Driver bindings like this go in the teleop op mode's bind controls, from lesson thirty-eight point five. So we bind the driver's right bumper, while true, to the heading lock command, with minus the left Y and minus the left X for translation, and a goal that is zero when the alliance is red and pi otherwise. The button is a choice that changes with each year's game and drivers: change the name before while true to move it.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">The Handoff and the Cancel</h2><ul>\n      <li><span class="num">1</span><span>The driver\'s command is the drive\'s default command (Lesson 57.4)</span></li>\n      <li><span class="num">2</span><span>Same mechanism, same priority: pressing the button interrupts it (Lesson 38.2)</span></li>\n      <li><span class="num">3</span><span>whileTrue cancels on release; whenExited sends one stop request</span></li>\n      <li><span class="num">4</span><span>Next scheduler loop: the default command starts again from the top</span></li>\n      <li><span class="num">5</span><span>Release the button and you have normal driving back</span></li>\n    </ul></div>',
        'speak': "The handoff. The driver's command is the drive's default command. Heading lock requires the same mechanism and has the same priority, so pressing the button interrupts the default. On a tie, the newer command takes over. While true cancels heading lock when the button is released, when exited sends one stop request, and on the next scheduler loop the default command starts again from the top. The driver does nothing special: release the button and you have normal driving back.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (1)</h2><ul>\n      <li><span class="num">1</span><span>Forgetting continuous input: the long way round across the +180 / -180 line</span></li>\n      <li><span class="num">2</span><span>Mixing degrees and radians: the range is -pi to pi, so use getRadians() on both</span></li>\n      <li><span class="num">3</span><span>Swapping the arguments of calculate: the measurement comes first</span></li>\n      <li><span class="num">4</span><span>No clamp: a large error asks for a very fast spin</span></li>\n    </ul></div>',
        'speak': 'Pitfalls. Forgetting continuous input: the robot takes the long way round whenever the goal is across the plus or minus one hundred eighty line. Mixing degrees and radians: the controller was given a range of minus pi to pi, so call get radians on both the measurement and the goal. Swapping the arguments of calculate: the measurement comes first. Swapped, the error has the wrong sign and the robot spins away from the goal. And no clamp: a large error asks for a very fast spin.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls (2)</h2><ul>\n      <li><span class="num">1</span><span>Reading the goal once: pass a supplier</span></li>\n      <li><span class="num">2</span><span>Applying the alliance sign flip to omega: only the translation sticks flip</span></li>\n      <li><span class="num">3</span><span>Using a different heading from the rest of the robot: take it from the pose estimator</span></li>\n      <li><span class="num">4</span><span>Not resetting the controller</span></li>\n    </ul></div>',
        'speak': "More pitfalls. Reading the goal once: a Rotation two D captured when the command is built never follows the alliance or a moving target, so pass a supplier. Applying the alliance sign flip to omega: only the driver's translation sticks flip. The controller's spin is computed from field headings and needs no change. Using a different heading from the rest of the robot: take it from the pose estimator, so a vision correction reaches heading lock too. And not resetting the controller: old error from the last press affects the first loops of the next one.",
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>\n      <li><span class="num">1</span><span>Translation stays with the driver; rotation goes to a PIDController on the heading</span></li>\n      <li><span class="num">2</span><span>Field headings in radians in, a spin rate in rad/s out</span></li>\n      <li><span class="num">3</span><span>enableContinuousInput(-Math.PI, Math.PI) takes the short way; clamp the output</span></li>\n      <li><span class="num">4</span><span>The goal is a Supplier of Rotation2d, read every loop, flipped for red at the moment of use</span></li>\n      <li><span class="num">5</span><span>Reset when the command starts; stop the drive in whenExited</span></li>\n      <li><span class="num">6</span><span>Held with whileTrue: it interrupts the default command, and release hands control back</span></li>\n    </ul></div>',
        'speak': 'Takeaways. Heading lock keeps translation with the driver and gives rotation to a P I D controller on the heading. Its measurement and setpoint are field headings in radians, and its output is a spin rate in radians per second. Enable continuous input takes the short way round, and the output must be clamped. The goal is a supplier, read every loop, and flipped for the red alliance at the moment of use. Reset the controller when the command starts, and stop the drive in when exited. Held with while true, heading lock interrupts the default drive command, and releasing the button hands control back.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself (1)</h2><ul>\n      <li><span class="num">1</span><span>Your robot project, in simulation; do not commit these changes</span></li>\n      <li><span class="num">2</span><span>1. In the Robot constructor: a PIDController(4.0, 0.0, 0.0), then print turn.calculate from 170 to -170 degrees in radians</span></li>\n      <li><span class="num">3</span><span>2. Simulate: about -23.7, the long way round</span></li>\n      <li><span class="num">4</span><span>3. Add enableContinuousInput before the print: about 1.40, the short way, positive</span></li>\n    </ul></div>',
        'speak': 'The lesson page has steps to try on your own laptop, in simulation. They were not run when the lesson was written, so tell a mentor if a name differs on your version, and do not commit these changes. One: in the constructor of your Robot class, add the P I D controller import, make a controller with a k P of four, and print what it calculates from one hundred seventy degrees to minus one hundred seventy degrees, both converted to radians. Two: run Simulate Robot Code. You should see about minus twenty-three point seven: the long way round. Three: add the enable continuous input line before the print and run again. You should see about one point four zero: the short way, positive.',
    },
    {
        'screen': '<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself (2)</h2><ul>\n      <li><span class="num">1</span><span>4. With the simulated drive: add headingLockCommand and driverTranslation, bind it, click Teleoperated, hold and push the left stick; watch Drive/Pose in AdvantageScope</span></li>\n      <li><span class="num">2</span><span>5. Release: the rotation stick works again</span></li>\n      <li><span class="num">3</span><span>6. Set HEADING_KP to 12; plot the heading against HeadingLock/Goal in the Line Graph tab</span></li>\n      <li><span class="num">4</span><span>7. Undo with git restore (Lesson 30.4)</span></li>\n    </ul></div>',
        'speak': 'Four: if your project has the simulated drive of lesson fifty-seven point four, add the heading lock command and driver translation to Drive and bind it as shown. Click Teleoperated, hold the button, push the left stick and watch Drive slash Pose in AdvantageScope. The drawn robot should turn to the goal and keep that heading while it moves. Five: release the button. The robot should respond to the rotation stick again. Six: change the heading k P to twelve and repeat. Plot the heading from Drive slash Pose against Heading Lock slash Goal in the Line Graph tab, and see whether it overshoots. Seven: undo your changes with git restore, from lesson thirty point four.',
    },
]
