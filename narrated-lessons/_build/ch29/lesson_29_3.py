BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 29 &middot; Git &amp; GitHub Basics</div>
      <h1>Branches</h1>
      <p class="scr-sub">Never do new work directly on main. Work on a branch.</p>
    </div>''',
        "speak": "You now have a repository and know the commit cycle. This lesson adds the habit that makes teamwork safe: never do new work directly on main. You do it on a branch. You'll practice in the same personal repository, my first repo, from lesson twenty-nine point two.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Branches</h2><ul>
      <li><span class="num">1</span><span><code>main</code> is the code you would load onto the robot right now</span></li>
      <li><span class="num">2</span><span>If everyone edits <code>main</code>, one half-finished change breaks it for everybody</span></li>
      <li><span class="num">3</span><span>A <b>branch</b> is a separate line of development for one task</span></li>
      <li><span class="num">4</span><span>If an experiment goes badly, you never bring it into <code>main</code></span></li>
    </ul></div>''',
        "speak": "Think of main as the code you'd be willing to load onto the robot right now. During build season that code has to keep working while people add the intake logic, tune the shooter, and fix the autonomous routine. If everyone edits main directly, one half-finished change breaks the robot for everybody.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Branches</h2><ul>
      <li><span class="num">1</span><span><code>main</code> is the code you would load onto the robot right now</span></li>
      <li><span class="num">2</span><span>If everyone edits <code>main</code>, one half-finished change breaks it for everybody</span></li>
      <li><span class="num">3</span><span>A <b>branch</b> is a separate line of development for one task</span></li>
      <li><span class="num">4</span><span>If an experiment goes badly, you never bring it into <code>main</code></span></li>
    </ul></div>''',
        "speak": "A branch is a separate line of development. You make a branch for one task, do your commits there, and main stays untouched until the team decides your work is ready. If your experiment goes badly, you simply never bring it into main. That's the safety net from lesson twenty-nine point one.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What a Branch Is</h2><ul>
      <li><span class="num">1</span><span>A branch is just a movable label that points to one commit</span></li>
      <li><span class="num">2</span><span>Making a branch does not copy your files</span></li>
      <li><span class="num">3</span><span><code>HEAD</code> remembers which branch you are on</span></li>
      <li><span class="num">4</span><span>When you commit, the label <code>HEAD</code> points to moves forward</span></li>
      <li><span class="num">5</span><span>The default branch on GitHub is called <code>main</code></span></li>
    </ul></div>''',
        "speak": "Technically, a branch is just a movable label that points to one commit. Making a branch doesn't copy your files. It adds a new label on the commit you're standing on. Git remembers which branch you're on with a special pointer called HEAD. When you commit, the label that HEAD points to moves forward to the new commit. Because branches are so cheap, Git users make a new one for every small task.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">List Your Branches</div>
    <pre class="code"><code>git branch</code></pre>
    <pre class="code"><code>* main</code></pre>''',
        "speak": "List your branches with git branch. The star marks the one you're on. Right now, that's main.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Create and Switch</div>
    <pre class="code"><code>git switch -c intake-notes</code></pre>
    <pre class="code"><code>Switched to a new branch 'intake-notes'</code></pre>''',
        "speak": "Create a new branch and switch to it in one step with git switch dash c.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Check Again</div>
    <pre class="code"><code>git branch</code></pre>
    <pre class="code"><code>* intake-notes
  main</code></pre>''',
        "speak": "Run git branch again. Now the star is next to intake notes, and main is still listed. You can move between branches at any time with git switch and the branch name. For example, git switch main takes you back. When you switch, Git changes the files in your folder to match the branch you switched to.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Commit on a Branch</div>
    <pre class="code"><code>- Intake: one roller, CAN ID 5</code></pre>
    <pre class="code"><code>git add robot-notes.md
git commit -m "Add intake roller to notes"</code></pre>''',
        "speak": "Committing on a branch is the same cycle as before. Add this line to robot notes dot M D, then stage and commit.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Commit Lands on the Branch</div>
    <pre class="code"><code>[intake-notes f8ad84c] Add intake roller to notes
 1 file changed, 1 insertion(+)</code></pre>
    <pre class="code"><code>git switch main</code></pre>''',
        "speak": "Git shows the commit on intake notes. It is not on main. Prove it by switching back to main, and reading the file.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Switching Back to Main</div>
    <pre class="code"><code>Switched to branch 'main'
Your branch is up to date with 'origin/main'.</code></pre>''',
        "speak": "Git says switched to branch main. The intake line is gone from robot notes dot M D, because it's not on main. Run git switch intake notes and the line comes back. Git swaps the files for you.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Both Branches in the Log</div>
    <pre class="code"><code>* f8ad84c (HEAD -&gt; intake-notes) Add intake roller to notes
* 78cea18 (origin/main, origin/HEAD, main) Add robot notes
* 9fefaba Initial commit</code></pre>''',
        "speak": "This picture of the history shows both branches. Git log with oneline, graph, decorate, and all prints it. The new commit has HEAD pointing at intake notes, while main and origin main are still on the older commit.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Push a Branch</div>
    <pre class="code"><code>git push -u origin intake-notes</code></pre>
    <pre class="code"><code>To https://github.com/YOUR-USERNAME/my-first-repo.git
 * [new branch]      intake-notes -&gt; intake-notes
branch 'intake-notes' set up to track 'origin/intake-notes'.</code></pre>''',
        "speak": "So far the branch exists only on your laptop. To put it on git hub, push it. The first time, tell Git which git hub branch it should be linked to, with git push dash u origin and the branch name. Read it as, push my intake notes branch to origin.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Push a Branch</div>
    <pre class="code"><code>git push -u origin intake-notes</code></pre>
    <pre class="code"><code>To https://github.com/YOUR-USERNAME/my-first-repo.git
 * [new branch]      intake-notes -&gt; intake-notes
branch 'intake-notes' set up to track 'origin/intake-notes'.</code></pre>''',
        "speak": "The dash u links your local branch to the new one on git hub, so from now on a plain git push on this branch is enough. Reload your repository on git hub. The branch dropdown now lists intake notes, and git hub may show a banner offering Compare and pull request. That button is the start of lesson twenty-nine point four.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">No Upstream Branch</div>
    <pre class="code"><code>fatal: The current branch shooter-notes has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin shooter-notes</code></pre>''',
        "speak": "If you try a plain git push on a brand-new branch before linking it, Git stops and tells you the fix. Set upstream is the long spelling of dash u. Copy the command Git gives you.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Uncommitted Changes Travel With You</h2><ul>
      <li><span class="num">1</span><span>Edits you have <b>not committed</b> do not belong to a branch</span></li>
      <li><span class="num">2</span><span>Switching carries them along, if Git can</span></li>
      <li><span class="num">3</span><span>If they would collide, Git refuses</span></li>
    </ul></div>''',
        "speak": "Be careful. Edits you have not committed do not belong to a branch. If you edit a file and then switch branches, Git carries your uncommitted edit along to the new branch, if it can.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">What That Looks Like</div>
    <pre class="code"><code>git switch main</code></pre>
    <pre class="code"><code>M	robot-notes.md
Switched to branch 'main'
Your branch is up to date with 'origin/main'.</code></pre>''',
        "speak": "Here, git switch main prints a capital M for robot notes dot M D. The file is still modified, now sitting on main, which is exactly where you did not want it.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">When Git Refuses</div>
    <pre class="code"><code>error: Your local changes to the following files would be overwritten by checkout:
	robot-notes.md
Please commit your changes or stash them before you switch branches.
Aborting</code></pre>''',
        "speak": "If the edit would collide with a difference between the two branches, Git refuses instead. It says your local changes would be overwritten by checkout, and to commit your changes or stash them. The habit that avoids both: run git status before you switch, and commit your work, or finish it, on one branch before moving to another.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Branch Names</h2><ul>
      <li><span class="num">1</span><span>A name should say what the work is</span></li>
      <li><span class="num">2</span><span>Letters, numbers, and hyphens; avoid spaces</span></li>
      <li><span class="num">3</span><span>Style: <code>feature/intake-logic</code> for new work, <code>fix/shooter-wheel-speed</code> for a fix</span></li>
      <li><span class="num">4</span><span>Ask a mentor whether the team has a naming style</span></li>
    </ul></div>''',
        "speak": "A branch name should say what the work is. Names can use letters, numbers, and hyphens, and you should avoid spaces. A common style is a short prefix plus a description, such as feature slash intake dash logic for new work, or fix slash shooter dash wheel dash speed for a bug fix. Ask a mentor whether the team uses a naming style, and follow it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Good Commit Messages</h2><ul>
      <li><span class="num">1</span><span>Short summary line, about 50 characters, as a present-tense command: <code>Add intake roller to notes</code></span></li>
      <li><span class="num">2</span><span>Say what changed and why, not how</span></li>
      <li><span class="num">3</span><span><b>One idea per commit</b></span></li>
      <li><span class="num">4</span><span>Commit small and often</span></li>
      <li><span class="num">5</span><span>Commit working states, so any commit is a good place to return to</span></li>
    </ul></div>''',
        "speak": "A commit message is a note to your future self and your teammates. When the robot misbehaves, git log is where you look first, and messages like stuff, fix, and wip tell you nothing. Start with a short summary line, about fifty characters, written as a command in the present tense: Add intake roller to notes, not Added intake roller.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Good Commit Messages</h2><ul>
      <li><span class="num">1</span><span>Short summary line, about 50 characters, as a present-tense command: <code>Add intake roller to notes</code></span></li>
      <li><span class="num">2</span><span>Say what changed and why, not how</span></li>
      <li><span class="num">3</span><span><b>One idea per commit</b></span></li>
      <li><span class="num">4</span><span>Commit small and often</span></li>
      <li><span class="num">5</span><span>Commit working states, so any commit is a good place to return to</span></li>
    </ul></div>''',
        "speak": "Say what changed and why, not how, because the code already shows how. One idea per commit. If you fixed a C A N I D and also added a new auto routine, that's two commits. Commit small and often, since many small commits are easy to read and easy to undo. And try not to commit code that doesn't build, so any commit in the history is a good place to return to.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Bad History</div>
    <pre class="code"><code>a3f9c01 stuff
5be21d7 fix
c0d44aa wip</code></pre>''',
        "speak": "Compare two histories of the same work. This first one is stuff, fix, and wip.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">A Good History</div>
    <pre class="code"><code>a3f9c01 Add intake roller CAN ID to notes
5be21d7 Fix swapped drive motor IDs in notes
c0d44aa Add shooter flywheel section to notes</code></pre>''',
        "speak": "And this one tells the story of the project at a glance.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where This Lives in VS Code</h2><ul>
      <li><span class="num">1</span><span>Current branch name: bottom-left of the window, in the status bar</span></li>
      <li><span class="num">2</span><span>Click it to switch to a branch or create a new one</span></li>
      <li><span class="num">3</span><span>Unpushed branch: <b>Publish Branch</b> in Source Control = <code>git push -u origin &lt;branch&gt;</code></span></li>
    </ul></div>''',
        "speak": "The current branch name is shown at the bottom left of the V S code window, in the status bar. Click it to open a list. Pick a branch to switch to it, or choose the option to create a new branch. In the Source Control panel, a branch that hasn't been pushed yet shows a Publish Branch button, which is the same as git push dash u origin and the branch name.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Committing on <code>main</code> by accident</span></li>
      <li><span class="num">2</span><span>Switching branches with uncommitted changes</span></li>
      <li><span class="num">3</span><span>A plain <code>git push</code> on a new branch</span></li>
      <li><span class="num">4</span><span>Vague messages like <code>fix</code>, <code>stuff</code>, <code>wip</code></span></li>
      <li><span class="num">5</span><span>One giant commit holding unrelated changes</span></li>
    </ul></div>''',
        "speak": "Common pitfalls. Committing on main by accident. Look at your branch before you start, and create your branch first, then edit. Switching branches with uncommitted changes: commit or finish first, and check git status before every switch.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Committing on <code>main</code> by accident</span></li>
      <li><span class="num">2</span><span>Switching branches with uncommitted changes</span></li>
      <li><span class="num">3</span><span>A plain <code>git push</code> on a new branch</span></li>
      <li><span class="num">4</span><span>Vague messages like <code>fix</code>, <code>stuff</code>, <code>wip</code></span></li>
      <li><span class="num">5</span><span>One giant commit holding unrelated changes</span></li>
    </ul></div>''',
        "speak": "Running a plain git push on a new branch: use git push dash u origin the first time. Vague messages: write the summary line as if a teammate will read it at eleven P M before a competition. And one giant commit holding unrelated changes: a bug fix tangled with a new feature can't be reviewed or undone separately.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A branch is a separate line of development; <code>main</code> stays untouched</span></li>
      <li><span class="num">2</span><span><code>git branch</code> lists, <code>git switch -c</code> creates, <code>git switch</code> moves</span></li>
      <li><span class="num">3</span><span><code>git push -u origin &lt;branch&gt;</code> publishes; afterward plain <code>git push</code></span></li>
      <li><span class="num">4</span><span>Uncommitted edits travel with you when you switch</span></li>
      <li><span class="num">5</span><span>Small commits, one idea each, with a short present-tense summary</span></li>
    </ul></div>''',
        "speak": "Key takeaways. A branch is a separate line of development, so new work never touches main until the team is ready. Git branch lists branches, git switch dash c creates and switches, and git switch moves between them.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A branch is a separate line of development; <code>main</code> stays untouched</span></li>
      <li><span class="num">2</span><span><code>git branch</code> lists, <code>git switch -c</code> creates, <code>git switch</code> moves</span></li>
      <li><span class="num">3</span><span><code>git push -u origin &lt;branch&gt;</code> publishes; afterward plain <code>git push</code></span></li>
      <li><span class="num">4</span><span>Uncommitted edits travel with you when you switch</span></li>
      <li><span class="num">5</span><span>Small commits, one idea each, with a short present-tense summary</span></li>
    </ul></div>''',
        "speak": "Git push dash u origin publishes a new branch and links it, and after that, git push is enough. Uncommitted edits travel with you when you switch, so commit or finish first. And good commits are small and hold one idea, with a short present-tense summary line that says what changed and why.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Create <code>intake-notes</code>, commit a line, switch to <code>main</code> and back</span></li>
      <li><span class="num">2</span><span>Push the branch with <code>-u</code>, then make a second commit and plain <code>git push</code></span></li>
      <li><span class="num">3</span><span>Read the graph log, and find the branch in the VS Code status bar</span></li>
    </ul></div>''',
        "speak": "The lesson page has an eight step Try It Yourself checklist. Create the intake notes branch, commit a line, and switch to main and back to see the file change. Push the branch with dash u, then make a second commit and push with no extra flags. Read the graph log, and find the branch in V S code's status bar. Try it on your own repo.",
    },
]
