# Team decisions (running list)

Answers from Joe that lessons and code should follow. Newest first. Version facts and unconfirmed items stay in
`wpilib-version-tracking.md`.

## 12-05-2026
- **Scope:** hardware and team facts in lessons stay (each team has its own equivalents). This file and
  `code-review-checklist.md` stay, as they serve the lessons.
- **Starting position:** selecting an autonomous routine sets that routine's start pose; the drive team is trusted to
  place the robot there. Only before the first enable, so nothing moves it mid-match. It is a field position, not (0, 0).
  Vision corrections belong to full robot design. (`startAt` code not compiled or run.)
- **Bridge to real robot code:** not scheduled. At most an optional, mentor-directed exploration; possible off-season
  project ideas later.
- **Opmode parent classes:** not run in simulation or with a Driver Station/FMS. Left that way on purpose (a Driver
  Station and safety topic, outside the lessons).
- **Library (`/library/`, no sign-in):** also publishes a document for each staff-only track, marked **Draft**.
  Refresh it after lesson changes (academy `scripts/library.py`, then build and deploy).
- **Curriculum Ledger page:** no longer needed (the site's tracks show the contents).
- **No team standards in lessons or in this repo:** lessons say "your team's standard" so students ask. Standards are
  handled elsewhere, with other mentors involved. Entries below are Joe's working answers, not published standards.
- **Laptops:** each student has their own laptop running full WPILib simulation. This is a requirement. VMs (our own
  or cloud, or another team's) are the fallback. A virtual gamepad or key mapping covers a missing controller.
- **The course is an on-ramp**, not the whole thing: lessons teach one piece at a time and are not expected to snap
  together. Students move to a simulated project, then real robot code, as early as possible (a "bridge": a project
  that already runs in simulation, ideas tried in it, a mentor checkpoint, then the team's code).
- **Opmode parent class** is relied on only once it passes a real simulation test (not yet done).
- **Commands:** each has a period (Auto, Teleop, Anytime). **Unknown alliance:** assume Red 1.
- **Autonomous:** a different routine for each starting position; the drive team knows the position and selects the
  routine. Opmode per routine or a menu: depends on the situation. Fallback: any choice in lessons; a "Do Nothing"
  routine may be needed in real matches.
- **Game dependent (no fixed answer):** which side a mechanism faces; camera, coprocessor and mounts; tuning tool.
- **Control loops:** prefer on the motor controller (SPARK) where performance and accuracy allow; swerve almost
  certainly. Stay flexible about the controller.
- **PhotonLib:** the development build is acceptable for now (not yet installed or run).
- **Logs:** stored onboard (USB flash drive, microSD or SSD).
- **Example gains, tolerances, limits and button layouts:** keep as labeled examples until there is a robot.
- **Review of Ch.29-63 and opening tracks to students:** on hold.
