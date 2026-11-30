# Ch.29–31 authoring brief (Version Control + Dev Environment)

Written 11-30-2026 for the first batch of the Ch.29–58 FRC topics (order: `OUTLINE.md`, "Ch.29-58").
Agents: read this whole file first. It has two parts: **Part A** (capture sources, one agent) and
**Part B** (write a chapter, one agent per chapter).

## Decisions (Joe, 11-30-2026) — binding

- **Git is taught on the command line, plus where each action lives in VS Code's Source Control panel.**
- **Team workflow:** work on a branch → open a pull request on GitHub → a mentor/lead reviews → merged
  into `main` with **Squash and merge**. `main` is protected.
  **For now only mentors approve and merge** (Joe, 11-30-2026); students get merge rights one at a time later.
- **Catching up with main:** `git merge main` into your branch (or GitHub's "Update branch" button). Rebase
  is taught as *what it is* plus its golden rule (never rebase commits others have), not as the team's way.
- **Learning path:** students first practice alone on **their own personal GitHub repo**; then a mentor
  adds them to the team on GitHub, and they practice together on **the team's shared `git-learning` repo**.
  **Changed by Joe 11-30-2026:** use the real names: the team's GitHub organization `Shockwave4546` and the
  practice repo `https://github.com/Shockwave4546/git-learning`.
- **Students use their own laptops, any OS:** install/setup steps cover Windows, macOS and Linux (WPILib's
  supported systems: 64-bit Windows 11, macOS 15+, Ubuntu 26.04). Driver Station steps refer to the team's
  driver laptop.
- **WPILib 2027, alpha 8** (released 10-30-2026; needs SystemCore image 14+ and FIRST Driver Station
  alpha 7+). 2027 docs: `https://docs.wpilib.org/en/latest/` (confirm on the page that it says 2027).
  Don't teach 2026-only steps (old roboRIO imaging, the 2026 NI Driver Station) except as a clearly
  labelled "if you see older guides" note.
- **Exercises:** multiple choice (MC). Where a lesson has a real sequence of commands/steps, also add a
  Micro-Parsons "put these in order" puzzle (fragments are shell commands; fence the Answer as ```bash).
  No Coding sections (nothing here runs in Piston).
- **New lesson section, "Try It Yourself":** every Ch.29–31 lesson ends (after Key Takeaways) with
  `## Try It Yourself`: a short numbered checklist of real steps on their own repo / `git-learning` /
  their laptop, each with what they should see when it worked. Ungraded.
- **Narration: changed 11-30-2026** — Joe wants narration before his review, so he reviews everything at once.
  Voices: Ch.29 `am_puck`, Ch.30 `bf_emma`, Ch.31 `am_echo`. See Part C.
- **Team number is 4546** (e.g. robot IP `10.45.46.2`), if a number is needed at all.

## The lessons (items)

| Item | Title | Practice on |
|---|---|---|
| 29.1 | Why Version Control? (repo, commit, the staging area, working tree) | concepts |
| 29.2 | Your First Repo (GitHub account, create a personal repo, clone, first commit + push) | own repo |
| 29.3 | Branches (branch, switch, commit, push a branch; good commit messages and small commits) | own repo |
| 29.4 | Working as a Team (joining the team on GitHub, cloning `git-learning`, pull requests, code review etiquette, Squash and merge) | `git-learning` |
| 30.1 | Reading History (log, diff, show, blame) | own repo |
| 30.2 | Catching Up with Main (fetch/pull, merge main into your branch, "Update branch"; what rebase is and its golden rule) | `git-learning` |
| 30.3 | Merge Conflicts (why they happen, reading conflict markers, resolving in VS Code, committing the fix) | `git-learning`, with a partner |
| 30.4 | Undoing Things (restore, amend, revert vs. reset, stash; common "oops" fixes) | own repo |
| 31.1 | The Toolbox (WPILib installer, VS Code + WPILib extension, JDK, Gradle, a robot project's layout) | own laptop |
| 31.2 | Build and Deploy (the WPILib commands, Gradle build/deploy, terminal basics you need) | own laptop |
| 31.3 | Desktop Simulation (run the robot code on the laptop, the Simulation GUI) | own laptop |
| 31.4 | Driver Station, Dashboards and the Robot Network (FIRST DS 2027, a dashboard, team IP scheme, where logs go; ends with a first-day checklist) | driver laptop |

Deck source for each chapter (Team 6328, frozen, read only): `../mechacoder-test/src/lessons/repo-1.js`
(Ch.29), `repo-2.js` (Ch.30), `general-1.js` (Ch.31). Use it for scope/ideas; **don't copy 2026-specific
steps** without checking them against the 2027 docs.

---

## Part A — capture the sources (one agent) — DONE 11-30-2026

Captured: `../other-reference-repo/pro-git/` (GIT 60.1–60.12), `github-docs/` (GITHUB 61.1–61.13),
`wpilib/zero-to-robot/` (WPILIB 21.1–21.18); each folder's README has the page table. Notes: GitHub Docs raw
files contain `{% data reusables… %}` tags (snippets not captured, some sentences incomplete); WPILib RST keeps
directives, no images; there is no GitHub page for *accepting* an org invitation (describe it generically).


Save **verbatim** copies into `../other-reference-repo/` (private repo), following its `README.md`
(provenance lines at the end of every file: `**Captured from:**` / `**Captured on:** 2026-11-30`) and the
style of `wpilib/README.md` (a folder README with a numbering table). Prefer each project's **raw source
files** (they're verbatim by definition) over scraping HTML:

| New ref | Folder | Source (raw files) | License to note in the README |
|---|---|---|---|
| **GIT Unit 60** | `pro-git/` | Pro Git 2nd ed., `github.com/progit/progit2` (AsciiDoc in `book/`) | CC BY-NC-SA 3.0 |
| **GITHUB Unit 61** | `github-docs/` | GitHub Docs, `github.com/github/docs` (Markdown in `content/`) | CC BY 4.0 (docs text) |
| **WPILIB Unit 21** | `wpilib/zero-to-robot/` (+ add Unit 21 to `wpilib/README.md`) | **`github.com/wpilibsuite/wpilib-docs`** `main` (= `docs.wpilib.org/en/latest/`, `version = "2027"`). (frc-docs now holds only hardware/team pages.) | same as the existing `wpilib/` note |

Pages to capture (find the exact files; skip any that don't exist, and say so):

- **Pro Git:** 1.1 About Version Control; 1.3 What is Git?; 2.1 Getting a Git Repository; 2.2 Recording
  Changes; 2.3 Viewing the Commit History; 2.4 Undoing Things; 2.5 Working with Remotes; 3.1 Branches in a
  Nutshell; 3.2 Basic Branching and Merging; 3.5 Remote Branches; 3.6 Rebasing; 7.3 Stashing and Cleaning.
- **GitHub Docs:** creating an account; creating a new repository; cloning a repository; about pull
  requests; creating a pull request; reviewing proposed changes in a pull request; about pull request
  merges (squash); keeping your pull request in sync / updating a PR branch; resolving a merge conflict
  on GitHub; about protected branches; accepting an organization invitation.
- **WPILib (2027):** WPILib installation guide; VS Code basics + the WPILib commands; creating a robot
  program; building and deploying robot code; introduction to robot simulation + the Simulation GUI;
  the FIRST Driver Station (2027); IP configurations / networking basics; SystemCore introduction
  (whatever the 2027 Zero-to-Robot section has).

Rules: fetch with `curl`/`git` only (shallow, sparse checkout is fine) into a temporary folder **outside**
the repos, then copy the files you keep. No new tools or packages. Convert nothing you don't have to
(raw AsciiDoc/Markdown/RST is fine as the "verbatim" copy; name files `NN-short-name.<ext>`). Don't commit.
Final reply: the table of what was captured (ref, file, source URL), anything missing, and the branch used
for frc-docs and why.

---

## Part B — write one chapter (one agent per chapter)

Read first: `docs/exercise-authoring-conventions.md` (all of it; the "2026-09 content audit — conventions now
in force" section binds), `docs/lesson-review-consistency.md`, and one finished chapter as a model for
format: `lessons/ch27-*/`, `examples/ch27-*/`, `exercises/ch27-*/`, `review/ch27.html`. Then the captured
sources for your chapter in `../other-reference-repo/` (Part A) and the deck file named above.

For each item in your chapter, write:

1. `lessons/chNN-<slug>/N.N-<item-slug>.md` — frontmatter `outlineRef` (e.g. `"29.2 — Your First Repo (GIT 60.x, GITHUB 61.x)"`)
   and `status: "new — authored lesson"`; `#` title; `##` sections; `## Common Pitfalls`; `## Key Takeaways`;
   `## Try It Yourself`. End with the provenance lines from `OUTLINE.md` ("Provenance convention"), citing
   the captured files and the deck file.
2. `examples/chNN-<slug>/N.N-<item-slug>.md` — a worked example on a **fresh** scenario (e.g. a student
   walking through a real situation step by step, with the commands and what Git prints).
3. `exercises/chNN-<slug>/N.N-<item-slug>.md` — one MC question (Options A–D, Answer, Why + why each wrong
   option is wrong), plus a Micro-Parsons only where there's a real order (see Decisions). Use **Also
   accepted** for any other valid order.
4. `review/chNN.html` — the chapter's review page, built like `review/ch27.html`, matching the lessons
   verbatim (headings, code blocks, pitfalls, takeaways). Include Try It Yourself if the page structure
   allows it; if the checker can't handle it, say so.
5. **Delete** the placeholder `lessons/chNN-<slug>/NN.1-coming-soon.md`.

Content rules:

- Every command, flag, menu name and output you show must be real: check it against the captured sources
  (or `git help <cmd>` / `git --version` locally; Git on this laptop is real). Show realistic Git output.
- Use the item list above exactly (numbers, titles, scope). Don't teach things from later items or later
  chapters; earlier chapters (Java I/II, Ch.25 command-based) may be referenced.
- Repo names in examples: the student's own repo (e.g. `my-first-repo`) or the team's `git-learning` repo.
  Robot code shown in examples should be tiny and use the course's invented names (`DriveMotor`, etc.).
- Dates in team-facing text: MM-DD-YYYY.
- FRC framing: why this matters on a robot team (build season, "it worked yesterday", two students on one
  file), not generic office examples.

Verify before you finish:

- `python3 tools/check_lesson_review_consistency.py NN` → `TOTAL ISSUES: 0`.
- Every command example you invented: run it in a scratch repo under the session scratchpad or `/tmp`
  (`git init` there; never touch this repo's history) and paste real output.
- Do **not** run `npm`, builds or dev servers (the lead does that, memory-capped). Don't commit. Edit only
  your chapter's files (+ `review/chNN.html`).

Final reply: per item, the files written, the MC answer letter, whether it has a Micro-Parsons, anything
you were unsure of (say it, don't guess), and the checker result.

---

## Part C — narration scripts (one agent per chapter)

Write `narrated-lessons/_build/chNN/lesson_NN_M.py` (one per lesson, e.g. `ch29/lesson_29_1.py`), each defining
`BEATS = [{"screen": '<html>', "speak": "text"}, ...]`, exactly like `narrated-lessons/_build/ch28/lesson_28_*.py`
(read two of those first, and the built page `narrated-lessons/ch28-algorithms-searching-sorting-recursion/28.1-narrated-lesson.html`
to see the screen CSS classes in use: `scr-title`, `scr-eyebrow`, `scr-sub`, `scr-bullets`, `scr-h2`, `pre class="code"`, etc.).
Read `docs/azure-tts-process.md` sections "Writing narration text: never put literal symbols in it", "Acronyms" and
"Building a new chapter", and `docs/kokoro-tts-process.md` "Pronunciation pitfalls" (Kokoro has no SSML).

- First beat is the title screen, eyebrow `Ch. NN &middot; <chapter name>` (names: 29 "Git &amp; GitHub Basics",
  30 "Git: History &amp; Merging", 31 "Dev Environment &amp; Tooling").
- Cover the whole lesson in order: every section, the pitfalls and key takeaways (spoken paraphrase is fine), and a
  short closing beat for Try It Yourself ("the lesson page has a checklist to try on your own laptop").
- **Every code block in the lesson `.md` must appear verbatim** across the beats' screens (a block may be split over
  several beats). Escape `<`, `>`, `&` in screens. Commands/output use `<pre class="code"><code>…</code></pre>`
  without Java syntax spans.
- Speak text: no literal symbols or command syntax read character by character. Say "git commit, dash m" only when
  the flag matters; spell names the way they should sound ("git hub", "V S code", "W P I lib", "Gradle", "four five four six").
  Keep beats short (1-4 sentences).
- Don't synthesize audio and don't run `build_kokoro_batch.py` (the lead does that, memory-capped). Edit only your
  chapter's `_build/chNN/` folder.

Verify: for every lesson, `python3 tools/check_script_code.py <lesson.md> <built html>` needs a built page, which you
won't have — instead run this containment check yourself and report it:
`python3 - <<'X'` … import your `BEATS`, strip tags/unescape the screens, and confirm every fenced block from the
lesson `.md` (after stripping) appears in the joined screen text. Report per lesson: beat count, words of speak text,
and the containment result.
