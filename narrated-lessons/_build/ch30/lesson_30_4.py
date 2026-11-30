BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 30 &middot; Git: History &amp; Merging</div>
      <h1>Undoing Things</h1>
      <p class="scr-sub">Pick the right undo by asking: where is the mistake right now?</p>
    </div>''',
        "speak": 'Everybody makes mistakes with Git, usually five minutes before a deadline. A typo in a commit message, a file you forgot to include, an edit you wish you had never made, a commit that broke the shooter. The good news is that Git has a safe way to undo nearly all of it. The skill is picking the right tool.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where Is the Mistake Right Now?</h2><ul>
      <li><span class="num">1</span><span>Edited, not staged: <code>git restore</code></span></li>
      <li><span class="num">2</span><span>Staged, not committed: <code>git restore --staged</code></span></li>
      <li><span class="num">3</span><span>In your last commit, not pushed: <code>git commit --amend</code> or <code>git reset</code></span></li>
      <li><span class="num">4</span><span>Already pushed to GitHub: <code>git revert</code></span></li>
      <li><span class="num">5</span><span>Just switching tasks mid-work: <code>git stash</code></span></li>
    </ul></div>''',
        "speak": 'The question that picks the tool is: where is the mistake right now? In a file you have edited but not staged, use git restore. Staged but not committed yet, use git restore dash dash staged. In your last commit, and not pushed, use git commit amend, or git reset.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where Is the Mistake Right Now?</h2><ul>
      <li><span class="num">1</span><span>Edited, not staged: <code>git restore</code></span></li>
      <li><span class="num">2</span><span>Staged, not committed: <code>git restore --staged</code></span></li>
      <li><span class="num">3</span><span>In your last commit, not pushed: <code>git commit --amend</code> or <code>git reset</code></span></li>
      <li><span class="num">4</span><span>Already pushed to GitHub: <code>git revert</code></span></li>
      <li><span class="num">5</span><span>Just switching tasks mid-work: <code>git stash</code></span></li>
    </ul></div>''',
        "speak": 'Already pushed to git hub, use git revert. And if it is not a mistake at all, you just need to switch tasks with work half done, use git stash. Practice these on your own repo from chapter twenty-nine, where nothing you break affects the team.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Discarding an Edit You Do Not Want</div>
    <pre class="code"><code>git status</code></pre><pre class="code"><code>On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
  (use "git add &lt;file&gt;..." to update what will be committed)
  (use "git restore &lt;file&gt;..." to discard changes in working directory)
	modified:   Constants.java

no changes added to commit (use "git add" and/or "git commit -a")</code></pre>''',
        "speak": 'Say you changed Constants dot java while experimenting and the whole thing is junk. Git status shows the file as modified, and tells you the command.',
    },
    {
        "screen": '''<pre class="code"><code>git restore Constants.java</code></pre>''',
        "speak": 'Git restore prints nothing, and the file is back to its state in the last commit. This cannot be undone. Those edits were never saved in Git, so there is nothing to bring back. Before you run it, read git diff to be sure you want to lose what it shows.',
    },
    {
        "screen": '''<pre class="code"><code>git restore --staged Constants.java</code></pre>''',
        "speak": 'If you had already staged the change with git add, git status tells you a different command. This unstages the file: it moves out of changes to be committed, but your edit stays in the file on disk. Run git restore on the file after it only if you want the edit gone too.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Fixing the Last Commit: Amend</div>
    <pre class="code"><code>git add ArmLimits.java
git commit --amend -m "Add Arm class and its limits"</code></pre><pre class="code"><code>[main 5b7e7d2] Add Arm class and its limits
 Date: Wed Nov 4 16:00:00 2026 -0500
 2 files changed, 2 insertions(+)
 create mode 100644 Arm.java
 create mode 100644 ArmLimits.java</code></pre>''',
        "speak": 'Now say you committed with a typo in the message and forgot a file. As long as you have not pushed the commit, you can replace it. Stage the forgotten file, then amend.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How Amend Works</h2><ul>
      <li><span class="num">1</span><span>Amend replaces the old commit with a new one, so its ID changes</span></li>
      <li><span class="num">2</span><span>Without <code>-m</code>, Git opens an editor with the old message</span></li>
      <li><span class="num">3</span><span><code>git commit --amend --no-edit</code> keeps the message</span></li>
      <li><span class="num">4</span><span>Never amend a commit that is already on GitHub</span></li>
    </ul></div>''',
        "speak": 'Amend does not edit the old commit. It replaces it with a new one, so its I D changes. The history looks as if you got it right the first time. Without dash m, Git opens an editor with the old message. If you only forgot a file and the message is fine, git commit amend dash dash no edit keeps the message.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How Amend Works</h2><ul>
      <li><span class="num">1</span><span>Amend replaces the old commit with a new one, so its ID changes</span></li>
      <li><span class="num">2</span><span>Without <code>-m</code>, Git opens an editor with the old message</span></li>
      <li><span class="num">3</span><span><code>git commit --amend --no-edit</code> keeps the message</span></li>
      <li><span class="num">4</span><span>Never amend a commit that is already on GitHub</span></li>
    </ul></div>''',
        "speak": 'The catch is the same as the golden rule of rebasing: do not amend a commit that is already on git hub, because you would be rewriting history that other people may have.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Undoing a Pushed Commit: Revert</div>
    <pre class="code"><code>git log --oneline -3</code></pre><pre class="code"><code>584e926 Max out the shooter
5b7e7d2 Add Arm class and its limits
134f076 Add Claw class</code></pre>''',
        "speak": 'Now suppose you pushed a commit that set the shooter speed to eight, and the robot is a danger. The commit is public, so do not erase it. Instead, add a new commit that does the exact opposite. That is git revert.',
    },
    {
        "screen": '''<pre class="code"><code>git revert 584e926</code></pre><pre class="code"><code>[main 8500ced] Revert "Max out the shooter"
 Date: Fri Nov 13 16:00:00 2026 -0500
 1 file changed, 1 insertion(+), 1 deletion(-)</code></pre>''',
        "speak": 'Git opens an editor with the message Revert, and the old message. Save and close it, or add dash dash no edit to skip it. The file is back to the old value, and the history now reads: bad commit, then a commit that undoes it.',
    },
    {
        "screen": '''<pre class="code"><code>git push</code></pre><pre class="code"><code>   584e926..8500ced  main -&gt; main</code></pre>''',
        "speak": 'Nothing was rewritten, so a normal git push works, and teammates just pull the fix.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Revert on a Team</h2><ul>
      <li><span class="num">1</span><span>On your own repo you can push a revert straight to <code>main</code></span></li>
      <li><span class="num">2</span><span>On <code>git-learning</code>, <code>main</code> is protected: revert on a new branch and open a pull request</span></li>
      <li><span class="num">3</span><span>You can revert any earlier commit, not only the latest</span></li>
      <li><span class="num">4</span><span>Git undoes just that commit's changes</span></li>
    </ul></div>''',
        "speak": "On your own repo you can push the revert straight to main. On the team's git learning repo, main is protected, so you make the revert on a new branch and open a pull request like any other change. You can revert any earlier commit this way, not only the latest. Git undoes just that commit's changes and leaves the commits after it alone.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Moving a Branch Back: Reset</h2><ul>
      <li><span class="num">1</span><span><code>git reset</code> moves your branch back to an earlier commit</span></li>
      <li><span class="num">2</span><span>The later commits disappear from the branch</span></li>
      <li><span class="num">3</span><span>Only for commits that exist only on your laptop</span></li>
      <li><span class="num">4</span><span><code>HEAD~1</code> means one commit before where you are now</span></li>
    </ul></div>''',
        "speak": 'Git reset moves your current branch back to an earlier commit, so the commits after it disappear from the branch. It is for commits that only exist on your laptop, never pushed. Say you made two experimental commits.',
    },
    {
        "screen": '''<pre class="code"><code>git log --oneline -3</code></pre><pre class="code"><code>565f3f0 Try a faster shooter
cf2f0eb Try a faster intake
134f076 Add Claw class</code></pre>''',
        "speak": 'Here is the log with the two experimental commits on top.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three Kinds of Reset</h2><ul>
      <li><span class="num">1</span><span><code>--soft HEAD~1</code>: removes the commit, keeps changes **staged**</span></li>
      <li><span class="num">2</span><span><code>HEAD~1</code> (mixed): removes the commit, keeps changes in your files **unstaged**</span></li>
      <li><span class="num">3</span><span><code>--hard HEAD~1</code>: removes the commit and **throws the changes away**</span></li>
    </ul></div>''',
        "speak": 'The three kinds of reset differ in what happens to the changes inside the commits you are removing. Reset dash dash soft removes the last commit but keeps its changes staged. That is the, I committed too early, undo. Reset with no flag, called a mixed reset, removes the commit and keeps its changes in your files, unstaged. And reset dash dash hard removes the commit and throws its changes away.',
    },
    {
        "screen": '''<pre class="code"><code>git reset --soft HEAD~1
git log --oneline -3
git status</code></pre><pre class="code"><code>cf2f0eb Try a faster intake
134f076 Add Claw class
fbc6519 Add Constants class
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

Changes to be committed:
  (use "git restore --staged &lt;file&gt;..." to unstage)
	modified:   Constants.java</code></pre>''',
        "speak": 'After a soft reset, the faster shooter commit is gone from the log, and its change is waiting in the staging area, ready to be committed again or fixed first.',
    },
    {
        "screen": '''<pre class="code"><code>git reset --hard HEAD~1</code></pre><pre class="code"><code>HEAD is now at cf2f0eb Try a faster intake</code></pre>''',
        "speak": 'Dash dash hard is the dangerous one, since it also overwrites your files. Starting again from the same two experimental commits, this is what it prints.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Never Reset Pushed Commits</h2><ul>
      <li><span class="num">1</span><span>Reset rewrites history, like amend and rebase</span></li>
      <li><span class="num">2</span><span>GitHub would reject your push; only a force push gets around it</span></li>
      <li><span class="num">3</span><span>A force push can destroy teammates' work</span></li>
      <li><span class="num">4</span><span>For a pushed mistake, use <code>git revert</code></span></li>
    </ul></div>''',
        "speak": "Never reset commits you have already pushed. Like amend and rebase, reset rewrites history. Git hub would reject your push, and the only way around that is a force push that can destroy teammates' work. For a pushed mistake, use git revert.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Safety Net: reflog</div>
    <pre class="code"><code>git reflog | head -4</code></pre><pre class="code"><code>cf2f0eb HEAD@{0}: reset: moving to HEAD~1
565f3f0 HEAD@{1}: commit: Try a faster shooter
cf2f0eb HEAD@{2}: commit: Try a faster intake
134f076 HEAD@{3}: commit: Add Claw class</code></pre>''',
        "speak": 'If you reset too far, Git still remembers where HEAD has been for a while. Git reflog lists those moves, newest first.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Using the Reflog</h2><ul>
      <li><span class="num">1</span><span>The lost commit is <code>565f3f0</code></span></li>
      <li><span class="num">2</span><span><code>git reset --hard 565f3f0</code> puts the branch back</span></li>
      <li><span class="num">3</span><span>Only works for committed work: edits never committed are not in the reflog</span></li>
    </ul></div>''',
        "speak": 'The commit you lost is the one with the faster shooter message. Git reset dash dash hard with its hash puts the branch back where it was. This only works for work that was committed. Edits that were never committed, such as what git restore throws away, are not in the reflog.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Setting Work Aside: Stash</div>
    <pre class="code"><code>git switch main</code></pre><pre class="code"><code>error: Your local changes to the following files would be overwritten by checkout:
	Constants.java
Please commit your changes or stash them before you switch branches.
Aborting</code></pre>''',
        "speak": 'Now stash. Your mentor asks you to switch to another branch right now, but your edits are half done and not ready to commit. Git may even refuse to switch.',
    },
    {
        "screen": '''<pre class="code"><code>git stash</code></pre><pre class="code"><code>Saved working directory and index state WIP on claw-work: 134f076 Add Claw class</code></pre>''',
        "speak": 'Git stash saves your uncommitted changes on a shelf and gives you a clean working tree. Now git status says nothing to commit, and you can switch branches, pull, or fix something else.',
    },
    {
        "screen": '''<pre class="code"><code>git stash pop</code></pre><pre class="code"><code>On branch claw-work
Changes not staged for commit:
  (use "git add &lt;file&gt;..." to update what will be committed)
  (use "git restore &lt;file&gt;..." to discard changes in working directory)
	modified:   Claw.java
	modified:   Constants.java

Dropped refs/stash@{0} (e47ddf2a5b070b6b884fe3963a0d702730834317)</code></pre>''',
        "speak": 'When you are back on your branch, git stash pop takes the newest stash off the shelf and reapplies it.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Useful Stash Extras</h2><ul>
      <li><span class="num">1</span><span><code>git stash list</code> shows everything on the shelf</span></li>
      <li><span class="num">2</span><span><code>git stash push -m "intake experiment"</code> names a stash</span></li>
      <li><span class="num">3</span><span>By default a stash holds only tracked files; add <code>-u</code> for new, untracked files</span></li>
    </ul></div>''',
        "speak": 'Some useful extras. Git stash list shows everything on the shelf. Git stash push, dash m, with a message, gives a stash a name you will recognize later. And by default, a stash holds only changes to files Git already tracks. Add dash u to include brand-new, untracked files.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Oops Fixes</h2><ul>
      <li><span class="num">1</span><span>Typo in last message, not pushed: <code>git commit --amend -m "Correct message"</code></span></li>
      <li><span class="num">2</span><span>Forgot a file: <code>git add &lt;file&gt;</code> then <code>git commit --amend --no-edit</code></span></li>
      <li><span class="num">3</span><span>Edited the wrong file: <code>git restore &lt;file&gt;</code> (edits are lost)</span></li>
      <li><span class="num">4</span><span>Staged the wrong file: <code>git restore --staged &lt;file&gt;</code></span></li>
      <li><span class="num">5</span><span>Pushed a bad commit: <code>git revert &lt;hash&gt;</code>, then push</span></li>
      <li><span class="num">6</span><span>Switch mid-edit: <code>git stash</code>, switch, <code>git stash pop</code></span></li>
    </ul></div>''',
        "speak": 'Here are the common oops fixes. A typo in the last commit message, not pushed: git commit amend with the correct message. A forgot file: git add it, then amend with no edit. Edited the wrong file: git restore, but the edits are lost. Staged the wrong file: git restore dash dash staged.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Oops Fixes</h2><ul>
      <li><span class="num">1</span><span>Typo in last message, not pushed: <code>git commit --amend -m "Correct message"</code></span></li>
      <li><span class="num">2</span><span>Forgot a file: <code>git add &lt;file&gt;</code> then <code>git commit --amend --no-edit</code></span></li>
      <li><span class="num">3</span><span>Edited the wrong file: <code>git restore &lt;file&gt;</code> (edits are lost)</span></li>
      <li><span class="num">4</span><span>Staged the wrong file: <code>git restore --staged &lt;file&gt;</code></span></li>
      <li><span class="num">5</span><span>Pushed a bad commit: <code>git revert &lt;hash&gt;</code>, then push</span></li>
      <li><span class="num">6</span><span>Switch mid-edit: <code>git stash</code>, switch, <code>git stash pop</code></span></li>
    </ul></div>''',
        "speak": 'Pushed a bad commit: git revert, then git push. Need to switch branches mid-edit: stash, switch, do the other thing, switch back, and stash pop. One more: you committed on main instead of a branch, and have not pushed. That fix is three commands.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">The Wrong-Branch Fix</div>
    <pre class="code"><code>git switch -c faster-intake
git switch main
git reset --hard origin/main</code></pre>''',
        "speak": 'The first command creates a new branch pointing at the commit you just made, so the commit is safe. Then git reset dash dash hard origin main moves main back to match git hub. On this team main is protected, so git hub would reject the push anyway. This fixes it before it gets that far.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Doing This in V S Code</h2><ul>
      <li><span class="num">1</span><span>Hover a file in Source Control: **Discard Changes** is <code>git restore &lt;file&gt;</code></span></li>
      <li><span class="num">2</span><span>**Unstage Changes** is <code>git restore --staged &lt;file&gt;</code></span></li>
      <li><span class="num">3</span><span><code>...</code> menu, **Commit** submenu: **Undo Last Commit** is <code>git reset --soft HEAD~1</code>; also an amend option</span></li>
      <li><span class="num">4</span><span><code>...</code> menu, **Stash** submenu: stash and pop</span></li>
      <li><span class="num">5</span><span>Menu names change between versions; the terminal always works</span></li>
    </ul></div>''',
        "speak": "In V S Code's Source Control panel, hover over a changed file. The Discard Changes button is git restore, and the Unstage Changes button, a minus sign, is git restore dash dash staged. V S Code asks you to confirm before it discards. The three dots menu has a Commit submenu with Undo Last Commit, the same as reset soft, and an amend option, plus a Stash submenu with options to stash and to pop.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Doing This in V S Code</h2><ul>
      <li><span class="num">1</span><span>Hover a file in Source Control: **Discard Changes** is <code>git restore &lt;file&gt;</code></span></li>
      <li><span class="num">2</span><span>**Unstage Changes** is <code>git restore --staged &lt;file&gt;</code></span></li>
      <li><span class="num">3</span><span><code>...</code> menu, **Commit** submenu: **Undo Last Commit** is <code>git reset --soft HEAD~1</code>; also an amend option</span></li>
      <li><span class="num">4</span><span><code>...</code> menu, **Stash** submenu: stash and pop</span></li>
      <li><span class="num">5</span><span>Menu names change between versions; the terminal always works</span></li>
    </ul></div>''',
        "speak": 'The exact menu names change a little between versions, but the terminal commands always work.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span><code>git restore &lt;file&gt;</code> without looking first deletes edits permanently</span></li>
      <li><span class="num">2</span><span><code>reset --hard</code> or <code>amend</code> on a pushed commit</span></li>
      <li><span class="num">3</span><span><code>reset --hard</code> when you only wanted to un-commit</span></li>
      <li><span class="num">4</span><span>Expecting <code>git stash</code> to hide a new file: use <code>-u</code></span></li>
      <li><span class="num">5</span><span>Forgetting a stash on the shelf</span></li>
      <li><span class="num">6</span><span>Being surprised by the extra commit from <code>git revert</code></span></li>
    </ul></div>''',
        "speak": "Some pitfalls. Running git restore without looking first permanently deletes your uncommitted edits, so run git diff if you are not sure. Using reset hard or amend on a commit that is already pushed rewrites history, and forcing it can erase teammates' work; use revert instead. Using reset hard when you only wanted to un-commit deletes your changes, while soft and mixed keep them.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span><code>git restore &lt;file&gt;</code> without looking first deletes edits permanently</span></li>
      <li><span class="num">2</span><span><code>reset --hard</code> or <code>amend</code> on a pushed commit</span></li>
      <li><span class="num">3</span><span><code>reset --hard</code> when you only wanted to un-commit</span></li>
      <li><span class="num">4</span><span>Expecting <code>git stash</code> to hide a new file: use <code>-u</code></span></li>
      <li><span class="num">5</span><span>Forgetting a stash on the shelf</span></li>
      <li><span class="num">6</span><span>Being surprised by the extra commit from <code>git revert</code></span></li>
    </ul></div>''',
        "speak": 'Git stash only stashes tracked files by default, so a brand-new file stays in your folder; use dash u. Check git stash list after switching back so work does not sit on the shelf forever. And git revert adds a commit. That is the point, because the history stays honest and safe to push.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Pick the undo by where the mistake is</span></li>
      <li><span class="num">2</span><span><code>git restore &lt;file&gt;</code> permanently discards uncommitted edits</span></li>
      <li><span class="num">3</span><span><code>git revert &lt;hash&gt;</code> safely undoes a pushed commit with a new commit</span></li>
      <li><span class="num">4</span><span><code>git reset</code> moves the branch back: <code>--soft</code>, mixed, <code>--hard</code>; unpushed only; <code>git reflog</code> can rescue</span></li>
      <li><span class="num">5</span><span><code>git stash</code> and <code>git stash pop</code>; add <code>-u</code> for new files</span></li>
      <li><span class="num">6</span><span>Rewriting history is only for commits nobody else has</span></li>
    </ul></div>''',
        "speak": 'Key takeaways. Pick the undo by where the mistake is. Git restore permanently throws away uncommitted edits, with no way back. Git revert adds a new commit that undoes an old one, so it is the safe way to fix something already pushed. Git reset moves the branch back: soft keeps changes staged, the default keeps them in your files, and hard discards them.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Pick the undo by where the mistake is</span></li>
      <li><span class="num">2</span><span><code>git restore &lt;file&gt;</code> permanently discards uncommitted edits</span></li>
      <li><span class="num">3</span><span><code>git revert &lt;hash&gt;</code> safely undoes a pushed commit with a new commit</span></li>
      <li><span class="num">4</span><span><code>git reset</code> moves the branch back: <code>--soft</code>, mixed, <code>--hard</code>; unpushed only; <code>git reflog</code> can rescue</span></li>
      <li><span class="num">5</span><span><code>git stash</code> and <code>git stash pop</code>; add <code>-u</code> for new files</span></li>
      <li><span class="num">6</span><span>Rewriting history is only for commits nobody else has</span></li>
    </ul></div>''',
        "speak": 'Use it only on commits that are not pushed, and use git reflog to find a commit you reset away. Git stash shelves uncommitted changes and stash pop brings them back. And rewriting history, with amend, reset or rebase, is only for commits that nobody else has.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Open the lesson page for the checklist</span></li>
      <li><span class="num">2</span><span>Do it in your own repo, not <code>git-learning</code></span></li>
      <li><span class="num">3</span><span>Each step says what you should see</span></li>
    </ul></div>''',
        "speak": "The lesson page has a Try It Yourself checklist. Do it in your own repo, not the team's, so nothing you break affects anyone. You will discard an edit, unstage a file, amend a commit, revert a pushed commit, reset a local commit, rescue it with the reflog, and stash and pop. Each step says what you should see when it worked.",
    },
]
