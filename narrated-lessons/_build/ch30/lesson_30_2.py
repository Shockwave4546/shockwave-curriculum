BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 30 &middot; Git: History &amp; Merging</div>
      <h1>Catching Up with Main</h1>
      <p class="scr-sub">Bring main's new commits into your branch before your pull request</p>
    </div>''',
        "speak": 'Picture build season. On Monday you branch off main to work on the claw. By Wednesday, three teammates have had their pull requests merged, so main on git hub has code your branch has never seen. Your branch is behind. This lesson builds one habit: catch up with main before your pull request, and whenever git hub tells you your branch is out of date.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Catch Up?</h2><ul>
      <li><span class="num">1</span><span>Nothing is wrong yet, but your branch was only tested against Monday's <code>main</code></span></li>
      <li><span class="num">2</span><span>Catch up before you open your pull request</span></li>
      <li><span class="num">3</span><span>Catch up whenever GitHub says your branch is out of date</span></li>
      <li><span class="num">4</span><span>Practice on the team's <code>git-learning</code> repo</span></li>
    </ul></div>''',
        "speak": "Nothing is wrong yet. But if you open your pull request now, you are asking the team to merge code that was only ever tested against Monday's main. You will practice on the team's git learning repo, using a branch called claw speed that has one commit of its own.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Your Laptop Knows About GitHub</h2><ul>
      <li><span class="num">1</span><span>The GitHub copy is named <code>origin</code></span></li>
      <li><span class="num">2</span><span>A remote-tracking branch such as <code>origin/main</code> records where <code>main</code> was the last time you checked</span></li>
      <li><span class="num">3</span><span>It does not update by itself</span></li>
      <li><span class="num">4</span><span><code>git fetch</code> checks: it downloads new commits and moves the bookmarks, never touching your files</span></li>
    </ul></div>''',
        "speak": 'When you clone a repo, Git names the git hub copy origin. For every branch on git hub, your laptop keeps a read-only bookmark called a remote-tracking branch, such as origin slash main. It records where main was the last time you checked, and it does not update by itself. Git fetch is how you check. It downloads any commits you do not have and moves the bookmarks. It never touches your branches or your files, so it is always safe.',
    },
    {
        "screen": '''<pre class="code"><code>git fetch</code></pre><pre class="code"><code>From https://github.com/Shockwave4546/git-learning
   fe48a8a..5801d4f  main       -&gt; origin/main</code></pre>''',
        "speak": 'Here is a fetch. That line says origin main moved from one hash to another, so new commits are on git hub.',
    },
    {
        "screen": '''<pre class="code"><code>git log --oneline claw-speed..origin/main</code></pre><pre class="code"><code>5801d4f Lower shooter speed to stop jams
f3aec56 Add arm angle limit</code></pre>''',
        "speak": 'Notice that git status on your branch still says it is up to date. It only compares your branch with its own copy on git hub, so it never warns you that main has moved. To see what your branch is missing, list the commits on origin main that are not on your branch. Two commits to catch up on. Git branch, dash v v, also says behind two next to any branch that has fallen behind.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 1: Update Your Local main</h2><ul>
      <li><span class="num">1</span><span>The next step uses your local <code>main</code>, so update it first</span></li>
      <li><span class="num">2</span><span>Switch to <code>main</code> and run <code>git pull</code> (fetch plus merge)</span></li>
    </ul></div>''',
        "speak": 'Step one: update your local main, because the next step uses it. Switch to main and run git pull, which is git fetch followed by merging what it downloaded.',
    },
    {
        "screen": '''<pre class="code"><code>git switch main
git pull</code></pre><pre class="code"><code>Switched to branch 'main'
Your branch is behind 'origin/main' by 2 commits, and can be fast-forwarded.
  (use "git pull" to update your local branch)
Updating fe48a8a..5801d4f
Fast-forward
 ArmLimits.java | 3 +++
 Constants.java | 2 +-
 2 files changed, 4 insertions(+), 1 deletion(-)
 create mode 100644 ArmLimits.java</code></pre>''',
        "speak": 'Fast-forward means your local main had no commits of its own, so Git simply moved it forward to match git hub. That is the normal case, because on this team nobody commits directly to main.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Step 2: Merge main Into Your Branch</h2><ul>
      <li><span class="num">1</span><span>Switch back to your branch</span></li>
      <li><span class="num">2</span><span>Run <code>git merge main</code></span></li>
      <li><span class="num">3</span><span>Git makes a merge commit joining the two lines of history</span></li>
    </ul></div>''',
        "speak": 'Step two: switch back to your branch and merge main into it.',
    },
    {
        "screen": '''<pre class="code"><code>git switch claw-speed
git merge main</code></pre><pre class="code"><code>Switched to branch 'claw-speed'
Your branch is up to date with 'origin/claw-speed'.
Merge made by the 'ort' strategy.
 ArmLimits.java | 3 +++
 Constants.java | 2 +-
 2 files changed, 4 insertions(+), 1 deletion(-)
 create mode 100644 ArmLimits.java</code></pre>''',
        "speak": "Git combined your commit with the two new ones and made a merge commit that joins the two lines of history. The default message is merge branch main into claw speed. The teammates' files are now in your working tree, so this is the moment to run the robot code or your tests, and confirm your work still fits with theirs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">If Git Opens an Editor</h2><ul>
      <li><span class="num">1</span><span>It wants you to confirm the merge commit's message</span></li>
      <li><span class="num">2</span><span>Leave the message, save and close</span></li>
      <li><span class="num">3</span><span>nano: Ctrl+O, Enter, Ctrl+X; vim: <code>:wq</code> and Enter</span></li>
      <li><span class="num">4</span><span>Optional: <code>git config --global core.editor "code --wait"</code></span></li>
    </ul></div>''',
        "speak": "If Git opens a text editor, often nano or vim, it is asking you to confirm the merge commit's message. Leave the message as it is, and save and close. In nano, press control O, Enter, then control X. In vim, type colon w q and press Enter. If you would rather use V S Code, run git config global core editor once, as shown on the lesson page.",
    },
    {
        "screen": r'''<pre class="code"><code>git log --oneline --graph --all</code></pre><pre class="code"><code>*   ce68262 Merge branch 'main' into claw-speed
|\\
| * 5801d4f Lower shooter speed to stop jams
| * f3aec56 Add arm angle limit
* | ae6636f Add Claw class
|/
* fe48a8a Add Constants class</code></pre>''',
        "speak": "Look at the result. The two lines of history, on the left and right, are your commit and the teammates' commits, and they meet at the merge commit.",
    },
    {
        "screen": '''<pre class="code"><code>git push</code></pre><pre class="code"><code>To https://github.com/Shockwave4546/git-learning.git
   ae6636f..ce68262  claw-speed -&gt; claw-speed</code></pre>''',
        "speak": 'Now push the branch so git hub has the merge too.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Few More Notes</h2><ul>
      <li><span class="num">1</span><span>Run <code>git merge main</code> again straight away: <code>Already up to date.</code></span></li>
      <li><span class="num">2</span><span>Shortcut: <code>git fetch</code> then <code>git merge origin/main</code> skips Step 1</span></li>
      <li><span class="num">3</span><span>If Git stops with <code>CONFLICT</code>, two people changed the same lines: next lesson</span></li>
    </ul></div>''',
        "speak": "If you run git merge main again straight away, Git answers, already up to date. There is nothing left to bring in. A shortcut that skips step one is git fetch followed by git merge origin main, which merges git hub's copy of main directly. Either way works. And if Git stops with the word conflict, two people changed the same lines. That is the next lesson.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Update Branch Button on GitHub</h2><ul>
      <li><span class="num">1</span><span>On your pull request page, when behind <code>main</code> with no conflicts</span></li>
      <li><span class="num">2</span><span>**Update branch** does the same as <code>git merge main</code></span></li>
      <li><span class="num">3</span><span>The dropdown also offers **Update with rebase**; this team uses plain **Update branch**</span></li>
      <li><span class="num">4</span><span>Then run <code>git pull</code> on your laptop, or your next push is rejected</span></li>
    </ul></div>''',
        "speak": 'You can also let git hub do the merge. On your pull request page, when the branch is behind main and there are no conflicts, the merge section has an Update branch button. Clicking it does the same as git merge main: it adds a merge commit to your branch on git hub.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Update Branch Button on GitHub</h2><ul>
      <li><span class="num">1</span><span>On your pull request page, when behind <code>main</code> with no conflicts</span></li>
      <li><span class="num">2</span><span>**Update branch** does the same as <code>git merge main</code></span></li>
      <li><span class="num">3</span><span>The dropdown also offers **Update with rebase**; this team uses plain **Update branch**</span></li>
      <li><span class="num">4</span><span>Then run <code>git pull</code> on your laptop, or your next push is rejected</span></li>
    </ul></div>''',
        "speak": 'The dropdown also offers Update with rebase, but this team uses the plain Update branch button. Afterwards, your laptop does not know yet, so run git pull on your branch before doing more work. Otherwise your next push will be rejected.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Doing This in V S Code</h2><ul>
      <li><span class="num">1</span><span>Status bar: branch name and sync arrows for commits to pull and push</span></li>
      <li><span class="num">2</span><span>Source Control <code>...</code> menu: Fetch, Pull, Push</span></li>
      <li><span class="num">3</span><span>Command Palette: **Git: Merge Branch...**, choose <code>main</code></span></li>
      <li><span class="num">4</span><span>Check you are on your own branch first</span></li>
    </ul></div>''',
        "speak": "In V S Code, the status bar at the bottom left shows your current branch and sync arrows with the number of commits to pull or push. Click the arrows to pull and push in one action. The Source Control panel's three dots menu has Fetch, Pull and Push. To merge, open the Command Palette and run Git: Merge Branch, then choose main. Make sure you are on your own branch first. The name in the status bar tells you.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Rebase Is</h2><ul>
      <li><span class="num">1</span><span>A second way to catch up</span></li>
      <li><span class="num">2</span><span><code>git rebase main</code> replays your commits on top of the latest <code>main</code></span></li>
      <li><span class="num">3</span><span>The result is one straight line of history</span></li>
    </ul></div>''',
        "speak": "There is a second way to catch up, called rebase. Instead of joining the two lines of history with a merge commit, rebase takes your commits off the branch, moves the branch's starting point up to the latest main, and replays your commits on top. The result is one straight line of history.",
    },
    {
        "screen": '''<pre class="code"><code>git rebase origin/main
git log --oneline</code></pre><pre class="code"><code>Successfully rebased and updated refs/heads/claw-speed.
f7b5c8b Add Claw class
5801d4f Lower shooter speed to stop jams
f3aec56 Add arm angle limit
fe48a8a Add Constants class</code></pre>''',
        "speak": 'Look at the hash on your commit. It was different before. A rebase does not move your commit; it makes a new copy with the same change and a different I D, and abandons the old one. The history was rewritten.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Golden Rule of Rebasing</h2><ul>
      <li><span class="num">1</span><span>Never rebase commits that other people already have</span></li>
      <li><span class="num">2</span><span>Rebasing makes GitHub's copy and yours disagree</span></li>
      <li><span class="num">3</span><span>Merging never rewrites anything: the team's default</span></li>
      <li><span class="num">4</span><span><code>git rebase --abort</code> undoes a rebase in progress</span></li>
    </ul></div>''',
        "speak": 'That is the reason for the golden rule of rebasing: never rebase commits that other people already have.',
    },
    {
        "screen": '''<pre class="code"><code>git push</code></pre><pre class="code"><code>To https://github.com/Shockwave4546/git-learning.git
 ! [rejected]        claw-speed -&gt; claw-speed (non-fast-forward)
error: failed to push some refs to 'https://github.com/Shockwave4546/git-learning.git'</code></pre>''',
        "speak": "Your branch was already on git hub when we rebased it, so git hub has the old commit and your laptop has the new one. Git refuses the push. The only way past that is a force push, which overwrites git hub's copy. If a teammate had already built on your old commit, their work now sits on a commit that no longer exists, and sorting that out is painful.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Merge Is the Team's Way</h2><ul>
      <li><span class="num">1</span><span>Merging never rewrites anything, so it is the safe default</span></li>
      <li><span class="num">2</span><span>If a rebase goes wrong while running, <code>git rebase --abort</code> restores your branch</span></li>
      <li><span class="num">3</span><span>Either way, your branch includes everything on <code>main</code> before the pull request merges</span></li>
    </ul></div>''',
        "speak": 'Merging never rewrites anything, which is why it is the safe default for a team, and why this team catches up with merge. If a rebase goes wrong while it is running, git rebase dash dash abort puts your branch back exactly as it was. Merge or rebase, the goal is the same: your branch includes everything on main before your pull request is merged.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Merging a stale local <code>main</code>: pull first, or merge <code>origin/main</code> after a fetch</span></li>
      <li><span class="num">2</span><span><code>git fetch</code> does not change your code</span></li>
      <li><span class="num">3</span><span><code>git status</code> will not say <code>main</code> moved</span></li>
      <li><span class="num">4</span><span><code>git pull</code> on a diverged branch: use fetch and merge, or <code>pull.rebase false</code></span></li>
      <li><span class="num">5</span><span>Update branch on GitHub, then no <code>git pull</code></span></li>
      <li><span class="num">6</span><span>Rebasing a pushed branch</span></li>
    </ul></div>''',
        "speak": "Some pitfalls. Git merge main uses your laptop's main, which is only as fresh as your last pull, so pull first. Git fetch only updates the bookmarks. It does not change your code. Git status will not tell you that main moved; use fetch and then git log. If git pull complains about divergent branches, use fetch and merge instead, or set pull dot rebase to false once.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Merging a stale local <code>main</code>: pull first, or merge <code>origin/main</code> after a fetch</span></li>
      <li><span class="num">2</span><span><code>git fetch</code> does not change your code</span></li>
      <li><span class="num">3</span><span><code>git status</code> will not say <code>main</code> moved</span></li>
      <li><span class="num">4</span><span><code>git pull</code> on a diverged branch: use fetch and merge, or <code>pull.rebase false</code></span></li>
      <li><span class="num">5</span><span>Update branch on GitHub, then no <code>git pull</code></span></li>
      <li><span class="num">6</span><span>Rebasing a pushed branch</span></li>
    </ul></div>''',
        "speak": 'If you click Update branch on git hub and do not run git pull, your next push is rejected. And never rebase a branch that is already pushed or that a teammate is using. When in doubt, merge.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span><code>origin/main</code> is your laptop's last-known copy; <code>git fetch</code> refreshes it</span></li>
      <li><span class="num">2</span><span>Catch up: pull <code>main</code>, switch back, <code>git merge main</code>, test, push</span></li>
      <li><span class="num">3</span><span>Update branch on GitHub does the same merge; then <code>git pull</code></span></li>
      <li><span class="num">4</span><span>Rebase makes new commits; never rebase what others have. Merge is the team's way</span></li>
    </ul></div>''',
        "speak": "Key takeaways. Origin main is your laptop's last-known copy of git hub's main, and git fetch refreshes it without touching your files. To catch up, pull main, switch back to your branch, merge main, test, and push. A fast-forward just moves a pointer; a merge commit joins two lines of history.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span><code>origin/main</code> is your laptop's last-known copy; <code>git fetch</code> refreshes it</span></li>
      <li><span class="num">2</span><span>Catch up: pull <code>main</code>, switch back, <code>git merge main</code>, test, push</span></li>
      <li><span class="num">3</span><span>Update branch on GitHub does the same merge; then <code>git pull</code></span></li>
      <li><span class="num">4</span><span>Rebase makes new commits; never rebase what others have. Merge is the team's way</span></li>
    </ul></div>''',
        "speak": "The Update branch button does the same merge on git hub, so run git pull afterwards. Rebase replays your commits as new commits, so never rebase commits that others already have. Merge is the team's way.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Open the lesson page for the checklist</span></li>
      <li><span class="num">2</span><span>Do it on the team's <code>git-learning</code> repo</span></li>
      <li><span class="num">3</span><span>Each step says what you should see</span></li>
    </ul></div>''',
        "speak": 'The lesson page has a Try It Yourself checklist. Once your mentor has added you to the git learning repo, make a branch with one commit, let main move, then fetch, merge main, and look at the merge in the graph. Finally, try the Update branch button on a pull request.',
    },
]
