import html as _h

EYEBROW = "Ch. 62 &middot; Autonomous I"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


DO_NOTHING = """@Autonomous(name = "Do Nothing")
public class DoNothingAuto implements OpMode
{
}"""

SELECTABLE = """public enum AfterScore { STAY, LEAVE, PICKUP }

// A field of Robot
final Selectable<AfterScore> afterScore = new Selectable<>();

// In the Robot constructor
afterScore.addDefault("Stay", AfterScore.STAY);
afterScore.add("Leave", AfterScore.LEAVE);
afterScore.add("Pickup", AfterScore.PICKUP);
Tunables.publish("Auto/AfterScore", afterScore);"""

SCORE_THEN_A = """public static Command scoreThen(Drive drive, Flywheel flywheel, AfterScore after)
{
    return Command.noRequirements(coroutine -> {
        coroutine.await(drive.autoDriveCommand(FieldConstants.Blue.Auto.SCORE).withTimeout(Seconds.of(3.0)));
        if (!drive.isAt(FieldConstants.Blue.Auto.SCORE))
        {
            return;
        }
        coroutine.await(score(flywheel).withTimeout(Seconds.of(4.0)));"""

SCORE_THEN_B = """        switch (after)
        {
            case STAY -> {}
            case LEAVE -> coroutine.await(leave(drive));
            case PICKUP -> coroutine.await(
                drive.autoDriveCommand(FieldConstants.Blue.PICKUP).withTimeout(Seconds.of(4.5)));
        }
    }).named("Score Then " + after);
}"""

START = """@Override
public void start()
{
    AfterScore after = robot.afterScore.getSelected();       // read now, not at selection
    routine = Autos.scoreThen(robot.drive, robot.flywheel, after);
    Logger.recordOutput("Auto/Routine", routine.name());
    Scheduler.getDefault().schedule(routine);
}"""

EXPECTED = """Pose2d expected = AllianceFlip.apply(FieldConstants.Blue.Start.MIDDLE);
String problem = Autos.startProblem(robot.drive.getPose(), expected,
    robot.drive.isGyroConnected(), robot.flywheel.getState() == Flywheel.State.IDLE);"""

ONLY_OK = """routine = problem.equals("ok") ? Autos.scoreThen(robot.drive, robot.flywheel, after) : Autos.doNothing();"""

DISABLED = """@Override
public void disabledPeriodic()
{
    Pose2d expected = AllianceFlip.apply(FieldConstants.Blue.Start.MIDDLE);
    Logger.recordOutput("Auto/Ready/AfterScore", robot.afterScore.getSelected().toString());
    Logger.recordOutput("Auto/Ready/ExpectedStart", expected);
    Logger.recordOutput("Auto/Ready/Problem", Autos.startProblem(robot.drive.getPose(), expected,
        robot.drive.isGyroConnected(), robot.flywheel.getState() == Flywheel.State.IDLE));
}"""

BEATS = [
    {"screen": _title("Choosing a Routine", "Picking before the match, and showing what the robot will do"),
     "speak": "A team rarely has one autonomous routine. A partner robot wants the space you meant to drive through, a mechanism breaks before a match, or the drive team wants something simple and sure. Someone has to choose, before the match, and the robot has to do exactly what they chose. This lesson covers how the choice is made, what happens when nobody makes one, and how the drive team can see what the robot is about to do."},
    {"screen": _bul("The Road Ahead", ["The opmode list is the chooser", "A safe default", "A chooser for variations, and when to read it", "Start positions and the alliance flip", "Showing the choice to the drive team"]),
     "speak": "Here is the plan. The op mode list is the chooser. A safe default. A chooser for variations, and when to read it. Start positions and the alliance flip. And showing the choice to the drive team."},
    {"screen": _code("The OpMode List Is the Chooser", DO_NOTHING),
     "speak": "In WPILib twenty twenty-seven the drive team picks the autonomous routine from the Driver Station's list of op modes, as in lessons twenty-five point seven and thirty-six point three. Each routine you want on the list is one small class. This one is annotated with the name Do Nothing. The class, do nothing auto, implements OpMode, and it is completely empty. It schedules nothing, and every method it needs is already a default."},
    {"screen": _bul("Naming the OpModes", ["Give each opmode a name that says what the robot will do, such as \"Leave From Middle\"", "The name is all the drive team sees", "Names must be different from each other", "@Autonomous(group = \"...\") groups related ones in the list"]),
     "speak": "Give each op mode a name that says what the robot will do, such as Leave From Middle, because the name is all the drive team sees. Names must be different from each other, and the group setting on the at Autonomous annotation groups related ones in the list."},
    {"screen": _bul("A Safe Default", ["What does the robot do when somebody forgets to choose, or chooses wrong?", "No opmode selected: the framework creates none, so no routine of yours runs", "A Do Nothing opmode makes \"stay still\" a choice the drive team can see and select on purpose", "A Leave routine drives out of the way: safe only if its straight line is clear"]),
     "speak": "A safe default. Ask what the robot does when somebody forgets to choose, or chooses wrong. If no op mode is selected, the framework creates none, so no routine of yours runs. A Do Nothing op mode makes stay still a choice the drive team can see and select on purpose. A Leave routine drives out of the way. It is only safe if the straight line it drives is clear, which depends on your field, your start spot and your alliance partners."},
    {"screen": _bul("The Safe Fallback", ["Which one is the team's safe fallback: a decision for the drive team and mentors, not the code", "Whatever it is, test it as carefully as the exciting routines", "The simplest routine is the one picked when something is already wrong"]),
     "speak": "Which one the team treats as its safe fallback is a decision for the drive team and mentors, not for the code. Whatever it is, test it as carefully as the exciting routines. The simplest routine is the one that gets picked when something is already wrong."},
    {"screen": _bul("A Chooser for Variations", ["One opmode per combination gets long quickly", "For a variation inside a routine, such as what to do after the shot: a Selectable (Lesson 36.3)", "Create it once, in Robot", "An opmode object is thrown away and made again (Lesson 62.1)"]),
     "speak": "One op mode per combination gets long quickly. For a variation inside a routine, such as what to do after the shot, use a Selectable, from lesson thirty-six point three. Create it once, in Robot, because an op mode object is thrown away and made again, as in lesson sixty-two point one."},
    {"screen": _code("The Selectable", SELECTABLE),
     "speak": "First an enum named after score, with three values: stay, leave and pickup. A field of Robot holds a Selectable of that type. In the Robot constructor, add default adds Stay as the default, then Leave and Pickup are added. Finally tunables publish puts it out under the name Auto slash After Score."},
    {"screen": _bul("What getSelected() Returns", ["It appears under /Tunables/Auto/AfterScore", "getSelected() returns the chosen value", "It returns the default when nothing was chosen, or the stored name no longer matches an option", "So make the default the cautious one: here, stay"]),
     "speak": "It appears under slash Tunables, slash Auto, slash After Score. Get selected returns the chosen value, and returns the default when nothing was chosen, or when the stored name no longer matches an option. So make the default the cautious one: here, stay."},
    {"screen": _code("The Routine Takes the Choice (1)", SCORE_THEN_A),
     "speak": "The routine takes the choice as a parameter, so it can be tested without a dashboard. Score then takes the drive, the flywheel and the after score choice. It awaits the drive to the scoring spot with a three second timeout. If the drive is not at the scoring spot, it returns. Otherwise it awaits the score step with a four second timeout."},
    {"screen": _code("The Routine Takes the Choice (2)", SCORE_THEN_B),
     "speak": "Then a switch on the choice. For stay, do nothing. For leave, await the leave routine. For pickup, await the drive to the pickup with a four point five second timeout. The command is named Score Then, followed by the choice. Selectable and Tunables need WPILib's native libraries, so these blocks are text only."},
    {"screen": _code("Read the Choice in start()", START),
     "speak": "Read the choice in start. It gets the selected value now, not at selection. Then it builds the routine with that choice, logs the routine's name under Auto slash Routine, and schedules it."},
    {"screen": _bul("Why Not Earlier", ["The constructor runs when the opmode is selected, which may be long before the match", "The drive team can change the chooser afterward", "A value copied in a constructor, or in the Robot constructor, is the value from then", "Reading in start() takes the value there when the robot is enabled"]),
     "speak": "Why not earlier? The constructor runs when the op mode is selected, which may be long before the match, and the drive team can change the chooser afterward. A value copied in the constructor, or in the Robot constructor, is the value from then. Reading in start takes the value that is there when the robot is enabled."},
    {"screen": _bul("Start Positions", ["Three start spots on the example field: TOP, MIDDLE and BOTTOM (Lesson 46.3)", "The pose is set once, when the robot code initializes (Lesson 58.3), and the robot is placed on that spot", "Choosing a routine does not move the pose, and autonomous does not reset it", "So each routine states its start, and start() checks it with startProblem (Lesson 62.1)"]),
     "speak": "Start positions. The three start spots of the example field are top, middle and bottom, from lesson forty-six point three. The pose is set once, when the robot code initializes, as in lesson fifty-eight point three, and the robot is placed on that spot. Choosing a routine does not move the pose, and autonomous does not reset it. So each routine states the start it was written for, and start compares it with the estimate using start problem, from lesson sixty-two point one."},
    {"screen": _code("The Expected Start", EXPECTED),
     "speak": "The expected pose is the blue middle start with the alliance flip applied. Then problem is the answer from start problem, given the drive's pose, the expected pose, whether the gyro is connected, and whether the flywheel's state is idle."},
    {"screen": _code("Run Only When the Answer Is ok", ONLY_OK),
     "speak": "In start, run the routine only when the answer is ok. For example, the routine is the score then routine if the problem equals ok, and otherwise the do nothing routine. A routine written for the top spot, chosen while the pose was set for the middle spot, answers pose not at start and should not move. Is gyro connected is a method on the team's Drive that returns the gyro's connected input. How a team that uses more than one start spot tells the code which one to set at initialization is a procedure to agree with your mentors. This course does not choose it for you."},
    {"screen": _bul("The Alliance Flip", ["Spots are written for blue and flipped when used (Lesson 46.4)", "Here: inside autoDriveCommand, inside isAt, and where expected is made in start()", "Nothing chosen on a dashboard needs a \"red version\"", "Do not flip a pose and keep it in a field", "Do not flip it again after a command already did"]),
     "speak": "The alliance flip. Spots are written for blue and flipped when used, as in lesson forty-six point four. In this chapter that happens inside auto drive command, inside is at, and where the expected pose is made in start. Nothing chosen on a dashboard needs a red version: the same choice works for both alliances. Do not flip a pose and keep it in a field, and do not flip it again after a command already did."},
    {"screen": _code("Showing What Would Happen", DISABLED),
     "speak": "The last chance to catch a wrong choice is before the match, while the robot is disabled. Disabled periodic runs then, so log what would happen. It makes the expected pose. Then it logs, under Auto slash Ready, the selected after score choice, the expected start, and the start problem."},
    {"screen": _bul("The Pre-Match Check", ["With the NetworkTables receiver of Lesson 47.4, these are visible live under /AdvantageKit", "Read three things out loud: the opmode name on the Driver Station, the chooser's value, the start problem", "The start problem should say ok", "Draw ExpectedStart on the 2D Field tab next to the robot's pose (Lesson 49.4)", "A wrong alliance or spot is then obvious"]),
     "speak": "With the network tables receiver of lesson forty-seven point four, these values are visible live, under slash AdvantageKit. A good pre-match check reads three things out loud: the op mode name on the Driver Station, the chooser's value, and the start problem, which should say ok. Draw the expected start on the two D Field tab next to the robot's pose, as in lesson forty-nine point four, and a wrong alliance or spot is obvious."},
    {"screen": _bul("Common Pitfalls (1)", ["Reading the chooser in a constructor: read it in start()", "Creating the Selectable in an opmode: create and publish it once in Robot", "A default that moves: make the default the cautious option", "A chooser with no default: getSelected() returns null"]),
     "speak": "Pitfalls. Reading the chooser in a constructor: the drive team can change it afterward, so read it in start. Creating the Selectable in an op mode: op mode objects come and go, so create and publish it once in Robot. A default that moves: get selected falls back to it when nothing is chosen, so make it the cautious option. And a chooser with no default: get selected returns null."},
    {"screen": _bul("Common Pitfalls (2)", ["Opmode names that do not say what happens: \"Auto 2\" tells the drive team nothing", "A routine for one start spot with the pose set for another: check the expected start", "Flipping at startup: the alliance may not be known yet; flip when used", "Never showing the choice: a wrong choice is found only when the robot drives"]),
     "speak": "More pitfalls. Op mode names that do not say what happens: Auto two tells the drive team nothing. Choosing a routine for one start spot with the pose set for another: check the expected start before moving. Flipping at startup: the alliance may not be known yet, so flip when used. And never showing the choice: a wrong choice is found only when the robot drives."},
    {"screen": _bul("Key Takeaways", ["The opmode list chooses the routine: one @Autonomous class per routine, with a clear name", "Have a routine that stays still; decide as a team what the safe fallback is", "A Selectable made once in Robot for variations, cautious default, read in start()", "Each routine states its expected start and checks the estimate; no pose reset in autonomous", "Flip at the moment of use; show the choice, expected start and any problem while disabled"]),
     "speak": "Takeaways. The Driver Station's op mode list chooses the routine: one at Autonomous class per routine, with a clear name. Have a routine that stays still, and decide as a team what the safe fallback is. Use a Selectable created once in Robot for variations, with a cautious default, and read it in start. Each routine states its expected start pose and checks the estimate against it, and the pose is not reset in autonomous. And flip at the moment of use, and show the choice, the expected start and any problem while disabled."},
    {"screen": _bul("Try It Yourself (1)", ["Your laptop, in simulation (Lesson 31.3); do not commit these changes", "1. Add DoNothingAuto and your practice opmode (Lesson 62.1); simulate and find both in the autonomous list", "2. Add AfterScore and the Selectable to Robot; in NetworkTables find Tunables, Auto, AfterScore", "3. Print robot.afterScore.getSelected() in start(); enable without touching the chooser: the default"]),
     "speak": "The lesson page has steps to try on your own laptop, in simulation. They were not run when the lesson was written, so tell a mentor if a name differs on your version, and do not commit these changes. One: add the do nothing auto class and your practice op mode from lesson sixty-two point one, run Simulate Robot Code, and find both names in the autonomous list. Two: add the after score enum and the Selectable to Robot. In the network tables window, find Tunables, then Auto, then After Score. Three: in the practice op mode's start, print the selected value. Enable without touching the chooser, and it should print the default."},
    {"screen": _bul("Try It Yourself (2)", ["4. Disable, change the selection to Pickup, enable again: it prints PICKUP", "5. Move the print into the constructor, select the opmode, then change the chooser and enable; compare", "6. Undo with git restore (Lesson 30.4)"]),
     "speak": "Four: disable, change the selection to Pickup, and enable again. It should print pickup. Five: move the print into the constructor, select the op mode, then change the chooser and enable, and compare what it prints. Six: undo your changes with git restore, from lesson thirty point four."},
]
