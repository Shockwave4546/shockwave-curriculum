BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 29 &middot; Git &amp; GitHub Basics</div>
      <h1>Working as a Team</h1>
      <p class="scr-sub">Branch, pull request, review, Squash and merge &mdash; on the team&rsquo;s <code>git-learning</code> repo.</p>
    </div>''',
        "speak": "Until now you worked alone in your own repository. A robot team has many people changing the same code, so it adds a few rules. In this lesson you join the team on git hub and practice the team's workflow on the team's shared git dash learning repo, a safe place built for exactly this. Nothing in git learning is robot code, so you can't break the robot.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Joining the Team on GitHub</h2><ul>
      <li><span class="num">1</span><span>Your mentor adds your GitHub username to the team&rsquo;s organization, <code>Shockwave4546</code></span></li>
      <li><span class="num">2</span><span>GitHub sends an <b>invitation</b> to your account email, and shows a notification</span></li>
      <li><span class="num">3</span><span>Accept it; then you can see the team&rsquo;s repositories</span></li>
      <li><span class="num">4</span><span>Practice repo: <code>github.com/Shockwave4546/git-learning</code></span></li>
      <li><span class="num">5</span><span>No invitation? Check spam and the email on your account, then ask your mentor</span></li>
    </ul></div>''',
        "speak": "Your mentor adds your git hub username to the team's git hub organization, Shockwave four five four six. Git hub then sends an invitation to the email address on your account, and shows it as a notification on git hub. Open it and accept the invitation.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Joining the Team on GitHub</h2><ul>
      <li><span class="num">1</span><span>Your mentor adds your GitHub username to the team&rsquo;s organization, <code>Shockwave4546</code></span></li>
      <li><span class="num">2</span><span>GitHub sends an <b>invitation</b> to your account email, and shows a notification</span></li>
      <li><span class="num">3</span><span>Accept it; then you can see the team&rsquo;s repositories</span></li>
      <li><span class="num">4</span><span>Practice repo: <code>github.com/Shockwave4546/git-learning</code></span></li>
      <li><span class="num">5</span><span>No invitation? Check spam and the email on your account, then ask your mentor</span></li>
    </ul></div>''',
        "speak": "After that, you can see the team's repositories. The team's practice repo is git hub dot com slash Shockwave four five four six slash git dash learning. If you don't see the invitation, check your spam folder, and check that the email address on your git hub account is the one your mentor used. Then ask your mentor.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Team&rsquo;s Workflow</h2><ul>
      <li><span class="num">1</span><span><b>Branch</b> for your task</span></li>
      <li><span class="num">2</span><span><b>Commit</b> small commits on your branch</span></li>
      <li><span class="num">3</span><span><b>Push</b> your branch to GitHub</span></li>
      <li><span class="num">4</span><span><b>Open a pull request</b> proposing a merge into <code>main</code></span></li>
      <li><span class="num">5</span><span><b>Review</b> by a mentor: comments, then approval</span></li>
      <li><span class="num">6</span><span><b>Squash and merge</b> by a mentor</span></li>
    </ul></div>''',
        "speak": "Every change to the team's code follows the same path. One, branch: start a new branch for your task. Two, commit: make small commits on your branch. Three, push your branch to git hub. Four, open a pull request on git hub, proposing to merge your branch into main. Five, review: a mentor reads your changes, comments, and approves. And six, squash and merge: a mentor merges the pull request into main, and your branch has done its job.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Main Is Protected</div>
    <pre class="code"><code>remote: error: GH006: Protected branch update failed for refs/heads/main.</code></pre>''',
        "speak": "The main branch is protected. Git hub will not let anyone push to it directly. Protected branch rules can require, among other things, that changes arrive through a reviewed pull request. If you try to push to main anyway, git hub refuses the push with a message that starts like this. That is not a mistake to be afraid of. It's the protection doing its job. Create a branch and open a pull request instead.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Clone git-learning</div>
    <pre class="code"><code>git clone &lt;the link your mentor sent&gt;
cd git-learning</code></pre>''',
        "speak": "Clone the team repo the same way you cloned your own. Use the link your mentor sent. Because you cloned it, origin already points at the team's copy. Run git status, and you should be on main with a clean working tree.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Make a Change on a Branch</div>
    <pre class="code"><code>git switch main
git pull
git switch -c add-maya-to-roster</code></pre>''',
        "speak": "Your mentor will tell you what the practice change is. In this lesson it's adding your name to a file called practice slash roster dot text. Always start from an up to date main, then branch. Git pull downloads any new commits from git hub and brings them into the branch you're on, so your new branch starts from the team's latest work. Lesson thirty point two explains pulling in full.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Commit and Push</div>
    <pre class="code"><code>git add practice/roster.txt
git commit -m "Add Maya to the practice roster"
git push -u origin add-maya-to-roster</code></pre>
    <pre class="code"><code>[add-maya-to-roster 4ae8250] Add Maya to the practice roster
 1 file changed, 1 insertion(+)
To https://github.com/Shockwave4546/git-learning.git
 * [new branch]      add-maya-to-roster -&gt; add-maya-to-roster
branch 'add-maya-to-roster' set up to track 'origin/add-maya-to-roster'.</code></pre>''',
        "speak": "Now edit the file, then commit and push. Git prints the new commit, then the new branch going to git hub. When you push a new branch, git hub usually also prints a line with a link for creating a pull request. You can click it, or follow the steps in the next section.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Open a Pull Request</h2><ul>
      <li><span class="num">1</span><span>A <b>pull request</b> (PR) proposes merging one branch into another, and is a place to discuss</span></li>
      <li><span class="num">2</span><span>Click <b>Compare &amp; pull request</b> (or <b>Pull requests</b> then <b>New pull request</b>)</span></li>
      <li><span class="num">3</span><span>Check: <b>base</b> is <code>main</code>, <b>compare</b> is your branch</span></li>
      <li><span class="num">4</span><span>Write a title and a description of <i>what</i> and <i>why</i>, then <b>Create pull request</b></span></li>
    </ul></div>''',
        "speak": "A pull request, or P R, proposes merging the changes on one branch into another. It's also a place to discuss the work before it becomes part of main. On the repository's page on git hub, click Compare and pull request on the banner that appears after your push.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Open a Pull Request</h2><ul>
      <li><span class="num">1</span><span>A <b>pull request</b> (PR) proposes merging one branch into another, and is a place to discuss</span></li>
      <li><span class="num">2</span><span>Click <b>Compare &amp; pull request</b> (or <b>Pull requests</b> then <b>New pull request</b>)</span></li>
      <li><span class="num">3</span><span>Check: <b>base</b> is <code>main</code>, <b>compare</b> is your branch</span></li>
      <li><span class="num">4</span><span>Write a title and a description of <i>what</i> and <i>why</i>, then <b>Create pull request</b></span></li>
    </ul></div>''',
        "speak": "Or open the Pull requests tab and click New pull request. Check the two branch menus: base should be main, and compare should be your branch. Write a title, a short summary like a commit message, and a description that says what you changed and why. Then click Create pull request.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Parts of a Pull Request Page</h2><ul>
      <li><span class="num">1</span><span><b>Conversation</b> &mdash; description, comments, reviews, timeline</span></li>
      <li><span class="num">2</span><span><b>Commits</b> &mdash; each commit on your branch</span></li>
      <li><span class="num">3</span><span><b>Checks</b> &mdash; results of automated tests or builds</span></li>
      <li><span class="num">4</span><span><b>Files changed</b> &mdash; the exact lines added and removed; reviewers comment here</span></li>
      <li><span class="num">5</span><span>The <b>merge box</b> &mdash; what still has to happen before merging</span></li>
    </ul></div>''',
        "speak": "A pull request page has several parts. Conversation holds the description, comments, reviews, and a timeline of activity. Commits lists each commit on your branch. Checks shows results of any automated tests or builds the repository runs. Files changed shows the exact lines you added and removed, and this is what reviewers comment on. And the merge box at the bottom shows what still has to happen, such as an approval, before the P R can be merged.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Review</h2><ul>
      <li><span class="num">1</span><span>A mentor reviews; teammates can read and comment too</span></li>
      <li><span class="num">2</span><span>Reviewer opens <b>Files changed</b>, comments on lines, marks files <b>Viewed</b></span></li>
      <li><span class="num">3</span><span><b>Comment</b> &mdash; general feedback</span></li>
      <li><span class="num">4</span><span><b>Approve</b> &mdash; good to merge</span></li>
      <li><span class="num">5</span><span><b>Request changes</b> &mdash; must be addressed first</span></li>
    </ul></div>''',
        "speak": "A mentor reviews your pull request. Teammates can read and comment on each other's pull requests too, and that's good practice for reviewing. A reviewer opens Files changed, reads each file, and can leave comments on specific lines.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Review</h2><ul>
      <li><span class="num">1</span><span>A mentor reviews; teammates can read and comment too</span></li>
      <li><span class="num">2</span><span>Reviewer opens <b>Files changed</b>, comments on lines, marks files <b>Viewed</b></span></li>
      <li><span class="num">3</span><span><b>Comment</b> &mdash; general feedback</span></li>
      <li><span class="num">4</span><span><b>Approve</b> &mdash; good to merge</span></li>
      <li><span class="num">5</span><span><b>Request changes</b> &mdash; must be addressed first</span></li>
    </ul></div>''',
        "speak": "They can mark each file Viewed to keep track of their progress. When they're done, they submit the review as one of three types. Comment is general feedback, with no approval or rejection. Approve means the changes are good to merge. Request changes is feedback that must be addressed before the P R can be merged.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Responding to Review</div>
    <pre class="code"><code>git add practice/roster.txt
git commit -m "Put Maya's name in alphabetical order"
git push</code></pre>''',
        "speak": "If you're asked for changes, do not open a new pull request. Make the fix on the same branch, commit, and push. The pull request updates by itself with your new commit, because it follows your branch. Reply to each comment on git hub, even if it's only fixed, or good catch.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Code Review Etiquette</h2><ul>
      <li><span class="num">1</span><span><b>Author:</b> keep pull requests small; a 100-line PR gets a real review, a 1,000-line one gets a rubber stamp</span></li>
      <li><span class="num">2</span><span><b>Author:</b> feedback is about the code, not you; answer every comment</span></li>
      <li><span class="num">3</span><span><b>Reviewer:</b> ask, don&rsquo;t accuse &mdash; &ldquo;What happens if the sensor is null here?&rdquo;</span></li>
      <li><span class="num">4</span><span><b>Reviewer:</b> approve good-enough work and praise good ideas</span></li>
    </ul></div>''',
        "speak": "Reviews are how a team gets better together, and they go best when everyone is kind and specific. As the author, keep pull requests small. A hundred line P R gets a real review, and a thousand line P R gets a quick glance and a rubber stamp. Explain the why in the description.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Code Review Etiquette</h2><ul>
      <li><span class="num">1</span><span><b>Author:</b> keep pull requests small; a 100-line PR gets a real review, a 1,000-line one gets a rubber stamp</span></li>
      <li><span class="num">2</span><span><b>Author:</b> feedback is about the code, not you; answer every comment</span></li>
      <li><span class="num">3</span><span><b>Reviewer:</b> ask, don&rsquo;t accuse &mdash; &ldquo;What happens if the sensor is null here?&rdquo;</span></li>
      <li><span class="num">4</span><span><b>Reviewer:</b> approve good-enough work and praise good ideas</span></li>
    </ul></div>''',
        "speak": "Remember that feedback is about the code, not about you, and respond to every comment, even with a few words. As a reviewer, ask, don't accuse. What happens if the sensor is null here, teaches. This is broken, shuts people down. And approve good enough work, and praise good ideas out loud. Perfect is the enemy of merged.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Squash and Merge</h2><ul>
      <li><span class="num">1</span><span>For now, <b>only mentors</b> approve and merge; students get merge rights one at a time later</span></li>
      <li><span class="num">2</span><span><b>Squash and merge</b> turns all your branch&rsquo;s commits into <b>one</b> commit on <code>main</code></span></li>
      <li><span class="num">3</span><span>Merge methods: <b>Create a merge commit</b>, <b>Squash and merge</b>, <b>Rebase and merge</b></span></li>
      <li><span class="num">4</span><span>Confirm, then use <b>Delete branch</b></span></li>
      <li><span class="num">5</span><span>After a squash merge, start the next task on a <b>new</b> branch</span></li>
    </ul></div>''',
        "speak": "When the review is approved, the pull request is merged into main. For now, only mentors approve and merge pull requests. As students get comfortable with git hub, the team will give merge rights to students one at a time, so this section is also what you'll do once you have them.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Squash and Merge</h2><ul>
      <li><span class="num">1</span><span>For now, <b>only mentors</b> approve and merge; students get merge rights one at a time later</span></li>
      <li><span class="num">2</span><span><b>Squash and merge</b> turns all your branch&rsquo;s commits into <b>one</b> commit on <code>main</code></span></li>
      <li><span class="num">3</span><span>Merge methods: <b>Create a merge commit</b>, <b>Squash and merge</b>, <b>Rebase and merge</b></span></li>
      <li><span class="num">4</span><span>Confirm, then use <b>Delete branch</b></span></li>
      <li><span class="num">5</span><span>After a squash merge, start the next task on a <b>new</b> branch</span></li>
    </ul></div>''',
        "speak": "The team merges with Squash and merge. It combines all the commits on your branch into one commit on main. Your branch may have had commits like start roster, fix typo, and alphabetize, but main gets a single clean commit that carries the pull request's title.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Squash and Merge</h2><ul>
      <li><span class="num">1</span><span>For now, <b>only mentors</b> approve and merge; students get merge rights one at a time later</span></li>
      <li><span class="num">2</span><span><b>Squash and merge</b> turns all your branch&rsquo;s commits into <b>one</b> commit on <code>main</code></span></li>
      <li><span class="num">3</span><span>Merge methods: <b>Create a merge commit</b>, <b>Squash and merge</b>, <b>Rebase and merge</b></span></li>
      <li><span class="num">4</span><span>Confirm, then use <b>Delete branch</b></span></li>
      <li><span class="num">5</span><span>After a squash merge, start the next task on a <b>new</b> branch</span></li>
    </ul></div>''',
        "speak": "Git hub offers three merge methods in a dropdown: Create a merge commit, Squash and merge, and Rebase and merge. Pick Squash and merge, edit the commit message if prompted, and click Confirm squash and merge. Afterward, use the Delete branch button.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Squash and Merge</h2><ul>
      <li><span class="num">1</span><span>For now, <b>only mentors</b> approve and merge; students get merge rights one at a time later</span></li>
      <li><span class="num">2</span><span><b>Squash and merge</b> turns all your branch&rsquo;s commits into <b>one</b> commit on <code>main</code></span></li>
      <li><span class="num">3</span><span>Merge methods: <b>Create a merge commit</b>, <b>Squash and merge</b>, <b>Rebase and merge</b></span></li>
      <li><span class="num">4</span><span>Confirm, then use <b>Delete branch</b></span></li>
      <li><span class="num">5</span><span>After a squash merge, start the next task on a <b>new</b> branch</span></li>
    </ul></div>''',
        "speak": "The work is safely in main, and a tidy branch list is easier to read. One cost of squashing is that main no longer has your individual commits, though they stay visible on the closed pull request. Also, your old branch is finished, so start the next task on a new branch. Reusing a squash merged branch can make git hub list the old commits again and cause repeated conflicts.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">After the Merge: Clean Up</div>
    <pre class="code"><code>git switch main
git pull</code></pre>
    <pre class="code"><code>Switched to branch 'main'
Your branch is up to date with 'origin/main'.
From https://github.com/Shockwave4546/git-learning
   09ed182..f98ce16  main       -&gt; origin/main
Updating 09ed182..f98ce16
Fast-forward
 README.md           | 2 ++
 practice/maya.txt   | 1 +
 practice/roster.txt | 1 +
 3 files changed, 4 insertions(+)
 create mode 100644 practice/maya.txt</code></pre>''',
        "speak": "Back on your laptop, return to main, and download the merged result with git switch main and git pull. Git fast forwards main to include the squashed commit, and lists the files it changed.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">One Commit for the Whole PR</div>
    <pre class="code"><code>f98ce16 Add Maya to the practice roster (#1)
ba3c195 Add a rules line
09ed182 Set up git-learning</code></pre>''',
        "speak": "Now git log with oneline on main shows your whole pull request as one commit, with the P R number at the end.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Deleting the Old Branch</div>
    <pre class="code"><code>git branch -d add-maya-to-roster</code></pre>
    <pre class="code"><code>error: the branch 'add-maya-to-roster' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D add-maya-to-roster'</code></pre>''',
        "speak": "To delete your local branch, Git's safe delete, dash lowercase d, compares it with main. After a squash merge your original commits are not part of main. Depending on what Git has already heard from git hub, dash d either refuses or deletes with a warning. The refusal says the branch is not fully merged. Both messages are expected after a squash merge.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Force Delete After a Merge</div>
    <pre class="code"><code>git branch -D add-maya-to-roster</code></pre>
    <pre class="code"><code>Deleted branch add-maya-to-roster (was 88e650e).</code></pre>''',
        "speak": "Once your pull request on git hub shows Merged, the work is safe in main, so the capital D, force delete, is fine. Never use capital D on a branch whose pull request is still open or unmerged. It throws away commits that exist nowhere else.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Trying to push straight to <code>main</code> (<code>GH006</code>)</span></li>
      <li><span class="num">2</span><span>Branching from an old <code>main</code></span></li>
      <li><span class="num">3</span><span>Opening a new PR to respond to review</span></li>
      <li><span class="num">4</span><span>Reusing a branch after its PR was squash-merged</span></li>
      <li><span class="num">5</span><span>Using <code>git branch -D</code> on an unmerged branch</span></li>
      <li><span class="num">6</span><span>Force-pushing a shared branch</span></li>
      <li><span class="num">7</span><span>Giant pull requests</span></li>
    </ul></div>''',
        "speak": "Common pitfalls. Pushing straight to main: it's protected, so the push is rejected. Work on a branch and open a pull request. Branching from an old main: run git switch main and git pull before you create your branch. Opening a new pull request to respond to review: push more commits to the same branch instead. Reusing a branch after its P R was squash merged: start a new branch.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Trying to push straight to <code>main</code> (<code>GH006</code>)</span></li>
      <li><span class="num">2</span><span>Branching from an old <code>main</code></span></li>
      <li><span class="num">3</span><span>Opening a new PR to respond to review</span></li>
      <li><span class="num">4</span><span>Reusing a branch after its PR was squash-merged</span></li>
      <li><span class="num">5</span><span>Using <code>git branch -D</code> on an unmerged branch</span></li>
      <li><span class="num">6</span><span>Force-pushing a shared branch</span></li>
      <li><span class="num">7</span><span>Giant pull requests</span></li>
    </ul></div>''',
        "speak": "Using capital D on a branch that is not merged: it permanently drops commits that are nowhere else, so check the P R says Merged first. Force pushing a shared branch: git push dash dash force overwrites history that other people may have built on, so never do it on main, or on a branch someone else is using. And giant pull requests: one task per branch, one idea per P R.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Accept your mentor&rsquo;s invitation, then clone <code>git-learning</code></span></li>
      <li><span class="num">2</span><span>Branch, commit, push, pull request, review, Squash and merge; <code>main</code> is protected; mentors merge for now</span></li>
      <li><span class="num">3</span><span>Reviewers Comment, Approve, or Request changes</span></li>
      <li><span class="num">4</span><span>Respond by pushing to the same branch; keep PRs small and kind</span></li>
      <li><span class="num">5</span><span>After a squash merge: <code>git switch main</code>, <code>git pull</code>, delete the branch with <code>-D</code></span></li>
    </ul></div>''',
        "speak": "Key takeaways. Join the team by accepting your mentor's git hub invitation, then clone the team's git learning repo from the link your mentor sends. The team's path is branch, commit, push, pull request, review, and Squash and merge.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Accept your mentor&rsquo;s invitation, then clone <code>git-learning</code></span></li>
      <li><span class="num">2</span><span>Branch, commit, push, pull request, review, Squash and merge; <code>main</code> is protected; mentors merge for now</span></li>
      <li><span class="num">3</span><span>Reviewers Comment, Approve, or Request changes</span></li>
      <li><span class="num">4</span><span>Respond by pushing to the same branch; keep PRs small and kind</span></li>
      <li><span class="num">5</span><span>After a squash merge: <code>git switch main</code>, <code>git pull</code>, delete the branch with <code>-D</code></span></li>
    </ul></div>''',
        "speak": "Main is protected and can't be pushed to directly, and for now, a mentor approves and merges every pull request. Reviewers Comment, Approve, or Request changes. Respond to review by pushing more commits to the same branch, and keep pull requests small, kind, and clear about why. And after a squash merge, switch to main, pull, and delete the finished branch with capital D, because the safe lowercase d refuses or warns.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Accept the invitation and clone <code>git-learning</code></span></li>
      <li><span class="num">2</span><span>Branch, change, commit, and <code>git push -u</code></span></li>
      <li><span class="num">3</span><span>Open a pull request and read your own <b>Files changed</b></span></li>
      <li><span class="num">4</span><span>After the merge: <code>git switch main</code>, <code>git pull</code>, <code>git branch -D</code></span></li>
    </ul></div>''',
        "speak": "The lesson page ends with an eight step Try It Yourself checklist, using the real git learning repo. Accept the invitation, clone the repo, and make the practice change on a branch. Push it, and open a pull request.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Accept the invitation and clone <code>git-learning</code></span></li>
      <li><span class="num">2</span><span>Branch, change, commit, and <code>git push -u</code></span></li>
      <li><span class="num">3</span><span>Open a pull request and read your own <b>Files changed</b></span></li>
      <li><span class="num">4</span><span>After the merge: <code>git switch main</code>, <code>git pull</code>, <code>git branch -D</code></span></li>
    </ul></div>''',
        "speak": "Read your own diff the way a reviewer would, wait for your mentor's review, and fix anything they request on the same branch. After it's merged, clean up with git switch main, git pull, and git branch capital D. Each step tells you what you should see. Try it with your mentor.",
    },
]
