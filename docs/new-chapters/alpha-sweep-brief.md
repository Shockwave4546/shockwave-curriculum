# Sweep: remove "alpha" from student-facing text (Ch.6, 25, 28, 29–45, 47–48)

Written 12-01-2026 (Joe agreed). Rule (see `docs/new-chapters/ch46-brief.md`, first bullet): what students read says
"WPILib 2027" / "REVLib 2027" / "AdvantageKit 2027" — no "alpha", alpha numbers, build numbers ("2027.0.0-alpha-9",
"27.0.0-alpha-7", "26.70.0-alpha-2") or "the alpha-8 source". Ch.46 is the model (already clean).

## What to change (student-facing only)

Lessons, examples, exercises (questions, options, explanations, Coding text and comments), `review/chNN.html`, and
narration scripts `narrated-lessons/_build/chNN/lesson_NN_M.py` (both `screen` and `speak`).

- **Version-stamped behavior** → plain: "In 2027 alpha 8, a mechanism cannot…" → "In WPILib 2027, a mechanism
  cannot…"; "in the alpha 8 source" → "in WPILib's source" (or drop).
- **Alpha-vs-alpha history** (e.g. "older 2027 alphas only have `whenCanceled`", "added in alpha 8") → delete, unless
  students genuinely need it to read code they'll meet; then say "earlier 2027 previews".
- **Install steps with exact versions** → "the 2027 version that the Dependency Manager lists (Lesson 42.1)".
- **Mentor-only caveats** (e.g. "AdvantageKit's build targets alpha 7; nobody tested with alpha 8", "REVLib was built
  for alpha 7") → remove from student text; list each one in your report (the lead moves them into
  `docs/wpilib-version-tracking.md`). Keep a short neutral line where students need to act ("ask a mentor if the
  library isn't listed").
- **Lesson 31.1** (Agent A): keep ONE course-wide note where students install WPILib, e.g. "This course was written for
  WPILib 2027 using its preview releases from late 2026. Some details can change before the season; a mentor confirms
  the version the team uses." No build numbers.
- **Do NOT change provenance:** lines starting "Derived from", "Deck context", `outlineRef:` front matter, `pairsWith:`
  — exact versions stay there.
- **Code:** if a code block (or code comment) contains "alpha", reword the comment; the same block must then be
  identical in lesson, example, exercise, review page and narration screen. Re-run
  `python3 tools/verify_coding_exercises.py <file>` for any exercise whose code changed.
- **Narration:** keep each beat ≤ 90 words, no backslash/backtick/`${` in screens. **Report every changed beat** as
  `NN.M beat K` (1-indexed position in `BEATS`) — the lead deletes those mp3s and re-voices them. Don't renumber or
  add/remove beats.
- Don't rewrite anything else; this is a wording sweep, not an edit pass. Keep meaning identical.

## Checks

`grep -rniE 'alpha|2027\.0\.0|27\.0\.0|26\.70' <your files>` must only hit provenance lines. Run
`tools/check_lesson_review_consistency.py NN` for every chapter you touched (0 issues). Never commit, never install
anything. Local JVM rules as in the ch44-45 brief (anchored pgrep).

## Agents (Sonnet, 2)

- **Agent A:** Ch.6, 25, 28, 29–40 (incl. Lesson 31.1's note).
- **Agent B:** Ch.41–45, 47–48.

Report: files changed per chapter, the grep result, checker results, Piston re-runs, changed narration beats, and the
mentor caveats you removed.
