BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 30 &middot; Git: History &amp; Merging</div>
      <h1>Merge Conflicts</h1>
      <p class="scr-sub">When Git can't decide, you do</p>
    </div>''',
        "speak": 'Two students edit the same file on the same afternoon. Most of the time Git combines their work without any help. But when two people change the same lines in different ways, Git cannot know which version is right. It stops and asks you to decide. That stop is a merge conflict.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">A Conflict Is Not an Error</h2><ul>
      <li><span class="num">1</span><span>Git is saying: a human has to choose here</span></li>
      <li><span class="num">2</span><span>Nobody did anything wrong</span></li>
      <li><span class="num">3</span><span>You will see them often on files like <code>Constants.java</code></span></li>
      <li><span class="num">4</span><span>Practice with a partner on <code>git-learning</code>: cause one on purpose and fix it</span></li>
    </ul></div>''',
        "speak": 'A conflict is not an error, and it is not a sign that someone did something wrong. It is Git saying, a human has to choose here. On a team that edits Constants dot java all season, you will see them often. This lesson shows what they look like and how to resolve one calmly. You will practice with a partner on the git learning repo: you will cause a conflict on purpose and fix it together.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Why Conflicts Happen</h2><ul>
      <li><span class="num">1</span><span>Maya, on <code>faster-intake</code>, changes intake speed <code>0.6</code> to <code>0.9</code></span></li>
      <li><span class="num">2</span><span>Dana changes the same line <code>0.6</code> to <code>0.4</code>; her pull request merges first</span></li>
      <li><span class="num">3</span><span>Both changes are valid</span></li>
      <li><span class="num">4</span><span>Now Maya catches up with <code>main</code></span></li>
    </ul></div>''',
        "speak": 'Maya is on a branch called faster intake, and changes the intake speed in Constants dot java from zero point six to zero point nine. Meanwhile, Dana, on her own branch, changes the same line from zero point six to zero point four, because she wants a gentler intake that does not crush the game piece. Her pull request is merged into main first. Both changes are valid. Now Maya catches up with main.',
    },
    {
        "screen": '''<pre class="code"><code>git merge main</code></pre><pre class="code"><code>Auto-merging Constants.java
CONFLICT (content): Merge conflict in Constants.java
Automatic merge failed; fix conflicts and then commit the result.</code></pre>''',
        "speak": 'Conflict, content, means both sides changed the same lines. Git merged every part it could, paused the merge in the middle, and is waiting for you. Conflicts have the same shape wherever they come from: a git merge on your laptop, a git pull, or the this branch has conflicts warning on a pull request. Git can also conflict when one person edits a file and another deletes it.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">What Git Tells You</div>
    <pre class="code"><code>git status</code></pre><pre class="code"><code>On branch faster-intake
Your branch is up to date with 'origin/faster-intake'.

You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add &lt;file&gt;..." to mark resolution)
	both modified:   Constants.java

no changes added to commit (use "git add" and/or "git commit -a")</code></pre>''',
        "speak": 'Git status lists the files that need your attention.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Your To-Do List and Your Way Out</h2><ul>
      <li><span class="num">1</span><span><code>Unmerged paths</code> lists every file that still has a conflict</span></li>
      <li><span class="num">2</span><span><code>git merge --abort</code> cancels the merge and restores your branch</span></li>
      <li><span class="num">3</span><span>Use it any time you feel lost</span></li>
    </ul></div>''',
        "speak": 'Unmerged paths is your to-do list: every file listed under it still has a conflict. The same status tells you the way out. Git merge dash dash abort cancels the whole merge, and puts your branch back exactly as it was before you ran git merge. Use it any time you feel lost.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Reading Conflict Markers</div>
    <pre class="code"><code>public class Constants {
&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD
    public static final double INTAKE_SPEED = 0.9;
=======
    public static final double INTAKE_SPEED = 0.4;
&gt;&gt;&gt;&gt;&gt;&gt;&gt; main
    public static final double SHOOTER_SPEED = 0.8;
}</code></pre>''',
        "speak": 'Git edits the conflicted file and wraps each conflict in markers. Open Constants dot java, and this is what you see.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What the Markers Mean</h2><ul>
      <li><span class="num">1</span><span><code>&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</code> starts the conflict; above <code>=======</code> is your side</span></li>
      <li><span class="num">2</span><span><code>=======</code> is the divider</span></li>
      <li><span class="num">3</span><span>Between <code>=======</code> and <code>&gt;&gt;&gt;&gt;&gt;&gt;&gt; main</code> is the incoming side</span></li>
      <li><span class="num">4</span><span>Lines outside the markers merged fine</span></li>
      <li><span class="num">5</span><span>The file will not compile until you remove the markers</span></li>
    </ul></div>''',
        "speak": "The line of less-than signs followed by HEAD starts the conflict. Everything between it and the line of equals signs is your side: the version on the branch you are standing on. Here that is Maya's zero point nine. The equals line is the divider. Everything between the divider and the line of greater-than signs is the incoming side, the version from the branch you are merging in, whose name appears after the greater-than signs.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What the Markers Mean</h2><ul>
      <li><span class="num">1</span><span><code>&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</code> starts the conflict; above <code>=======</code> is your side</span></li>
      <li><span class="num">2</span><span><code>=======</code> is the divider</span></li>
      <li><span class="num">3</span><span>Between <code>=======</code> and <code>&gt;&gt;&gt;&gt;&gt;&gt;&gt; main</code> is the incoming side</span></li>
      <li><span class="num">4</span><span>Lines outside the markers merged fine</span></li>
      <li><span class="num">5</span><span>The file will not compile until you remove the markers</span></li>
    </ul></div>''',
        "speak": "Here it is Dana's zero point four. Lines outside the markers merged fine and are not in dispute. The file as it stands will not compile, because the markers are not Java. Your job is to turn the whole block, markers included, into the final code you want.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Resolving It in V S Code</h2><ul>
      <li><span class="num">1</span><span>Conflicted file is under **Merge Changes**, marked <code>C</code></span></li>
      <li><span class="num">2</span><span>**Accept Current Change** keeps your side</span></li>
      <li><span class="num">3</span><span>**Accept Incoming Change** keeps the incoming side</span></li>
      <li><span class="num">4</span><span>**Accept Both Changes** keeps both</span></li>
      <li><span class="num">5</span><span>**Compare Changes** shows a side-by-side view</span></li>
    </ul></div>''',
        "speak": 'Open the file in V S Code. In the Source Control panel, the conflicted file is listed under Merge Changes and marked with a C. Above the conflict, V S Code shows clickable choices. Accept Current Change keeps your side. Accept Incoming Change keeps the incoming side.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Resolving It in V S Code</h2><ul>
      <li><span class="num">1</span><span>Conflicted file is under **Merge Changes**, marked <code>C</code></span></li>
      <li><span class="num">2</span><span>**Accept Current Change** keeps your side</span></li>
      <li><span class="num">3</span><span>**Accept Incoming Change** keeps the incoming side</span></li>
      <li><span class="num">4</span><span>**Accept Both Changes** keeps both</span></li>
      <li><span class="num">5</span><span>**Compare Changes** shows a side-by-side view</span></li>
    </ul></div>''',
        "speak": 'Accept Both Changes keeps both, one after the other. And Compare Changes opens a side-by-side view. Newer versions may also offer a Resolve in Merge Editor button, which shows both sides and the result in three panes. It does the same job.',
    },
    {
        "screen": '''<pre class="code"><code>public class Constants {
    public static final double INTAKE_SPEED = 0.5;
    public static final double SHOOTER_SPEED = 0.8;
}</code></pre>''',
        "speak": 'None of these is the right one automatically. The right result is the one the two of you decide on, and sometimes it is a mix that neither of you wrote. Maya and Dana talk, agree on zero point five, and Maya clicks any choice, then types the agreed value, so the file reads like this.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Check for Leftover Markers</div>
    <pre class="code"><code>git diff --check</code></pre>''',
        "speak": 'Save the file. Before you go on, check that no marker is left behind. You can also just search the file for the less-than markers. If git diff dash dash check prints nothing, no conflict markers remain. If one is still in the file, it prints a line saying leftover conflict marker.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Committing the Fix</div>
    <pre class="code"><code>git add Constants.java
git status</code></pre><pre class="code"><code>On branch faster-intake
Your branch is up to date with 'origin/faster-intake'.

All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
	modified:   Constants.java</code></pre>''',
        "speak": 'Resolving a file is not finished until Git is told. Stage the file, which tells Git this one is resolved, and then commit. Git status now says all conflicts fixed but you are still merging.',
    },
    {
        "screen": '''<pre class="code"><code>git commit</code></pre><pre class="code"><code>[faster-intake 73d4595] Merge branch 'main' into faster-intake</code></pre>''',
        "speak": 'Now commit. Git offers the default message, merge branch main into faster intake. Leave it, or add a line saying how you resolved it. Then build or test the robot code.',
    },
    {
        "screen": '''<pre class="code"><code>git push</code></pre><pre class="code"><code>   1639be1..73d4595  faster-intake -&gt; faster-intake</code></pre>''',
        "speak": 'And push, so your pull request has the fix.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Same Steps in V S Code</h2><ul>
      <li><span class="num">1</span><span>Click the <code>+</code> next to the file under **Merge Changes**: that is <code>git add</code></span></li>
      <li><span class="num">2</span><span>Check the commit message box holds the merge message</span></li>
      <li><span class="num">3</span><span>Click **Commit**</span></li>
      <li><span class="num">4</span><span>Unresolved files: <code>Committing is not possible because you have unmerged files.</code></span></li>
    </ul></div>''',
        "speak": 'In V S Code, the same steps are: click the plus next to the file under Merge Changes to stage it, which is the same as git add. Check that the commit message box already holds the merge message, and click Commit. If you try to commit while a file is still unresolved, Git refuses and says committing is not possible because you have unmerged files.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Resolving on GitHub</h2><ul>
      <li><span class="num">1</span><span>A pull request with conflicts may show **Resolve conflicts**</span></li>
      <li><span class="num">2</span><span>It opens a web editor with the same markers</span></li>
      <li><span class="num">3</span><span>**Mark as resolved**, then **Commit merge**</span></li>
      <li><span class="num">4</span><span>Only handles simple conflicts; afterwards run <code>git pull</code></span></li>
    </ul></div>''',
        "speak": 'If your pull request shows that it has conflicts, you may see a Resolve conflicts button near the bottom of the page. It opens an editor on the website with the same markers and the same decision to make. When you finish, Mark as resolved, and then Commit merge, merge the whole base branch into your branch, exactly like git merge main on your laptop.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Resolving on GitHub</h2><ul>
      <li><span class="num">1</span><span>A pull request with conflicts may show **Resolve conflicts**</span></li>
      <li><span class="num">2</span><span>It opens a web editor with the same markers</span></li>
      <li><span class="num">3</span><span>**Mark as resolved**, then **Commit merge**</span></li>
      <li><span class="num">4</span><span>Only handles simple conflicts; afterwards run <code>git pull</code></span></li>
    </ul></div>''',
        "speak": 'The button only handles simple conflicts, where two people changed the same lines. For the rest, use your laptop. After using it, run git pull on your branch.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Fewer, Smaller Conflicts</h2><ul>
      <li><span class="num">1</span><span>Catch up with <code>main</code> often (30.2)</span></li>
      <li><span class="num">2</span><span>Keep branches and pull requests small and short-lived</span></li>
      <li><span class="num">3</span><span>Tell a teammate before changing a shared file like <code>Constants.java</code></span></li>
      <li><span class="num">4</span><span>Edit different lines when you can</span></li>
    </ul></div>''',
        "speak": "You cannot avoid conflicts, but you can make them small. Catch up with main often, so you only ever merge a day's worth of changes. Keep branches and pull requests small and short-lived. Tell a teammate before you change a shared file like Constants dot java, and edit different lines when you can.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Panicking and deleting the repo: <code>git merge --abort</code> is safe</span></li>
      <li><span class="num">2</span><span>Leaving the markers in the file</span></li>
      <li><span class="num">3</span><span>Picking a side without asking</span></li>
      <li><span class="num">4</span><span>Accepting both changes without reading the result</span></li>
      <li><span class="num">5</span><span>Forgetting to <code>git add</code> and commit</span></li>
    </ul></div>''',
        "speak": "Some pitfalls. Do not panic and delete the repo. A conflict does not damage anything, and git merge abort returns you to where you started. Do not leave the markers in the file, because they are not Java and the code will not compile. Do not pick a side without asking, since accepting the current change can silently throw away a teammate's work.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Panicking and deleting the repo: <code>git merge --abort</code> is safe</span></li>
      <li><span class="num">2</span><span>Leaving the markers in the file</span></li>
      <li><span class="num">3</span><span>Picking a side without asking</span></li>
      <li><span class="num">4</span><span>Accepting both changes without reading the result</span></li>
      <li><span class="num">5</span><span>Forgetting to <code>git add</code> and commit</span></li>
    </ul></div>''',
        "speak": 'If you accept both changes, read the result, because you might get two constants with the same name, or two motors on the same port. And do not forget to git add and commit. Until you do, the merge is still paused.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A conflict: two branches changed the same lines differently</span></li>
      <li><span class="num">2</span><span><code>git status</code> lists <code>Unmerged paths</code>; <code>git merge --abort</code> restores your branch</span></li>
      <li><span class="num">3</span><span>Your side is above <code>=======</code>, the incoming side below; delete all three marker lines</span></li>
      <li><span class="num">4</span><span>Finish with <code>git add</code>, <code>git commit</code>, <code>git push</code> after you build</span></li>
    </ul></div>''',
        "speak": 'Key takeaways. A merge conflict happens when two branches change the same lines in different ways. Git pauses and asks you to decide. Git status lists the unmerged paths, and merge abort cancels the merge. Your side is between the HEAD line and the divider; the incoming side is between the divider and the last marker. Edit the block until it holds the code you want, and delete all three marker lines.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>A conflict: two branches changed the same lines differently</span></li>
      <li><span class="num">2</span><span><code>git status</code> lists <code>Unmerged paths</code>; <code>git merge --abort</code> restores your branch</span></li>
      <li><span class="num">3</span><span>Your side is above <code>=======</code>, the incoming side below; delete all three marker lines</span></li>
      <li><span class="num">4</span><span>Finish with <code>git add</code>, <code>git commit</code>, <code>git push</code> after you build</span></li>
    </ul></div>''',
        "speak": 'V S Code offers Accept Current, Incoming, Both and Compare, but the right answer is whatever you and your teammate agree on. Finish with git add, git commit and git push, after you build or test. Catching up often and keeping changes small keeps conflicts rare and easy.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Open the lesson page for the checklist</span></li>
      <li><span class="num">2</span><span>Do it with a partner on <code>git-learning</code></span></li>
      <li><span class="num">3</span><span>Each step says what you should see</span></li>
    </ul></div>''',
        "speak": 'The lesson page has a Try It Yourself checklist. With a partner on the git learning repo, you both change the same line differently, cause a conflict, read the markers, resolve it together, and finish the merge. Then swap roles, and practice aborting a merge too.',
    },
]
