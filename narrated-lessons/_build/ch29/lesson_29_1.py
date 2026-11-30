BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 29 &middot; Git &amp; GitHub Basics</div>
      <h1>Why Version Control?</h1>
      <p class="scr-sub">Save your work in a safe history, and try ideas without breaking what works.</p>
    </div>''',
        "speak": "This is chapter twenty-nine, Git and git hub basics. This chapter is about the tool every programming team leans on: Git. By the end, you'll be able to save your work in a safe history, try ideas without risking the robot code that works, and get your changes reviewed and into the team's code. This first lesson is all concepts, so you know why the commands in the next three lessons look the way they do.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Problem Git Solves</h2><ul>
      <li><span class="num">1</span><span>Week five: the robot drove fine Tuesday, pulls left on Thursday</span></li>
      <li><span class="num">2</span><span>Who changed <code>DriveMotor.java</code>, when, and what was it before?</span></li>
      <li><span class="num">3</span><span>Without version control: <code>Robot_final_v2_REAL.java</code>, flash drives, pasted code</span></li>
    </ul></div>''',
        "speak": "Picture build season, week five. The robot drove fine on Tuesday. On Thursday it pulls to the left, and nobody can say why. Somebody changed a number in Drive Motor dot java, but who, when, and what was it before?",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Problem Git Solves</h2><ul>
      <li><span class="num">1</span><span>Week five: the robot drove fine Tuesday, pulls left on Thursday</span></li>
      <li><span class="num">2</span><span>Who changed <code>DriveMotor.java</code>, when, and what was it before?</span></li>
      <li><span class="num">3</span><span>Without version control: <code>Robot_final_v2_REAL.java</code>, flash drives, pasted code</span></li>
    </ul></div>''',
        "speak": "Without version control, teams invent their own systems, like Robot final, Robot final version two, Robot final version two REAL, copies on a flash drive, or a group chat full of pasted code. That works until two people edit the same file at the same time, or someone copies an old version over a new one by accident.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Version Control Gives a Team</h2><ul>
      <li><span class="num">1</span><span><b>History</b> &mdash; go back to the version that worked</span></li>
      <li><span class="num">2</span><span><b>A safety net</b> &mdash; try a risky idea without breaking working code</span></li>
      <li><span class="num">3</span><span><b>Collaboration</b> &mdash; several people work at once, and changes get combined</span></li>
      <li><span class="num">4</span><span><b>Accountability</b> &mdash; see who changed which line, and why</span></li>
    </ul></div>''',
        "speak": "Version control is a system that records changes to a set of files over time, so you can recall specific versions later. It gives a team four things. History: go back to the version that worked. A safety net: try a risky idea on the side. Collaboration: several people work on the same project at once, and their changes get combined. And accountability: you can see who changed which line, and read the message explaining why.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Git Is (and What GitHub Is)</h2><ul>
      <li><span class="num">1</span><span><b>Git</b> is a free program on your laptop that tracks a project&rsquo;s history</span></li>
      <li><span class="num">2</span><span>Distributed: every copy holds the <b>full history</b>, not just the latest files</span></li>
      <li><span class="num">3</span><span><b>GitHub</b> is a website that hosts shared copies and adds pull requests, reviews, issues</span></li>
      <li><span class="num">4</span><span>Git is the tool; GitHub is one place to host the shared copy</span></li>
    </ul></div>''',
        "speak": "Git is a free program on your laptop that tracks a project's history. It was created by Linus Torvalds, who also created and maintains the Linux kernel. Git is distributed, which means every person's copy contains the full history, not just the latest files.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">What Git Is (and What GitHub Is)</h2><ul>
      <li><span class="num">1</span><span><b>Git</b> is a free program on your laptop that tracks a project&rsquo;s history</span></li>
      <li><span class="num">2</span><span>Distributed: every copy holds the <b>full history</b>, not just the latest files</span></li>
      <li><span class="num">3</span><span><b>GitHub</b> is a website that hosts shared copies and adds pull requests, reviews, issues</span></li>
      <li><span class="num">4</span><span>Git is the tool; GitHub is one place to host the shared copy</span></li>
    </ul></div>''',
        "speak": "If the central copy were lost, any teammate's copy could rebuild it. Git hub is a website that stores copies of Git projects and adds tools for working together, like pull requests and reviews. They are not the same thing. Git is the tool, and git hub is one place to host the shared copy.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Terminal and VS Code</h2><ul>
      <li><span class="num">1</span><span>You use Git by typing commands in a terminal</span></li>
      <li><span class="num">2</span><span>VS Code has a <b>Source Control</b> panel: Ctrl+Shift+G, or the branching icon</span></li>
      <li><span class="num">3</span><span>Each lesson shows where an action lives in that panel</span></li>
    </ul></div>''',
        "speak": "You use Git by typing commands in a terminal, and this chapter teaches the commands. V S code also has a Source Control panel, which you open with control shift G, or the branching icon in the left bar. It does many of the same things with buttons, and each lesson points out where an action lives once you know the command.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Repository</h2><ul>
      <li><span class="num">1</span><span>A <b>repository</b> (repo) is a project folder together with its entire history</span></li>
      <li><span class="num">2</span><span>The hidden <code>.git</code> folder holds the history &mdash; never edit it by hand</span></li>
      <li><span class="num">3</span><span>You get one with <code>git init</code>, or by cloning an existing one</span></li>
    </ul></div>''',
        "speak": "A repository, or repo, is a project folder together with its entire history. Inside the folder is a hidden folder named dot git, where Git keeps the history. You never edit it by hand. A folder becomes a repository when you run git init in it, or when you clone, meaning copy, an existing repository from somewhere else. Lesson twenty-nine point two does the cloning.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Commit</h2><ul>
      <li><span class="num">1</span><span>A <b>commit</b> is a saved snapshot of the whole project, like a save point in a game</span></li>
      <li><span class="num">2</span><span>It records the state of every tracked file, who and when, and a short message</span></li>
      <li><span class="num">3</span><span>It also records its <b>parent</b>, the commit that came directly before it</span></li>
    </ul></div>''',
        "speak": "A commit is a saved snapshot of the whole project at one moment. Think of it as a save point in a video game. Each commit records the state of every tracked file, who made it and when, a short message saying what changed and why, and which commit came directly before it, its parent.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Commits Form a Chain</div>
    <pre class="code"><code>8d45ea8 Slow intake roller to stop jams
f76aeac Speed up intake roller
c3fd909 Add Intake with roller speed</code></pre>''',
        "speak": "Each commit gets a long hash I D, usually shown as its first seven characters. Because every commit points to its parent, the commits form a chain, and that chain is the project's history. Here are three commits for an intake roller. Git is built to add data, not erase it. Once something is committed it is very hard to lose, which is exactly why you can experiment freely. Changes you have not committed are not protected, though, so commit often.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three States, Three Places</h2><ul>
      <li><span class="num">1</span><span><b>Modified</b> &mdash; changed, but not yet staged</span></li>
      <li><span class="num">2</span><span><b>Staged</b> &mdash; marked to go into the next commit</span></li>
      <li><span class="num">3</span><span><b>Committed</b> &mdash; safely stored in the history</span></li>
      <li><span class="num">4</span><span>Working tree = your files; staging area (the <i>index</i>) = next commit; repository = the <code>.git</code> folder</span></li>
    </ul></div>''',
        "speak": "This is the idea that makes Git's commands make sense. Your files can be in three states. Modified means you changed the file, but haven't told Git to include the change. Staged means you marked the current version to go into the next commit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Three States, Three Places</h2><ul>
      <li><span class="num">1</span><span><b>Modified</b> &mdash; changed, but not yet staged</span></li>
      <li><span class="num">2</span><span><b>Staged</b> &mdash; marked to go into the next commit</span></li>
      <li><span class="num">3</span><span><b>Committed</b> &mdash; safely stored in the history</span></li>
      <li><span class="num">4</span><span>Working tree = your files; staging area (the <i>index</i>) = next commit; repository = the <code>.git</code> folder</span></li>
    </ul></div>''',
        "speak": "Committed means the change is safely stored in the history. These match three places. The working tree is the actual files in your folder. The staging area, which Git technically calls the index, is a list of what will go into your next commit. And the repository, the dot git folder, holds all the commits.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Working Tree, Staging Area, Repository</div>
    <pre class="code"><code> working tree          staging area          repository
 (your files)          (next commit)         (saved history)

   edit files
        |  ---- git add ----&gt;  |
                               |  ---- git commit ----&gt;  |</code></pre>''',
        "speak": "Here is the flow. You edit files in the working tree. Git add moves changes into the staging area. Git commit moves them from the staging area into the repository. Why have a staging area at all? It lets you build a commit deliberately. If you fixed a bug in Intake dot java, and also started an unfinished experiment in Shooter dot java, you can stage only the intake fix and commit it alone. Each commit then holds one clean idea.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Asking Git Where Things Stand</div>
    <pre class="code"><code>On branch main
Changes not staged for commit:
  (use "git add &lt;file&gt;..." to update what will be committed)
  (use "git restore &lt;file&gt;..." to discard changes in working directory)
	modified:   Intake.java

no changes added to commit (use "git add" and/or "git commit -a")</code></pre>''',
        "speak": "You can always ask Git where things stand with git status. After editing a tracked file and before staging it, it says changes not staged for commit, and lists the file as modified. After git add, the same file appears under changes to be committed. After git commit, git status reports nothing to commit, working tree clean, because the working tree matches the last commit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">One Detail That Trips People Up</h2><ul>
      <li><span class="num">1</span><span><code>git add</code> stages the file <b>as it is at that moment</b></span></li>
      <li><span class="num">2</span><span>Edit again after <code>git add</code>, and the new edit is <i>not</i> staged</span></li>
      <li><span class="num">3</span><span>Run <code>git add</code> again to include it</span></li>
    </ul></div>''',
        "speak": "One detail trips up almost everyone. Git add stages the file exactly as it is at that moment. If you edit the file again after git add, the new edit is not staged. Run git add again to stage it.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">The Basic Cycle</h2><ul>
      <li><span class="num">1</span><span><b>Modify</b> files in your working tree</span></li>
      <li><span class="num">2</span><span><b>Stage</b> the changes you want (<code>git add</code>)</span></li>
      <li><span class="num">3</span><span><b>Commit</b> them with a message (<code>git commit -m "..."</code>)</span></li>
    </ul></div>''',
        "speak": "Day to day, working in Git is one small loop. Modify files in your working tree. Stage the changes you want in the next commit, with git add. Commit them with a message, using git commit, dash m. Then repeat. Lessons twenty-nine point two and twenty-nine point three practice this loop on your own repository, and twenty-nine point four shows how it fits into teamwork.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Thinking Git and GitHub are the same thing</span></li>
      <li><span class="num">2</span><span>Expecting a saved file to be a committed file</span></li>
      <li><span class="num">3</span><span>Editing after <code>git add</code> and assuming the edit is staged</span></li>
      <li><span class="num">4</span><span>Waiting too long between commits</span></li>
    </ul></div>''',
        "speak": "Some common pitfalls. First, thinking Git and git hub are the same thing. Git tracks history on your laptop, and you can use it with no git hub at all. Second, expecting a saved file to be a committed file. Saving in your editor only changes the working tree.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Thinking Git and GitHub are the same thing</span></li>
      <li><span class="num">2</span><span>Expecting a saved file to be a committed file</span></li>
      <li><span class="num">3</span><span>Editing after <code>git add</code> and assuming the edit is staged</span></li>
      <li><span class="num">4</span><span>Waiting too long between commits</span></li>
    </ul></div>''',
        "speak": "Nothing is in the history until you stage it and commit it. Third, editing a file after git add and assuming the new edit is staged. Stage again. And fourth, waiting too long between commits. One giant commit at the end of the day is hard to understand and hard to undo, so commit when one small, working idea is done.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Version control gives history, a safety net, collaboration, and accountability</span></li>
      <li><span class="num">2</span><span>Git is the tool; GitHub hosts shared copies</span></li>
      <li><span class="num">3</span><span>A repository is a folder plus its full history; a commit is a snapshot with a parent</span></li>
      <li><span class="num">4</span><span>Working tree, then staging area, then repository; <code>git status</code> shows the state</span></li>
      <li><span class="num">5</span><span>The staging area lets you choose exactly what each commit holds</span></li>
    </ul></div>''',
        "speak": "To wrap up. Version control gives a team history, a safety net, collaboration, and accountability. Git is the tool on your laptop, and git hub hosts shared copies. A repository is a project folder plus its full history, and a commit is a saved snapshot with an author, a message, and a link to its parent.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Version control gives history, a safety net, collaboration, and accountability</span></li>
      <li><span class="num">2</span><span>Git is the tool; GitHub hosts shared copies</span></li>
      <li><span class="num">3</span><span>A repository is a folder plus its full history; a commit is a snapshot with a parent</span></li>
      <li><span class="num">4</span><span>Working tree, then staging area, then repository; <code>git status</code> shows the state</span></li>
      <li><span class="num">5</span><span>The staging area lets you choose exactly what each commit holds</span></li>
    </ul></div>''',
        "speak": "Files move from the working tree, to the staging area, to the repository, and git status shows which state each file is in. And the staging area lets you build each commit from exactly the changes you choose.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Make a throwaway <code>git-sandbox</code> folder and run <code>git init</code></span></li>
      <li><span class="num">2</span><span>Add a file, check <code>git status</code>, stage it, commit it, and read <code>git log --oneline</code></span></li>
      <li><span class="num">3</span><span>Watch the same file appear in VS Code&rsquo;s Source Control panel</span></li>
    </ul></div>''',
        "speak": "The lesson page ends with a Try It Yourself checklist. Once Git is installed, make a throwaway folder, run git init, add a file, and walk it through status, add, and commit, checking what you should see at each step. Then open the folder in V S code and watch the same changes appear in the Source Control panel. Try it on your own laptop.",
    },
]
