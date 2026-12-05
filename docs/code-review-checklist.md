# Robot code review checklist (mentors and students)

Written 12-05-2026. Consistency is not learned in one pass through the course, so reviewers look for these
every time. Background: Lesson 18.1 (overriding) and Lesson 38.5 (Op Modes).

## Overriding

- [ ] Every override has `@Override`.
- [ ] The reviewer has read the parent's method. If the override replaces it, nothing important or safety related was dropped.
- [ ] Where the parent's work must always happen, it calls `super`, or (better) the parent method is `final` with a separate method to extend.

## Op Modes and periods

- [ ] Every command, button binding and default command has a period you can name: Auto, Teleop or Anytime.
- [ ] Only things meant to work anytime are set up in the `Robot` constructor. Driver controls are not.
- [ ] Every opmode extends the team's parent class, not `OpMode` directly.
- [ ] No bindings or default commands in an opmode's constructor.
- [ ] Anything scheduled for a period is canceled when that period ends.

## Known start and end state

- [ ] Every mechanism with a goal, state or remembered flag is reset by `resetToSafeState()`.
- [ ] The reset does not touch what the robot knows about the world (pose, gyro heading).
- [ ] The reset uses plain methods, not commands.
