import html as _h

EYEBROW = "Ch. 52 &middot; Troubleshooting II: CAN and Simulation"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, t) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (h2, lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (h2, _h.escape(code, quote=False)))


DEVICE = """public class CanDevice
{
    public final String bus;
    public final String kind;
    public final int id;

    public CanDevice(String bus, String kind, int id)
    {
        this.bus = bus;
        this.kind = kind;
        this.id = id;
    }

    // Two devices with the same identity conflict.
    public String identity()
    {
        return bus + " " + kind + " " + id;
    }
}"""

CHECKS = """public class CanChecks
{
    // Returns each conflicting identity once.
    public static List<String> findConflicts(List<CanDevice> devices)
    {
        Set<String> seen = new HashSet<>();
        List<String> conflicts = new ArrayList<>();

        for (CanDevice device : devices)
        {
            String identity = device.identity();
            boolean isNew = seen.add(identity);

            if (!isNew && !conflicts.contains(identity))
            {
                conflicts.add(identity);
            }
        }
        return conflicts;
    }
}"""

TEST = """class CanIdsTest
{
    @Test
    void noTwoDevicesShareAnIdentity()
    {
        List<String> conflicts = CanChecks.findConflicts(Constants.CAN_DEVICES);

        assertTrue(conflicts.isEmpty(), "Conflicting devices: " + conflicts);
    }
}"""

FAULTS = """// At startup: configure() returns an error code. Look at it.
REVLibError result = leader.configure(
    config, ResetMode.kResetSafeParameters, PersistMode.kPersistParameters);
if (result != REVLibError.kOk)
{
    System.out.println("Elevator leader configure failed: " + result);
}

// Every loop: the SPARK's own faults, and whether the reading is recent.
Signal<SparkBase.Faults> faults = leader.getFaults();
boolean canFault = faults.get().can;
boolean answering = faults.isValid();"""

ALERT = """private final Alert leaderCanAlert =
    new Alert("elevatorLeaderCan", "Elevator leader: CAN fault or no answer", Alert.Level.HIGH);

// In the loop:
leaderCanAlert.set(faults.get().can || !faults.isValid());"""

BEATS = [
    {"screen": _title("Vendor Tools and Duplicate IDs", "Finding a conflict, and catching it before the robot leaves the pit."),
     "speak": "Lesson fifty-two point one was about wires. This lesson is about the other cause that fills the troubleshooting stories of every team: two devices with the same I D. It also covers the tools that let you see the bus from a laptop, and the checks your own code can make. Lesson forty-one point two taught you how I D s are built and set, so this lesson spends its time on finding a conflict, and catching it before the robot leaves the pit."},
    {"screen": _bul("The Road Ahead", ["Windows onto the bus: the vendor tools", "The rule for a conflict, and what a duplicate looks like", "Finding it, step by step", "One table, checked by a test", "Faults and stale data in code, and alerts"]),
     "speak": "Here is the plan. The tools that show the bus from a laptop. The rule for what counts as a conflict, and what a duplicate looks like. Finding one, step by step. Putting every device in one table and checking it with a test. And then faults and stale data in code, with an alert to show them."},
    {"screen": _bul("Assumed From Earlier", ["Lesson 41.2: how IDs are built and set", "Lesson 40.1 and 40.2: alerts", "Lessons 32.1 to 32.3: unit tests", "All IDs, bus names and devices here are made up"]),
     "speak": "This lesson assumes lesson forty-one point two on I D s, lessons forty point one and forty point two on alerts, and lessons thirty-two point one to thirty-two point three on unit tests. All I D s, bus names and devices in the examples are made up. Your wiring sheet has the real ones."},
    {"screen": _bul("Windows Onto the Bus (1)", ["REV Hardware Client 2: one SPARK or the PDH over USB-C, its CAN ID, faults, firmware", "One device at a time; a SPARK Flex has a CAN lockout; Windows and Mac", "Required for REVLib 2026 or newer", "Phoenix Tuner X: CTRE devices on the Devices page"]),
     "speak": "No single tool shows everything. Each shows a different slice. The rev hardware client two shows one spark or the P D H, connected to your laptop by U S B C: its can I D, its faults, its firmware. It talks to one device at a time, a spark flex has a can lockout, and it runs on Windows and Mac. Rev says anyone using rev I O N products with rev lib twenty twenty-six or newer must use version two. Phoenix tuner X shows C T R E devices, like the pigeon two, on the robot's bus, on its devices page."},
    {"screen": _bul("Windows Onto the Bus (2)", ["Phoenix Tuner X marks two same-model, same-ID devices with a red device card and a message", "It has a Self Test for the Pigeon 2's lights and fault", "AdvantageScope with Phoenix Diagnostics: live CTRE signals, no code setup, Phoenix 6 only", "REV's Status Logger: on by default; AdvantageScope opens .revlog files"]),
     "speak": "Phoenix tuner X marks two devices of the same model with the same I D with a red device card and a message. It also has a self test for the pigeon two's lights and fault. Advantage scope's documentation says it needs no setup in your code, and that you choose phoenix diagnostics when you connect to the robot or the simulator. It covers phoenix six devices only. Rev's status logger records the can status messages from rev devices. Rev says it is on by default and needs no setup, and advantage scope opens its rev log files directly. Where the files are stored on a system core is not in the pages we captured, so ask a mentor."},
    {"screen": _bul("Windows Onto the Bus (3)", ["FIRST Driver Station: a Reporting tab with versions and CAN device information", "The captured pages do not say which CAN information it shows", "Open it on a real robot with a mentor and write down what you find", "Your own code: works in a match, with no laptop on the bus"]),
     "speak": "The first driver station has a reporting tab, whose pages say it shows versions and information about can devices and D S resources. The captured pages do not say which can information it shows or how it is laid out, so open it on a real robot with a mentor and write down what you find. And your own code works in a match, with no laptop on the bus, as the rest of this lesson shows."},
    {"screen": _bul("A Correction to Lesson 41.2", ["Lesson 41.2 mentioned the Driver Station's CAN/Power tab for utilization", "That tab belongs to the older Driver Station", "In 2027, read utilization with RobotController.getCANStatus(bus)", "Use the Reporting tab for what it offers"]),
     "speak": "A correction. Lesson forty-one point two said the driver station's can slash power tab shows bus utilization. That tab belongs to the older driver station, and the twenty twenty-seven first driver station's pages do not list it. In twenty twenty-seven, read utilization with robot controller dot get can status, as lesson fifty-two point one did, and use the reporting tab for what it offers."},
    {"screen": _bul("The Rule for a Conflict", ["Two devices conflict only when manufacturer, device type, device number and bus all match", "SPARK 10 and Pigeon 2 10: no conflict", "Two SPARKs with ID 10, same bus: conflict", "Two SPARKs with ID 10 on CAN_S0 and CAN_S1: no conflict", "A box of new devices: all ship at ID 0"]),
     "speak": "From lesson forty-one point two: two devices conflict only when everything matches. The same manufacturer, the same device type, the same device number, and the same bus. So a spark with I D ten and a pigeon two with I D ten do not conflict, since the manufacturer and type differ. Two sparks with I D ten on the same bus do conflict. Two sparks with I D ten on different buses, can S zero and can S one, do not, because each bus is its own wire. And a box of new sparks is a conflict waiting to happen, because rev and C T R E devices ship with I D zero. Most teams give every device a different number anyway, because it makes the wiring sheet easy to read. The rule matters when you are deciding whether something can be the cause."},
    {"screen": _bul("What a Duplicate Looks Like", ["Two devices act as one: a command to the elevator also moves the intake", "A device that appears and disappears, or readings that jump between two sources", "A red device card in Phoenix Tuner X", "REVLibError kDuplicateCANId, next to kCANDisconnected and kInvalidCANId", "Works alone, fails in the chain: also a wiring fault, so separate them"]),
     "speak": "What does a duplicate look like? Two devices act as one: a command to the elevator also moves the intake, or a motor that you did not command moves. A device appears and disappears in a tool, or readings jump between two sources. A red device card shows in phoenix tuner X. Rev lib reports an error code named k duplicate can I D, next to k can disconnected and k invalid can I D. And a device works alone but fails in the chain. That also happens with a wiring fault, so a duplicate and a loose connector can look the same, which is why C T R E says to separate them."},
    {"screen": _bul("Finding It, Step by Step (1)", ["1. Compare the three copies of the list: wiring sheet, device labels, constants in code", "2. Look at the tools: a red card in Phoenix Tuner X, faults and errors from your code", "3. Separate wiring from IDs, with the robot off while changing breakers and wires"]),
     "speak": "Finding a duplicate, step by step. One: compare the three copies of the list, the wiring sheet, the labels on the devices, and the constants in the code. Two entries with the same bus, type and number on the sheet or in the code are already a finding. Two: look at the tools. Open phoenix tuner X and look for a red card, and look at the faults and errors your code reports. Three: separate wiring from I D s, with the robot off while you change breakers and wires, and with a mentor."},
    {"screen": _bul("Separating Wiring From IDs", ["Way 1: controller to one device only; power up, find it, change its ID, label it, repeat", "Way 2: leave the wiring, pull the breakers so only one device is powered, restore one at a time"]),
     "speak": "Ctre's guide gives two ways to separate them. In the first, connect the controller to one device only, power up, find it in the tool, change its I D, label it, and repeat for every device. In the second, leave the wiring and pull the breakers so that only one device is powered, then restore them one at a time."},
    {"screen": _bul("Finding It, Step by Step (2)", ["4. Make a device identify itself: SPARK's fast white and magenta blink", "Ask for ID 4: if two devices flash, you found the pair", "5. Fix one device: connect by USB, change its ID, label it, update the constants", "Then all three copies agree again; all devices appear, no red lights"]),
     "speak": "Four: make a device identify itself. Rev's L E D page lists a device identify pattern, a fast white and magenta blink, which a spark shows when it is asked to point itself out. How you ask for it is not in the captured pages, so ask a mentor. If you ask for I D four and two devices flash, you have found the pair. Five: fix one device. Connect it by U S B, change its I D, label it with the new number, and update the constants. Then check the wiring sheet, so all three copies agree again. At the end, C T R E says all devices should appear and none of their lights should be red."},
    {"screen": _bul("One Table, Checked by a Test", ["A human comparing three lists will miss one; a computer will not", "Put every device's bus, kind and ID in one table in the code", "A test checks the table every time the project builds (Lessons 32.1 to 32.3)", "The checker is plain Java, so it runs anywhere"]),
     "speak": "A human comparing three lists will miss one. A computer will not. If every device's bus, kind and I D lives in one table in the code, a test can check the table every time the project builds. The checker is plain Java, so it runs anywhere, and you will write your own version in the exercises."},
    {"screen": _code("The CanDevice Class", DEVICE),
     "speak": "Here is a small class for one row of the table. A can device has a bus name, a kind, such as spark or pigeon, and an I D number. Its identity method joins the three into one string. Two devices with the same identity conflict."},
    {"screen": _code("The Checker", CHECKS),
     "speak": "And here is the checker. Find conflicts takes a list of devices and returns each conflicting identity once. It keeps a set of identities already seen. For each device, it tries to add the identity to the set. Set dot add returns false when the value was already there, which is how the loop notices the second device. The kind string is how the check knows a spark and a pigeon two with the same number are fine."},
    {"screen": _code("The Unit Test", TEST),
     "speak": "In the robot project, a unit test calls the checker on the constants table, and asserts that the list of conflicts is empty, with a message that names the conflicting devices. Constants dot can devices is a list of can device objects that you would add to your constants. The test cannot know what is really on the robot, so it catches only a mistake in the table, such as a copy-and-paste I D. The real devices still need the tools. But a duplicate that never gets into the code can never fail a match."},
    {"screen": _bul("Faults and Stale Data in Code", ["A SPARK reports its own faults", "REVLib marks readings that are old or came with an error", "Both let your code notice a device that has dropped off the bus", "Checked against REVLib 2027"]),
     "speak": "A spark reports its own faults, and rev lib marks readings that are old or came with an error. Both let your code notice a device that has dropped off the bus. These calls are checked against rev lib twenty twenty-seven."},
    {"screen": _code("Checking configure and Faults", FAULTS),
     "speak": "At startup, configure returns an error code. Look at it: if the result is not k ok, print one line saying the elevator leader configure failed, with the result. Then, every loop, ask the spark for its faults. That gives a signal. Its value has a can flag, and its is valid method says whether the reading is recent."},
    {"screen": _bul("Check Once, Do Not Print in the Loop", ["Check configure once at startup: one console line costs nothing", "Do not print from the loop", "isValid() is false when the value is old or came with an error; getError() says which", "An invalid reading can still be read with get(), but may be out of date"]),
     "speak": "Check configure once at startup, where one line in the console costs nothing. Do not print from the loop. Is valid is false when the value is old or came with an error, and get error on the same signal says which one. Rev's source says an invalid reading can still be read with get, but it may be out of date. So a device that has left the bus keeps showing its last value unless you check."},
    {"screen": _code("Show It With an Alert", ALERT),
     "speak": "To show the problem to people, use an alert instead of a print. Create an alert with a key, a message, and a high level. In the loop, set it to true when the can fault is on, or the reading is not valid. An alert shows only while it is set to true, so it goes away on its own when the device comes back."},
    {"screen": _bul("Utilization, Briefly", ["Lesson 41.2 explains why a busy bus is a problem and how to slow unread signals", "New: the tools tell you who is talking (a .revlog file, Phoenix Diagnostics)", "New: CTRE says raising signal frequency raises utilization; above about 90 percent can cause indeterminate behavior", "Raise one signal's rate at a time and watch your baseline"]),
     "speak": "If the bus is too busy, lesson forty-one point two explains why and how to slow signals that nobody reads. Two things are new here. First, the tools above tell you who is talking: advantage scope with a rev log file, or phoenix diagnostics, shows the signals a device sends. Second, C T R E's own guide says that increasing signal frequency also increases utilization, which at high levels, above about ninety percent, can cause indeterminate behavior. Raise one signal's rate at a time, and watch the number you recorded as a baseline."},
    {"screen": _bul("Common Pitfalls (1)", ["Leaving new devices at ID 0: set every ID before assembling the bus, and label it", "Assuming a SPARK and a Pigeon 2 with the same number conflict", "Assuming two SPARKs with the same number on different buses conflict", "Changing IDs with the whole chain connected"]),
     "speak": "Pitfalls. Leaving new devices at I D zero. Set every I D before the bus is assembled, one device at a time, and label it. Assuming a spark and a pigeon two with the same number conflict; they do not, so do not waste an hour renumbering a robot that is fine. Assuming two sparks with the same number on different buses conflict; they do not either. And changing I D s with the whole chain connected, because then you cannot tell which device you changed."},
    {"screen": _bul("Common Pitfalls (2)", ["Trusting the constants file: it shows what the code expects, not what is on the robot", "Ignoring the return value of configure", "Treating a stale reading as a good one", "Using the first REV Hardware Client", "Fixing the ID and forgetting the sheet"]),
     "speak": "More pitfalls. Trusting the constants file, which shows what the code expects, not what is on the robot. Ignoring the return value of configure, which tells you at startup when a device did not answer. Treating a stale reading as a good one. Using the first rev hardware client, when for rev lib twenty twenty-six or newer, rev says to use hardware client two. And fixing the I D and forgetting the sheet. The wiring sheet, the label and the constants must change together."},
    {"screen": _bul("Key Takeaways", ["Conflict needs the same maker, type, number and bus; new devices ship at ID 0", "Hardware Client 2 for SPARK and PDH, Phoenix Tuner X for CTRE (red card), AdvantageScope and Status Logger for signals", "Compare sheet, labels and constants, then isolate one device at a time, robot off", "One table in code, checked by a unit test", "Check configure's result and isValid() and the can fault", "Show a bus problem as an alert, not a print in the loop"]),
     "speak": "Takeaways. Two devices conflict only if the manufacturer, type, number and bus all match, and new devices all ship at I D zero. Rev hardware client two shows one spark or P D H over U S B, phoenix tuner X shows C T R E devices with a red card for duplicates, and advantage scope and rev's status logger show the signals devices send. Find a duplicate by comparing the sheet, the labels and the constants, then isolate devices one at a time with the robot off. Put every device in one table in the code and check it with a unit test. Check the return value of configure at startup, and check is valid and the can fault, so the code notices a missing device. And show a bus problem as an alert, not as a print in the loop."},
    {"screen": _bul("Try It Yourself", ["With a mentor: open Hardware Client 2, find a SPARK's CAN ID, compare with its label", "Open Phoenix Tuner X: write the Pigeon 2's ID and firmware version", "Ask what the Reporting tab shows about CAN devices", "Scratch project: a CanDevice list with a deliberate duplicate; CanChecks should list it", "Write the unit test; it should fail, then pass when the duplicate is removed", "In simulation: flip an alert by hand with a boolean"]),
     "speak": "The lesson page has a checklist. The first three steps need a Windows or Mac laptop and a mentor: open the rev hardware client two and find a spark's can I D, open phoenix tuner X and write down the pigeon's I D and firmware, and ask what the reporting tab shows. Then, in a scratch copy of your project, build a can device list with a deliberate duplicate and check that the checker finds it, write the unit test and watch it fail and then pass, and add the alert for one device in simulation, using a boolean you flip by hand. Do not commit any of it."},
]
