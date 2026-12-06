import html as _h

EYEBROW = "Ch. 63 &middot; Autonomous II"


def _title(h1, sub):
    return ('<div class="scr-title">\n      <div class="scr-eyebrow">%s</div>\n'
            '      <h1>%s</h1>\n      <p class="scr-sub">%s</p>\n    </div>' % (EYEBROW, h1, sub))


def _bul(h2, items):
    lis = "\n".join('      <li><span class="num">%d</span><span>%s</span></li>' % (i + 1, _h.escape(t, quote=False)) for i, t in enumerate(items))
    return '<div class="scr-bullets"><h2 class="scr-h2">%s</h2><ul>\n%s\n    </ul></div>' % (_h.escape(h2, quote=False), lis)


def _code(h2, code):
    return ('<div class="scr-h2" style="text-align:center;">%s</div>\n    <pre class="code"><code>%s</code></pre>'
            % (_h.escape(h2, quote=False), _h.escape(code, quote=False)))


BEATS = [
    {
        'screen': _title("Adjust and Iterate", "Change the right thing, one thing at a time, and know when it is close enough"),
        'speak': "The first run of a path is rarely the last. The robot may cut a corner, end a little short, or finish pointing a few degrees away. This lesson is about changing the right thing, one thing at a time, and knowing when the robot is already close enough. The tools are the ones from lesson sixty-three point five: run in simulation, compare the plan with what happened, and change one thing. Choreo is the team's current path tool and may change. The method in this lesson does not depend on it.",
    },
    {
        'screen': _bul("The Road Ahead", ["Three places to change something", "The tracking gains", "Constraints and the robot settings", "The start pose", "What error is normal", "Change one thing at a time", "Log what actually arrives", "On a real robot"]),
        'speak': "Here is the plan. Three places to change something. The tracking gains. Constraints and the robot settings. The start pose. What error is normal. Change one thing at a time. Log what actually arrives before changing code. And on a real robot.",
    },
    {
        'screen': _bul("Three Places to Change Something", [
            "The plan: waypoints, constraints, the robot settings; in the Choreo app (Lesson 63.2); fixes a path that asks for something the robot cannot do, or the wrong thing",
            "The follower: the tracking gains; in your Drive (Lesson 63.3); fixes a robot that has the ability but does not stay on the plan",
            "The start: the pose the robot starts from; the routine's start pose (Lesson 63.3); fixes everything shifted or turned from the first moment",
        ]),
        'speak': "When a path does not come out the way you wanted, the cause is in one of three places. Learn which is which before you touch anything. The plan: waypoints, constraints and the robot settings. It lives in the Choreo app, from lesson sixty-three point two, and fixes a path that asks for something the robot cannot do, or asks for the wrong thing. The follower: the tracking gains. They live in your Drive, from lesson sixty-three point three, and fix a robot that has the ability but does not stay on the plan. And the start: the pose the robot starts from. It lives in the routine's start pose, from lesson sixty-three point three, and fixes everything that is shifted or turned from the first moment.",
    },
    {
        'screen': _bul("A Good First Question", [
            "Is the robot wrong from the first loop, or does it drift from the plan along the way?",
            "From the first loop is the start",
            "Along the way is the follower or the plan",
        ]),
        'speak': "A good first question is: is the robot wrong from the first loop, or does it drift from the plan along the way? From the first loop is the start. Along the way is the follower or the plan.",
    },
    {
        'screen': _bul("The Tracking Gains", [
            "Lesson 63.3's followTrajectory adds a correction to the plan's own velocity",
            "The correction is the gap between where the robot is and where the plan says it should be, multiplied by a gain",
            "A bigger gain pushes harder to close the gap",
        ]),
        'speak': "Lesson sixty-three point three's follow trajectory adds a correction to the plan's own velocity. The correction is the gap between where the robot is and where the plan says it should be, multiplied by a gain. A bigger gain pushes harder to close the gap.",
    },
    {
        'screen': _bul("The Test Robot's Gains", [
            "Two constants in Constants.Auto, with the values from Choreo's own documentation example",
            "KP_TRANSLATION: used for the x and y controllers; example value 10.0",
            "KP_HEADING: used for the heading controller; example value 7.5",
            "Your gains, and Lesson 63.3's starting 5.0, are starting points that you adjust against your own robot",
        ]),
        'speak': "In the test robot, the gains are two constants in Constants dot Auto, with the values from Choreo's own documentation example. K P translation is used for the x and y controllers, and its example value is ten point zero. K P heading is used for the heading controller, and its example value is seven point five. Those are example numbers. Your gains, and lesson sixty-three point three's starting five point zero, are starting points that you adjust against your own robot.",
    },
    {
        'screen': _bul("What Changing a Gain Does", [
            "Too low: the robot is lazy about closing a gap; it runs a little behind the plan and ends short or off to one side; the gap can grow in a long path",
            "Too high: the robot over-corrects; it may wiggle around the line, or hunt back and forth near the end; it can also ask the wheels for more than they can give",
        ]),
        'speak': "What changing a gain does. Too low: the robot is lazy about closing a gap. It runs a little behind the plan and ends short or off to one side. The gap can grow in a long path. Too high: the robot over-corrects. It may wiggle around the line, or hunt back and forth near the end. A gain this high can also ask the wheels for more than they can give.",
    },
    {
        'screen': _bul("Feedforward Does the Main Work", [
            "The plan's own velocity is already doing most of the driving",
            "If the robot is far from the line, check the plan and the robot's limits first; the gains only correct what is left",
            "Change one gain by a modest step, such as half or double, and run again",
            "Never change the translation and heading gains in the same run",
        ]),
        'speak': "Feedforward does the main work. The plan's own velocity is already doing most of the driving. If the robot is far from the line, check the plan and the robot's limits first. The gains only correct what is left. Change one gain by a modest step, such as half or double, and run again. Never change the translation and heading gains in the same run.",
    },
    {
        'screen': _bul("Constraints and the Robot Settings", [
            "If the robot cannot keep up with the plan even with a decent gain, the plan is optimistic (Lesson 63.5: the robot trails its ghost and the gap grows)",
            "Usually the Choreo app's robot settings (maximum speed, acceleration, mass) are larger than the real drivetrain's (Lesson 63.2)",
            "Two honest choices",
        ]),
        'speak': "If the robot cannot keep up with the plan even with a decent gain, the plan is optimistic. Lesson sixty-three point five listed the sign: the robot trails its ghost and the gap grows. The cause is usually that the Choreo app's robot settings, maximum speed, acceleration and mass, are larger than the real drivetrain's, from lesson sixty-three point two. Then you have two honest choices.",
    },
    {
        'screen': _bul("Two Honest Choices", [
            "1. Make the settings true: measure the real robot and put real values in the Choreo app; generate and save again",
            "2. Add a constraint to the part that is too hard: a tighter speed limit on a sharp corner gives the robot a path it can follow (Lesson 63.2)",
            "Do not fix an optimistic plan by turning the gains up: the robot will fight a plan it can never reach",
            "A slower plan that arrives at the same place is a good plan",
        ]),
        'speak': "One: make the settings true. Measure the real robot and put real values in the Choreo app. Generate and save again. Two: add a constraint to the part that is too hard. A tighter speed limit on a sharp corner, for example, gives the robot a path it can follow. Choreo's documentation lists the constraint types. Do not fix an optimistic plan by turning the gains up. The robot will fight a plan it can never reach. A path with more speed than it needs is also a risk on a real field. A slower plan that arrives at the same place is a good plan.",
    },
    {
        'screen': _bul("The Start Pose", [
            "If the whole path is shifted or turned, look at the start",
            "The start pose comes from the path's first waypoint, and the robot must really be on that spot (Lessons 62.1 and 63.3)",
            "A start a few centimeters off on the real field is a few centimeters off at the end too, because the planner trusts the pose estimate (Lesson 63.5)",
            "Placing the robot on the marked spot, with the heading right, is a repeatable job, not a detail",
        ]),
        'speak': "If the whole path is shifted or turned, look at the start. The start pose comes from the path's first waypoint, and the robot must really be on that spot, from lessons sixty-two point one and sixty-three point three. A start pose that is a few centimeters off in the real field will be a few centimeters off at the end too, because the planner trusts the pose estimate, from lesson sixty-three point five. So on a real robot, placing the robot on the marked spot, with the heading right, is a repeatable job, not a detail.",
    },
    {
        'screen': _bul("Note: Choreo's Frame (1)", [
            "Like Lesson 63.3, this lesson uses Choreo's own field frame: origin at the blue-alliance wall corner, +X toward the red wall, +Y to the left",
            "ChoreoLib mirrors the path for red with fieldLength - x and heading PI - heading",
        ]),
        'speak': "Note: Choreo's frame. This lesson, like lesson sixty-three point three, uses Choreo's own field frame: origin at the blue alliance wall corner, plus X toward the red wall, plus Y to the left. Choreo Lib mirrors the path for red with field length minus x and heading pi minus heading.",
    },
    {
        'screen': _bul("Note: Choreo's Frame (2)", [
            "This is different from the 2027 center-origin frame of Chapter 46, and the two fields are not mirrored the same way",
            "Chapter 46's field is rotated for the other alliance, while Choreo's flip is a mirror",
            "Some flip or mirror step will almost always be needed between the two",
            "These facts are kept in note blocks so they are easy to update when Choreo's updated code is released",
        ]),
        'speak': "The note continues. This is different from the WPILib twenty twenty-seven center origin frame of chapter forty-six, and the two fields are not mirrored the same way. Chapter forty-six's field is rotated for the other alliance, while Choreo's flip is a mirror. Some flip or mirror step will almost always be needed between the two. These facts are kept in note blocks so they are easy to update when Choreo's updated code is released.",
    },
    {
        'screen': _bul("What Error Is Normal (1)", [
            "A planner is not a ruler: the robot ends near the end point, not on it",
            "On the test robot in simulation, the first run ended 0.22 m and 2 degrees from the end point",
            "The second run ended 0.18 m and 1.2 degrees from it",
            "Labeled examples from one simulated robot with one path; not a target, and not a limit",
        ]),
        'speak': "A planner is not a ruler. Even with good gains and a good plan, the robot ends near the end point, not on it. How near? On the test robot in simulation, the first run of the path ended zero point two two meters and two degrees from the end point, and the second run ended zero point one eight meters and one point two degrees from it. Those are labeled examples from one simulated robot with one path. They are not a target, and they are not a limit.",
    },
    {
        'screen': _bul("What Error Is Normal (2)", [
            "A path can end tens of centimeters away from its last waypoint and still be working",
            "Two runs of the same path end in similar places, not the same place; if they differ by much more, something is not repeatable (the start, the alliance, or a gyro reset, Lesson 63.5)",
            "What counts as close enough is a question about what comes next",
            "If the next step needs the robot within 10 centimeters, 0.2 m is not close enough; if the robot is just leaving the starting zone, it is plenty",
            "The team decides this, not the code",
        ]),
        'speak': "What they show. A path can end tens of centimeters away from its last waypoint and still be working. Two runs of the same path end in similar places, not the same place. If the two runs of your path differ by much more than that, something is not repeatable: the start, the alliance, or a gyro reset, from lesson sixty-three point five. What counts as close enough is a question about what comes next. If the next step is a mechanism that needs the robot within ten centimeters, zero point two meters is not close enough. If the robot is just leaving the starting zone, it is plenty. The team decides this, not the code.",
    },
    {
        'screen': _bul("What the Simulation Cannot Show", [
            "In simulation the pose estimate equals the truth",
            "So the numbers above have no odometry drift (Lesson 58.4) and no vision correction (Lesson 60.4) in them",
            "On a real robot the estimate drifts and the camera pulls it back, and the error you see on the field has the estimate's error added to it",
        ]),
        'speak': "Also keep in mind what the simulation cannot show. In simulation the pose estimate equals the truth, so the numbers above have no odometry drift, from lesson fifty-eight point four, and no vision correction, from lesson sixty point four, in them. On a real robot the estimate drifts and the camera pulls it back, and the error you see on the field has the estimate's error added to it.",
    },
    {
        'screen': _bul("Change One Thing at a Time", [
            "If you change the gain, a constraint and the start pose together and the robot ends closer, you do not know which one helped",
            "Worse, one may have made things worse while another made them better",
        ]),
        'speak': "If you change the gain, a constraint and the start pose together and the robot ends closer, you do not know which one helped. Worse, one may have made things worse while another made them better.",
    },
    {
        'screen': _bul("The Loop for Each Change", [
            "1. Run first: write down where the robot ended and how far it was from the end point (log the gap, Lesson 63.5), and what it did on the way",
            "2. Pick one cause from the table above, with a reason",
            "3. Make one change and write it down: what, from what value to what value",
            "4. Run it the same way, several times; one run proves little (Lesson 63.5)",
            "5. Compare with the first run: keep the change if it helped, undo it if it did not",
        ]),
        'speak': "The loop for each change. One: run first. Write down where the robot ended and how far it was from the end point, logging the gap as in lesson sixty-three point five, and what it did on the way. Two: pick one cause from the table above, with a reason. Three: make one change and write it down: what, from what value to what value. Four: run it the same way, several times. One run proves little. Five: compare with the first run. Keep the change if it helped. Undo it if it did not.",
    },
    {
        'screen': _bul("Log What Actually Arrives", [
            "When the cause is not obvious, find out what the code actually receives before you change it",
            "A dashboard control did nothing; printing every write showed the choice arrived on a different topic than the code was listening to (Lesson 63.4)",
            "A second run started in the wrong place; printing the pose at selection showed it was half a turn off before the robot moved, which led to the gyro reset (Lesson 63.5)",
        ]),
        'speak': "When the cause is not obvious, find out what the code actually receives before you change it. The test project hit this twice. A dashboard control did nothing. The code looked right. Printing every write the dashboard made showed that the choice arrived on a different topic than the code was listening to, from lesson sixty-three point four. Guessing would never have found that. And a second run started in the wrong place. Printing the pose at selection showed it was half a turn off before the robot moved. That led to the gyro reset, from lesson sixty-three point five.",
    },
    {
        'screen': _bul("What to Log for a Path", [
            "The plan's sample, the estimated pose, and the gap: once at the start and then each half second or each loop (Lessons 49.2 and 62.4)",
            "If the first sample and the first estimated pose are far apart before the robot has moved, the problem is the start or the frame, not the gains",
            "If they are close at the start and the gap opens slowly, it is the plan's limits or the gains",
        ]),
        'speak': "For a path, the useful things to log are the plan's sample, the estimated pose, and the gap, once at the start and then each half second or each loop, from lessons forty-nine point two and sixty-two point four. If the first sample and the first estimated pose are far apart before the robot has moved, the problem is the start or the frame. It is not the gains. If they are close at the start and the gap opens slowly, it is the plan's limits or the gains.",
    },
    {
        'screen': _bul("On a Real Robot (1)", [
            "Odometry drifts (Lesson 58.4): wheels slip and the estimate moves away from the real robot; a path that tracks perfectly in simulation can end well off on carpet",
            "Vision corrects the estimate (Lesson 60.4), which can make the pose jump; the follower will turn that jump into sudden velocity; watch for a path that jerks when a tag is seen",
        ]),
        'speak': "Everything above applies on the field, and more. A real robot differs from the simulation in several ways that this lesson cannot test for you. Odometry drifts, from lesson fifty-eight point four. Wheels slip and the estimate moves away from the real robot. A path that tracks perfectly in simulation can end well off on carpet. Vision corrects the estimate, from lesson sixty point four, which can make the pose jump. The follower will turn that jump into sudden velocity. Watch for a path that jerks when a tag is seen.",
    },
    {
        'screen': _bul("On a Real Robot (2)", [
            "Weight, wear and battery change what the robot can do; a robot with a low battery cannot follow a plan it followed an hour ago (Lesson 62.4)",
            "Real obstacles exist, and so do other robots",
            "Change gains in small steps, with the robot on blocks first and the area clear, and keep a mentor and the stop switch ready (Lesson 62.4)",
            "Treat the numbers from simulation as a starting point only",
        ]),
        'speak': "Weight, wear and battery change what the robot can do. A robot with a low battery cannot follow a plan it followed an hour ago, from lesson sixty-two point four. Real obstacles exist, and so do other robots. So: change gains in small steps, with the robot on blocks first and the area clear, and keep a mentor and the stop switch ready. Treat the numbers from simulation as a starting point only.",
    },
    {
        'screen': _bul("Common Pitfalls (1)", [
            "Raising the gains to fix an optimistic plan: make the Choreo robot settings true instead",
            "Changing two things between runs: you cannot tell which one mattered",
            "Judging by one run: run it several times",
            "Treating the simulated error as the real one: it has no drift and no vision in it",
        ]),
        'speak': "Pitfalls. Raising the gains to fix an optimistic plan: make the Choreo robot settings true instead. Changing two things between runs: you cannot tell which one mattered. Judging by one run: run it several times. And treating the simulated error as the real one: it has no drift and no vision in it.",
    },
    {
        'screen': _bul("Common Pitfalls (2)", [
            "A gain too high: the robot wiggles around the line or hunts near the end",
            "Fixing the follower when the start is wrong: if the robot is off from the first loop, look at the start pose and the frame",
            "Chasing a perfect finish: decide what close enough means for the next step, then stop",
            "Changing code before looking at what arrives: log first",
        ]),
        'speak': "More pitfalls. A gain too high: the robot wiggles around the line or hunts near the end. Fixing the follower when the start is wrong: if the robot is off from the first loop, look at the start pose and the frame. Chasing a perfect finish: decide what close enough means for the next step, then stop. And changing code before looking at what arrives: log first.",
    },
    {
        'screen': _bul("Key Takeaways", [
            "A wrong result comes from the plan, the follower or the start; work out which before changing anything",
            "The plan's own velocity does most of the work; the tracking gains correct what is left; too low trails, too high wiggles",
            "If the robot cannot keep up, make the Choreo robot settings true or add a constraint; do not hide it with gains",
            "A path ends near its end point: the test robot ended 0.22 m and 2 degrees, then 0.18 m and 1.2 degrees, off; labeled examples, not a target",
            "Change one thing, run several times, compare, and write it down",
            "Log what actually arrives before changing code",
            "Odometry drift and vision correction are not visible in simulation, so the field is still the real test",
        ]),
        'speak': "Takeaways. A wrong result comes from the plan, the follower or the start. Work out which before changing anything. The plan's own velocity does most of the work, and the tracking gains correct what is left. Too low trails, too high wiggles. If the robot cannot keep up, make the Choreo robot settings true or add a constraint. Do not hide it with gains. A path ends near its end point. The test robot ended zero point two two meters and two degrees, then zero point one eight meters and one point two degrees, off: labeled examples from one simulated robot, not a target. Change one thing, run several times, compare, and write it down. Log what actually arrives before changing code. And odometry drift and vision correction are not visible in simulation, so the field is still the real test.",
    },
    {
        'screen': _bul("Try It Yourself", [
            "Your laptop, your robot project, in simulation (Lesson 31.3), with the path and logging from Lessons 63.2, 63.3 and 63.5; do not commit these changes",
            "1. Run your path three times; write down the distance and heading error at the end; how much do the three differ?",
            "2. Write down your current gains; predict what halving the translation gain will do",
            "3. Halve only the translation gain and run three times; was your prediction right?",
            "4. Put it back; now double the translation gain and run three times; does the robot wiggle?",
            "5. Restore the gain; copy the path in Choreo with the speed limit lowered on one corner and run that",
            "6. Log the first plan sample and the first estimated pose for one run; how far apart are they before the robot moves?",
            "7. List three things that would be different on the real robot, and one way you would check each",
            "8. Undo your changes with git restore (Lesson 30.4)",
        ]),
        'speak': "The lesson page has steps to try on your laptop, in your robot project, in simulation, with the path from lessons sixty-three point two and sixty-three point three and the logging from lesson sixty-three point five. They were not run when the lesson was written, so tell a mentor if a name differs. Do not commit these changes. One: run your path three times. For each run, write down the distance and heading error at the end. How much do the three differ? Two: write down your current gains. Predict, in one sentence, what halving the translation gain will do. Three: halve only the translation gain and run three times. Compare with step one. Was your prediction right? Four: put it back. Now double the translation gain and run three times. Look at the line in Advantage Scope. Does the robot wiggle? Five: restore the gain. Make a copy of the path in Choreo with the speed limit lowered on one corner, and run that. What changed in the plan, and what changed in the result? Six: log the first plan sample and the first estimated pose for one run. How far apart are they before the robot moves? Seven: write a short list of three things that would be different on the real robot, and one way you would check each. Eight: undo your changes with git restore, from lesson thirty point four.",
    },
]
