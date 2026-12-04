import html as _h

EYEBROW = "Ch. 55 &middot; Flywheel and State Coordination"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


IFACE = """public interface FlywheelIO
{
    @AutoLog
    public static class FlywheelIOInputs
    {
        public boolean connected = false;
        public double velocityRpm = 0.0;
        public double appliedVolts = 0.0;
        public double currentAmps = 0.0;
    }

    void updateInputs(FlywheelIOInputs inputs);

    void setVoltage(double volts);
}"""

SIM = """public class FlywheelIOSim implements FlywheelIO
{
    private static final double KS_VOLTS = 0.2;
    private static final double KV_VOLTS_PER_RPM = 0.002;
    private static final double KA_VOLTS_PER_RPM_PER_SECOND = 0.004;

    @Override
    public void updateInputs(FlywheelIOInputs inputs)
    {
        // advance by one fixed 0.02 s loop, never by the clock
        double accelRpmPerSecond =
            (appliedVolts - KS_VOLTS - KV_VOLTS_PER_RPM * velocityRpm) / KA_VOLTS_PER_RPM_PER_SECOND;
        velocityRpm = Math.max(0.0, velocityRpm + accelRpmPerSecond * LOOP_SECONDS);
        ...
    }

    // Simulation only: pretend a game piece took some speed
    public void loseRpm(double rpm)
    {
        velocityRpm = Math.max(0.0, velocityRpm - rpm);
    }
}"""

SPARK = """public FlywheelIOSparkMax()
{
    SparkMaxConfig config = new SparkMaxConfig();
    config.idleMode(IdleMode.kCoast).smartCurrentLimit(40);
    motor.configure(config, ResetMode.kResetSafeParameters, PersistMode.kPersistParameters);
}

@Override
public void updateInputs(FlywheelIOInputs inputs)
{
    Signal<Double> velocity = encoder.getVelocity();

    inputs.connected = velocity.isValid();
    inputs.velocityRpm = velocity.get() / MOTOR_ROTATIONS_PER_WHEEL_ROTATION;
    inputs.appliedVolts = motor.getAppliedOutput().get() * motor.getBusVoltage().get();
    inputs.currentAmps = motor.getOutputCurrent().get();
}"""

SUBA = """public Flywheel(FlywheelIO io)
{
    this.io = io;
    Scheduler.getDefault().addPeriodic(() -> {
        io.updateInputs(inputs);
        Logger.processInputs("Flywheel", inputs);
        ready = readyFilter.calculate(atSpeed());
    });
    setDefaultCommand(coastCommand());
}

private void runControl()
{
    double feedforwardVolts = feedforward.calculate(setpointRpm);
    double feedbackVolts = feedback.calculate(inputs.velocityRpm, setpointRpm);
    Logger.recordOutput("Flywheel/FeedforwardVolts", feedforwardVolts, Volts);
    Logger.recordOutput("Flywheel/FeedbackVolts", feedbackVolts, Volts);
    send(feedforwardVolts + feedbackVolts);
}"""

SEND = """// The one private door to the IO: never negative, never above the battery, never when disconnected
private void send(double volts)
{
    double limited = Math.max(0.0, Math.min(MAX_VOLTS, volts));

    if (!inputs.connected)
    {
        limited = 0.0;
    }
    commandedVolts = limited;
    io.setVoltage(limited);
}"""

GAINS = """private void applyGains()
{
    double newKp = kP.getAsDouble();
    if (newKp != appliedKp && newKp >= 0.0)
    {
        feedback.setP(newKp);
        appliedKp = newKp;
    }

    double newKv = kV.getAsDouble();
    if (newKv != appliedKv && newKv >= 0.0)
    {
        feedforward.setKv(newKv);
        appliedKv = newKv;
    }
}"""

SPARKLOOP = """config.closedLoop.pid(KP_DUTY_CYCLE_PER_RPM, 0.0, 0.0);

public void setVelocity(double wheelRpm, double feedforwardVolts)
{
    controller.setSetpoint(
        wheelRpm * MOTOR_ROTATIONS_PER_WHEEL_ROTATION,
        ControlType.kVelocity,
        ClosedLoopSlot.kSlot0,
        feedforwardVolts);
}"""

BEATS = [
    {"screen": _title("The Flywheel as a Subsystem", "Same structure as the elevator: an I O layer, a simulation, and a subsystem"),
     "speak": "The first three lessons built the pieces: the control, the ready check, and the states. This lesson puts them where they belong, in a subsystem with an I O layer, the same shape as the elevator of chapters forty-three and forty-four. Nothing here is new design. The point is how little changes. A flywheel and an elevator differ in their numbers and their control law, and share the structure."},
    {"screen": _bul("The Road Ahead", ["The four files", "The I O interface and its inputs", "The simulation", "The real SPARK MAX implementation", "The subsystem", "What gets logged, tunable gains, and the loop on the SPARK"]),
     "speak": "The plan. The four files. The I O interface and its inputs. The simulation. The real spark max implementation. The subsystem, and how it ties together the earlier lessons. Then what gets logged, tunable gains, and putting the loop on the spark instead."},
    {"screen": _bul("The Files", ["FlywheelIO: inputs and the three things any flywheel I O must do; plain Java", "FlywheelIOSim: a few lines of physics; plain Java", "FlywheelIOSparkMax: units and configuration; needs REV's library and a real controller", "Flywheel: R P M, volts, tolerance, states, commands; never mentions a SPARK"]),
     "speak": "Four files. Flywheel I O: the inputs, and what any flywheel I O must do. It is plain Java. Flywheel I O Sim: a few lines of physics, the made-up flywheel from lesson fifty-five point one. Also plain Java. Flywheel I O Spark Max: a Rev spark max, with its units and its configuration. It needs Rev's library and a real controller, so it does not run on a laptop. And Flywheel: R P M, volts, tolerance, states and commands. It never mentions a spark."},
    {"screen": _bul("Interchangeable Versions", ["As in Lesson 43.2: the subsystem uses the interface and nothing else", "Real, simulated and test versions are interchangeable", "The REV class is text only: checked against REVLib source, not run", "Another vendor: read its documentation, write a new I O class; everything else stays"]),
     "speak": "As in lesson forty-three point two, the subsystem uses the interface and nothing else, so the real, simulated and test versions are interchangeable. The Rev class is text only. It was checked against Rev lib's source, but not run, because it needs the real Rev libraries. Other vendors' libraries have different classes and calls. If the team ever changes controllers, read that vendor's documentation and write a new I O class. The subsystem, the interface, the simulation and the tests stay as they are."},
    {"screen": _code("The I O Interface and Its Inputs", IFACE),
     "speak": "Following lesson forty-seven point two, the inputs class lives inside the interface and carries auto log. It has four fields: connected, velocity in R P M, applied volts, and current in amps. The interface has one method that reads, update inputs, and one that writes, set voltage."},
    {"screen": _bul("Habits Carried Over", ["The unit is in the name: velocityRpm", "appliedVolts is what the controller actually did", "connected starts false", "There is no position: this subsystem never needs one", "No zeroPosition()"]),
     "speak": "The same habits as lesson forty-three point two. The unit is in the name. Applied volts is what the controller actually did. Connected starts false. And there is no position, because this subsystem never needs one, so a flywheel needs no zero position method."},
    {"screen": _code("The Simulation (Abridged)", SIM),
     "speak": "This is lesson fifty-five point one's model, written as an I O. Each update computes an acceleration from the applied voltage, the friction, and the back E M F, and advances the speed by one fixed loop period. As in lesson forty-three point three it never reads the clock, so a run is the same on every laptop. Lose R P M is an extra method of this class only. A test calls it to pretend a game piece took some speed, which is how the tables of the last two lessons were produced."},
    {"screen": _code("The SPARK MAX Implementation", SPARK),
     "speak": "The real implementation, for the controller we use now. Read it against lesson forty-three point two's elevator version. The constructor builds a configuration with coast idle mode and a forty amp smart current limit, then sends it and saves it. Update inputs reads the velocity signal. Connected is true only when the signal is valid. The velocity is divided by the gear ratio, and the voltage is the applied output times the bus voltage."},
    {"screen": _bul("Three Lines Differ From the Elevator", ["IdleMode.kCoast: spin down at 0 volts; the elevator used brake", "Velocity only: motor R P M divided by the ratio gives wheel R P M; no divide by 60", "40 A smart current limit: an example; a decision made with a mentor"]),
     "speak": "Three lines differ, and each is about the flywheel. Coast mode. At zero volts the flywheel spins down instead of stopping hard. The elevator used brake mode. Velocity only. Rev lib reports it in R P M of the motor, so the I O divides by the ratio of motor turns to wheel turns, one here, an example, to give the wheel's R P M. No divide by sixty is needed, because the velocity is already per minute. And a current limit chosen for the spin-up. A flywheel at spin-up pulls a lot of current for a short time, so forty amps is an example, and the real number is a decision for the robot, made with a mentor."},
    {"screen": _bul("Everything Else Is the Same", ["The device is made from a CAN port, an ID and a motor type", "Configuration is sent with configure(...) and saved", "connected is true only when the signal is valid", "CAN I D 12 is an example, not one of the team's"]),
     "speak": "Everything else is the same. The device is made from a C A N port, an I D, and a motor type. The configuration is sent and saved. Connected is true only when the signal is valid. The C A N I D twelve is an example, not one of the team's."},
    {"screen": _bul("The Subsystem: Its Parts", ["Constants: max setpoint 5000, tolerance 50, ready window 0.25 s, 12 volts", "Example gains: kS 0.2, kV 0.002, kP 0.01", "Controllers: PIDController, SimpleMotorFeedforward, a RISING Debouncer", "Facts: spinRequested, feedRequested, ready, setpointRpm, commandedVolts"]),
     "speak": "Now the subsystem. It holds its constants: a maximum setpoint of five thousand R P M, a tolerance of fifty, a ready window of a quarter second, and twelve volts. It holds the example gains: k S point two, k V point zero zero two, and k P point zero one. It holds the controllers: a P I D controller, a simple motor feedforward, and a rising debouncer. And it holds the facts from the last lesson: spin requested, feed requested, ready, the setpoint, and the commanded volts."},
    {"screen": _code("The Refresh Job and the Control", SUBA),
     "speak": "In the constructor, a refresh job is added to the scheduler's periodic list. Each loop it updates the inputs, records them, and runs the ready filter on the at speed check. That is the one place the debouncer is called. The constructor then sets the coast command as the default. Run control adds the feedforward for the setpoint and the feedback on the speed, logs both parts, and hands the sum to send."},
    {"screen": _code("The One Private Door", SEND),
     "speak": "Send is the one private door to the I O. It limits the voltage to between zero and twelve, and sends nothing when the sensor is not connected, as the elevator's set voltage did. It records the commanded volts, and then sends them to the I O."},
    {"screen": _bul("Find Each Lesson in It", ["55.1: runControl() and the limited send(...)", "55.2: atSpeed() and the rising readyFilter, in the refresh job", "55.3: getState(), request, release, and the feedAllowed trigger", "43.1: addPeriodic for reading and recording; control runs inside commands", "coastCommand() covers the times nothing else does"]),
     "speak": "Find each lesson in it. Lesson fifty-five point one: run control and the limited send. Lesson fifty-five point two: the at speed check and the rising debounce, both in the refresh job, once per loop. Lesson fifty-five point three: get state, request, release, and the feed allowed trigger. And lesson forty-three point one: the refresh job runs through the scheduler's add periodic, because it reads and records and controls nothing. The control runs inside commands, and a low priority default command, coast, covers the times when nothing else does."},
    {"screen": _bul("What Gets Logged (1): Inputs", ["processInputs records four inputs under Flywheel/ every loop", "Flywheel/Connected, VelocityRpm, AppliedVolts, CurrentAmps", "What the hardware reported"]),
     "speak": "Lesson forty-seven point two's process inputs records the four inputs under Flywheel every loop: connected, velocity R P M, applied volts, and current amps. That is what the hardware reported."},
    {"screen": _bul("What Gets Logged (2): Decisions", ["RealOutputs/Flywheel/SetpointRpm: the speed asked for, after the limit", "CommandedVolts: the voltage the subsystem sent", "IsReady: the debounced ready", "State: IDLE, SPINNING_UP, READY or FEEDING", "FeedforwardVolts and FeedbackVolts: the two parts of the control"]),
     "speak": "Lesson forty-seven point three's annotations record the decisions under real outputs. Setpoint R P M: the speed we asked for, after the limit. Commanded volts: the voltage the subsystem sent. Is ready: the debounced ready. State: idle, spinning up, ready or feeding. And feedforward volts and feedback volts: the two parts of the control, recorded in run control."},
    {"screen": _bul("Reading the Graph", ["Compare CommandedVolts with AppliedVolts: a big gap means a current limit or a fault", "One graph for almost every shooter question: setpoint, speed, voltage, state", "A missed shot, a wheel that never gets ready, a slow spin-up all show up there"]),
     "speak": "Compare the voltage the subsystem sent with the voltage the controller applied. When they differ a lot, look for a current limit or a fault first. And the graph that explains almost every shooter question puts four lines together, from lesson forty-nine point two: the setpoint, the measured speed, the voltage, and the state. A shot that missed, a wheel that never became ready, or a spin-up that took too long all show up there."},
    {"screen": _code("Tunable Gains", GAINS),
     "speak": "Lesson forty-four point three put gains behind a supplier, applied only when they change. The same pattern fits here, with the flywheel's two gains. Each is read, compared with the applied value, and copied into its controller only when it changed and is valid. A negative k V is refused by the feedforward's constructor, which is why the check is there. Run control calls this first. Only the numbers move. The structure does not."},
    {"screen": _bul("Loop on the SPARK Instead", ["Lesson 53.5: the SPARK runs the velocity controller", "Text-only variant of the I O: setVelocity replaces setVoltage", "The subsystem keeps SimpleMotorFeedforward and passes its volts down", "The SPARK supplies the feedback"]),
     "speak": "Lesson fifty-three point five explained the other way to close the loop: let the spark run the velocity controller and send it a setpoint. Here is how that looks in this chapter's structure, as a text-only variant of the I O. Only the I O changes shape. The interface gets a velocity method instead of a voltage one, and the subsystem passes its setpoint and its feedforward voltage down."},
    {"screen": _code("The SPARK Closed-Loop Variant", SPARKLOOP),
     "speak": "The four argument set setpoint takes the feedforward in volts, which the spark adds after its own control calculation. So the subsystem keeps the simple motor feedforward, with the same k S and k V, and the spark supplies the feedback."},
    {"screen": _bul("Three Things to Keep Straight", ["The kP is in the SPARK's units: duty cycle per R P M, not volts per R P M", "The velocity setpoint is the motor's R P M: multiply by the ratio", "The loop is on the SPARK: laptop tests check only state and ready logic", "Practice it on the real practice robot with a mentor"]),
     "speak": "Three things to keep straight, all from lesson fifty-three point five. The k P is in the spark's own units, a fraction of the battery voltage per R P M, not volts per R P M, so it is not the number from this chapter. The setpoint for velocity control is the motor's R P M, hence the multiplication by the ratio. And the loop now runs on the spark, so a laptop test can no longer check the feedback, only the state and the ready logic. That is why this chapter's subsystem keeps the control in robot code. There are no exercises on the spark code. Practice it on the practice robot with a mentor."},
    {"screen": _bul("Common Pitfalls (1)", ["Putting decisions in the I O", "Passing motor R P M up as wheel R P M", "Leaving the SPARK in brake mode", "Calling the debouncer from the commands"]),
     "speak": "Pitfalls. Putting decisions in the I O. A clamp or a ready check there would be missing from the simulation and from tests. The I O converts and reports, and the subsystem decides. Passing motor R P M up as wheel R P M. If a gear or belt sits between them, the I O divides by the ratio. Leaving the spark in brake mode, which defeats the coast logic. And calling the debouncer from the commands. Commands run only while they own the flywheel. The refresh job runs every loop, once."},
    {"screen": _bul("Common Pitfalls (2)", ["Logging an input as an output", "Mixing the SPARK's gains with W P I Lib's", "Copying a vendor class for another controller"]),
     "speak": "More pitfalls. Logging an input as an output. Velocity R P M is already in the log, and a second copy under real outputs can drift out of step. Mixing the spark's gains with W P I Lib's. Volts per R P M and duty cycle per R P M look alike and differ by about a factor of twelve. Never copy one into the other. And copying a vendor class for another controller. Libraries differ, so check the vendor's documentation and change only the I O class."},
    {"screen": _bul("Key Takeaways", ["Same four files as the elevator: I O interface with @AutoLog inputs, simulation, real implementation, subsystem", "Inputs: velocityRpm for the wheel, appliedVolts, currentAmps, connected; no position", "The SPARK MAX I O is text only: coast mode, a current limit, motor to wheel R P M", "Subsystem: runControl, one private send, a once-per-loop ready check, derived state, commands with whenExited", "Log inputs and decisions; read setpoint, speed, voltage and state together", "Tunable gains are suppliers; the loop on the SPARK changes only the I O"]),
     "speak": "Takeaways. The flywheel has the same four files as the elevator. The inputs carry velocity R P M for the wheel, applied volts, current amps, and connected, with no position. The spark max I O is text only: it sets coast mode and a current limit, and converts the motor's R P M to the wheel's. The subsystem combines lessons fifty-five point one to three. Log the inputs and the decisions, and read the setpoint, speed, voltage and state on one graph. Tunable gains slot in as suppliers. The loop can also run on the spark, which changes only the I O."},
    {"screen": _bul("Try It Yourself (1): Wire It Up", ["1. Add FlywheelIO, FlywheelIOSim and Flywheel; AdvantageKit writes the AutoLogged class", "2. FlywheelIOSim io = new FlywheelIOSim(); Flywheel flywheel = new Flywheel(io);", "   driver.rightTrigger().whileTrue(flywheel.shootCommand(3000.0));", "3. Simulate, Teleoperated, hold the button; open the log in AdvantageScope"]),
     "speak": "Steps use the plain Java files from this lesson, in simulation. The real spark class is left out. Step one: add the three plain Java files with the same package line as Robot dot java. Your project already has AdvantageKit, which writes the auto logged inputs class when it builds. Step two: in Robot dot java, create the simulation I O in a variable, create the subsystem with it, and make it shoot while the right trigger is held. Step three: run simulation, click teleoperated, hold the button, and open the log in advantage scope."},
    {"screen": _bul("Try It Yourself (2): Read the Graph", ["3. Graph SetpointRpm, VelocityRpm, CommandedVolts: 12 V while accelerating, near 6.2 V at 3000", "4. State: SPINNING_UP about 2 s, then FEEDING", "5. A spare button that calls io.loseRpm(300.0): press it while FEEDING; what does the state do? How long until FEEDING returns? (0.82 s)", "6. git restore, or delete the added files"]),
     "speak": "Step three: add the setpoint, velocity and commanded volts to a line graph. The voltage should sit at twelve while the wheel accelerates, then settle near six point two as the speed reaches three thousand. Step four: add the state. It should be spinning up for about two seconds, then feeding. Step five: wire a spare button that calls lose R P M with three hundred, a simulation-only press that pretends a game piece left. Press it while feeding. What does the state do, and how long before feeding returns? On the course's code checker it was point eight two seconds. Step six: git restore, or delete the added files. Do not commit."},
]
