BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 30 &middot; Git: History &amp; Merging</div>
      <h1>Reading History</h1>
      <p class="scr-sub">Four read-only commands that answer: what changed since it worked?</p>
    </div>''',
        "speak": 'In chapter thirty, we learn to read history and merge work together. This first lesson is about reading history. On a robot team, the most common sentence in the pit is, it worked yesterday. Every commit you made in chapter twenty-nine is still in your repository, so Git can answer the question that follows: what changed since it worked?',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Four Read-Only Commands</h2><ul>
      <li><span class="num">1</span><span><code>git log</code> lists the commits: what happened</span></li>
      <li><span class="num">2</span><span><code>git diff</code> shows the exact lines that differ: what changed</span></li>
      <li><span class="num">3</span><span><code>git show</code> shows one commit in full: what that commit did</span></li>
      <li><span class="num">4</span><span><code>git blame</code> shows who last changed each line: where this line came from</span></li>
    </ul></div>''',
        "speak": 'There are four commands. Git log lists the commits. Git diff shows the exact lines that differ between two versions. Git show shows one commit in full. And git blame shows, for each line of a file, the commit that last changed it. None of them change your files or your history, so you can run them as often as you like. Practice on your own repo from chapter twenty-nine.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">git log: the List of Commits</div>
    <pre class="code"><code>git log -n 2</code></pre><pre class="code"><code>commit 2dab3c1122caef1cb72b91f332953440f49e2027
Author: Sam Ortiz &lt;sam@example.com&gt;
Date:   Thu Nov 12 10:00:00 2026 -0500

    Lower shooter speed to stop jams

commit ac48f039e35db73c782394319a20a86f0915b5ba
Author: Sam Ortiz &lt;sam@example.com&gt;
Date:   Mon Nov 9 10:00:00 2026 -0500

    Speed up intake</code></pre>''',
        "speak": 'Run git log with no options and Git prints every commit on your current branch, newest first, with the full hash, the author, the date and the message. Dash n two limits the output to the two newest commits.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Pager</h2><ul>
      <li><span class="num">1</span><span>Long output opens in a pager: space for next page, arrow keys to scroll</span></li>
      <li><span class="num">2</span><span>Press <code>q</code> to quit</span></li>
      <li><span class="num">3</span><span>If the screen looks stuck, press <code>q</code></span></li>
    </ul></div>''',
        "speak": 'When the output is longer than your terminal window, Git opens it in a pager, a scrolling viewer. Press the space bar for the next page, the arrow keys to scroll, and q to quit. Nothing is broken if the screen looks stuck. Just press q.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Options You Will Use Every Week</h2><ul>
      <li><span class="num">1</span><span><code>--oneline</code>: one short line per commit</span></li>
      <li><span class="num">2</span><span><code>--graph --all</code>: draw every branch as a picture</span></li>
      <li><span class="num">3</span><span><code>--stat</code>: list the files each commit changed</span></li>
      <li><span class="num">4</span><span><code>-p</code>: add the exact line changes</span></li>
      <li><span class="num">5</span><span>A file name after <code>--</code> keeps only commits that touched that file</span></li>
    </ul></div>''',
        "speak": 'You almost never need all that detail. Dash dash oneline prints one short line per commit, and a short hash is enough to name a commit in any other command. Dash dash graph, dash dash all, draws the branches as a picture, including every branch. Dash dash stat adds the files each commit changed. Dash p adds the exact line changes. And a file name after two dashes keeps only the commits that changed that file.',
    },
    {
        "screen": '''<pre class="code"><code>git log --oneline --graph --all</code></pre><pre class="code"><code>* 2dab3c1 Lower shooter speed to stop jams
| * da85a27 Add arm angle limit
|/
* ac48f03 Speed up intake
* 8ad8df8 Add DriveMotor class
* 4719f01 Add Constants class with intake and shooter speeds</code></pre>''',
        "speak": 'Here is the graph view. Read it from the top. The top commit is on main, and the other one is on the arm limits branch. Both started from the same earlier commit, which is where the line splits. Each star is one commit.',
    },
    {
        "screen": '''<pre class="code"><code>git log --oneline -- Constants.java</code></pre><pre class="code"><code>2dab3c1 Lower shooter speed to stop jams
ac48f03 Speed up intake
4719f01 Add Constants class with intake and shooter speeds</code></pre>''',
        "speak": 'And here is the history of just one file. The Drive Motor commit is missing, because it did not touch Constants dot java.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Searching History</h2><ul>
      <li><span class="num">1</span><span><code>--author="Sam"</code> and <code>--since="2026-11-09"</code> filter by person or date</span></li>
      <li><span class="num">2</span><span><code>-S"text"</code> (the pickaxe) finds commits that changed how many times the text appears</span></li>
      <li><span class="num">3</span><span>It finds the commit that added or removed the text</span></li>
    </ul></div>''',
        "speak": 'Two more filters answer, when did this happen, and when did this word appear? Dash dash author and dash dash since keep only commits by that author, or after that date. Dash capital S, the pickaxe, keeps only the commits that changed how many times some text appears in the code. That means the commit that added it, or removed it.',
    },
    {
        "screen": '''<pre class="code"><code>git log -S"0.9" --oneline</code></pre><pre class="code"><code>ac48f03 Speed up intake</code></pre>''',
        "speak": 'For example, the value zero point nine first appeared in the intake commit. The same trick finds when a method name or a constant was added or deleted.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">git diff: the Lines That Differ</div>
    <pre class="code"><code>git diff</code></pre><pre class="code"><code>diff --git a/Constants.java b/Constants.java
index e22ea37..2b304f4 100644
--- a/Constants.java
+++ b/Constants.java
@@ -1,4 +1,4 @@
 public class Constants {
-    public static final double INTAKE_SPEED = 0.9;
+    public static final double INTAKE_SPEED = 1.0;
     public static final double SHOOTER_SPEED = 0.75;
 }</code></pre>''',
        "speak": 'Now git diff. It compares two versions of your files and prints only the lines that differ. With no options, it compares your working tree against the staging area, so it shows the edits you have made but not yet staged with git add.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">How to Read a Diff</h2><ul>
      <li><span class="num">1</span><span>The <code>---</code> line is the old version, the <code>+++</code> line is the new one</span></li>
      <li><span class="num">2</span><span>The <code>@@</code> line says which lines of the file this chunk covers</span></li>
      <li><span class="num">3</span><span>A line starting with <code>-</code> was removed; a line starting with <code>+</code> was added</span></li>
      <li><span class="num">4</span><span>A line with neither is unchanged context</span></li>
      <li><span class="num">5</span><span>A changed line appears twice: before and after</span></li>
    </ul></div>''',
        "speak": 'How do you read it? The three-dash line is the old version, and the three-plus line is the new one. The line starting with two at signs says which lines of the file this chunk covers. A line starting with a minus was removed. A line starting with a plus was added. A line with neither is unchanged context. So a changed line appears twice, once with a minus for before, and once with a plus for after.',
    },
    {
        "screen": '''<pre class="code"><code>git diff --staged</code></pre>''',
        "speak": 'After you stage the file with git add, plain git diff prints nothing, because nothing is unstaged any more. To see what is staged and about to go into your next commit, add dash dash staged.',
    },
    {
        "screen": '''<pre class="code"><code>git diff main arm-limits --stat</code></pre><pre class="code"><code> ArmLimits.java | 3 +++
 Constants.java | 2 +-
 2 files changed, 4 insertions(+), 1 deletion(-)</code></pre>''',
        "speak": 'You can also compare any two commits or branches by naming them. Add dash dash stat for a summary instead of every line.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Limiting a Comparison</h2><ul>
      <li><span class="num">1</span><span>Add a file name at the end: <code>git diff ac48f03 HEAD -- Constants.java</code></span></li>
      <li><span class="num">2</span><span><code>HEAD</code> is the commit you currently have checked out</span></li>
      <li><span class="num">3</span><span><code>HEAD~1</code> is the commit just before it</span></li>
    </ul></div>''',
        "speak": 'Add a file name at the end to limit a comparison to one file. HEAD always means the commit you currently have checked out, and HEAD tilde one means the commit just before it.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">git show: One Commit in Full</div>
    <pre class="code"><code>git show HEAD</code></pre><pre class="code"><code>commit 2dab3c1122caef1cb72b91f332953440f49e2027
Author: Sam Ortiz &lt;sam@example.com&gt;
Date:   Thu Nov 12 10:00:00 2026 -0500

    Lower shooter speed to stop jams

diff --git a/Constants.java b/Constants.java
index 8a52ca8..e22ea37 100644
--- a/Constants.java
+++ b/Constants.java
@@ -1,4 +1,4 @@
 public class Constants {
     public static final double INTAKE_SPEED = 0.9;
-    public static final double SHOOTER_SPEED = 0.8;
+    public static final double SHOOTER_SPEED = 0.75;
 }</code></pre>''',
        "speak": "Git show, followed by a commit, prints that commit's message and the changes it made. A commit can be a hash, a branch name, HEAD, or HEAD tilde one. It is the same as git log dash p dash one, for any commit you choose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">git show --stat</h2><ul>
      <li><span class="num">1</span><span><code>git show --stat ac48f03</code> lists only the files that commit touched</span></li>
    </ul></div>''',
        "speak": 'Add dash dash stat to see only the list of files that commit touched.',
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">git blame: Who Last Changed This Line?</div>
    <pre class="code"><code>git blame Constants.java</code></pre><pre class="code"><code>^4719f01 (Sam Ortiz 2026-11-02 10:00:00 -0500 1) public class Constants {
ac48f039 (Sam Ortiz 2026-11-09 10:00:00 -0500 2)     public static final double INTAKE_SPEED = 0.9;
2dab3c11 (Sam Ortiz 2026-11-12 10:00:00 -0500 3)     public static final double SHOOTER_SPEED = 0.75;
^4719f01 (Sam Ortiz 2026-11-02 10:00:00 -0500 4) }</code></pre>''',
        "speak": 'Git blame prints a file with one extra column on the left: for every line, the commit that last changed it, who made it and when.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading Blame</h2><ul>
      <li><span class="num">1</span><span>Line 2 was last changed by commit <code>ac48f039</code> on 11-09-2026</span></li>
      <li><span class="num">2</span><span>A <code>^</code> before a hash marks the very first commit in the repository</span></li>
      <li><span class="num">3</span><span><code>-L 2,2</code> limits the output to one line</span></li>
      <li><span class="num">4</span><span>Blame says which commit, not why: follow it with <code>git show</code></span></li>
    </ul></div>''',
        "speak": 'Line two was last changed by that commit on eleven, oh nine, twenty twenty-six. A caret in front of a hash marks the first commit in the repository, meaning that line has not changed since it was first committed. Dash capital L limits the output to the lines you ask for.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Reading Blame</h2><ul>
      <li><span class="num">1</span><span>Line 2 was last changed by commit <code>ac48f039</code> on 11-09-2026</span></li>
      <li><span class="num">2</span><span>A <code>^</code> before a hash marks the very first commit in the repository</span></li>
      <li><span class="num">3</span><span><code>-L 2,2</code> limits the output to one line</span></li>
      <li><span class="num">4</span><span>Blame says which commit, not why: follow it with <code>git show</code></span></li>
    </ul></div>''',
        "speak": 'Blame only tells you which commit last touched a line. It does not tell you why. The next step is always git show with that hash. On a team, the author column tells you who to ask, not who to blame.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where These Live in V S Code</h2><ul>
      <li><span class="num">1</span><span>Source Control panel: click a changed file for a side-by-side diff</span></li>
      <li><span class="num">2</span><span>Explorer panel: the Timeline section lists commits for the open file</span></li>
      <li><span class="num">3</span><span>Newer versions can show the commit graph too</span></li>
    </ul></div>''',
        "speak": 'You can read history without leaving V S Code. In the Source Control panel, click a changed file to open a side-by-side diff, the old version on the left and your edits on the right. In the Explorer panel, the Timeline section at the bottom lists the commits that changed the file you have open.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where These Live in V S Code</h2><ul>
      <li><span class="num">1</span><span>Source Control panel: click a changed file for a side-by-side diff</span></li>
      <li><span class="num">2</span><span>Explorer panel: the Timeline section lists commits for the open file</span></li>
      <li><span class="num">3</span><span>Newer versions can show the commit graph too</span></li>
    </ul></div>''',
        "speak": 'Click one to see what it changed. Newer versions can show the commit graph as well. The terminal commands work the same on Windows, Mac and Linux, and they are what you will use when you are helping a teammate over their shoulder.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>The terminal looks frozen: Git opened its pager, press <code>q</code></span></li>
      <li><span class="num">2</span><span><code>git diff</code> after <code>git add</code> shows nothing: use <code>git diff --staged</code></span></li>
      <li><span class="num">3</span><span><code>git log</code> shows only the current branch: add <code>--all</code></span></li>
      <li><span class="num">4</span><span><code>-S</code> misses changed values: search the new or old value</span></li>
      <li><span class="num">5</span><span>Blame is not the answer: follow it with <code>git show</code></span></li>
    </ul></div>''',
        "speak": 'A few pitfalls. If the terminal looks frozen when git log fills the screen, Git opened its pager. Press q. If git diff shows nothing after git add, use dash dash staged. Git log shows only the current branch until you add dash dash all. The pickaxe counts how many times text appears, so changing a value on one line can leave the count the same.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>The terminal looks frozen: Git opened its pager, press <code>q</code></span></li>
      <li><span class="num">2</span><span><code>git diff</code> after <code>git add</code> shows nothing: use <code>git diff --staged</code></span></li>
      <li><span class="num">3</span><span><code>git log</code> shows only the current branch: add <code>--all</code></span></li>
      <li><span class="num">4</span><span><code>-S</code> misses changed values: search the new or old value</span></li>
      <li><span class="num">5</span><span>Blame is not the answer: follow it with <code>git show</code></span></li>
    </ul></div>''',
        "speak": 'Search for the new or old value instead. And blame shows the last commit to touch a line, which may be a rename or a reformat, so follow it with git show to see what really changed.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>History is read-only to look at</span></li>
      <li><span class="num">2</span><span><code>git log --oneline --graph --all</code> is the quick overview</span></li>
      <li><span class="num">3</span><span><code>git diff</code> for unstaged, <code>--staged</code> for the next commit, <code>git diff A B</code> for any two</span></li>
      <li><span class="num">4</span><span><code>git show</code> prints one commit; <code>git blame</code> names the last commit per line</span></li>
      <li><span class="num">5</span><span>Press <code>q</code> to leave the pager</span></li>
    </ul></div>''',
        "speak": 'Key takeaways. Looking at history never changes your files or commits. Git log, oneline, graph, all, is the quick overview, and a file name or the pickaxe narrows it. Git diff shows unstaged edits, dash dash staged shows what the next commit will contain, and you can compare any two commits or branches.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>History is read-only to look at</span></li>
      <li><span class="num">2</span><span><code>git log --oneline --graph --all</code> is the quick overview</span></li>
      <li><span class="num">3</span><span><code>git diff</code> for unstaged, <code>--staged</code> for the next commit, <code>git diff A B</code> for any two</span></li>
      <li><span class="num">4</span><span><code>git show</code> prints one commit; <code>git blame</code> names the last commit per line</span></li>
      <li><span class="num">5</span><span>Press <code>q</code> to leave the pager</span></li>
    </ul></div>''',
        "speak": 'Minus lines are old, plus lines are new. Git show prints one commit, and git blame names the last commit to touch each line. Press q to leave the pager. V S Code shows the same information.',
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Open the lesson page for the checklist</span></li>
      <li><span class="num">2</span><span>Run it in your own repo from Ch.29</span></li>
      <li><span class="num">3</span><span>Each step says what you should see</span></li>
    </ul></div>''',
        "speak": "The lesson page has a Try It Yourself checklist. Work through it in your own repo from chapter twenty-nine: list your commits, read a diff, show a commit, and find a line's origin with blame. Each step says what you should see when it worked.",
    },
]
