BEATS = [
    {
        "screen": '''<div class="scr-title">
      <div class="scr-eyebrow">Ch. 29 &middot; Git &amp; GitHub Basics</div>
      <h1>Your First Repo</h1>
      <p class="scr-sub">Set up Git, make a GitHub account, create a repo, clone it, commit, and push.</p>
    </div>''',
        "speak": "In this lesson you set up Git on your own laptop, make a free git hub account, create a personal repository, copy it to your laptop, and make your first commit and push. Everything here happens in your own repository, so nothing you do can hurt the team's code. Make mistakes here on purpose. That is what it's for. Git works the same on Windows eleven, macOS, and Ubuntu Linux, and where the steps differ, the lesson says so.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Install Git</div>
    <pre class="code"><code>git --version</code></pre>''',
        "speak": "First check whether Git is already installed. Open a terminal. On Windows, that's PowerShell or the terminal inside V S code. On a Mac, the Terminal app. On Linux, your terminal. Run git, dash dash version. If you see something like git version two point fifty-three, you're done. Your number may be different.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">If Git Is Missing</h2><ul>
      <li><span class="num">1</span><span><b>Windows:</b> installer from <code>git-scm.com/download/win</code>, defaults are fine; reopen your terminal</span></li>
      <li><span class="num">2</span><span><b>macOS:</b> <code>git-scm.com/download/mac</code>, or say yes when Terminal offers the command line developer tools</span></li>
      <li><span class="num">3</span><span><b>Linux (Ubuntu):</b> <code>sudo apt install git</code></span></li>
    </ul></div>''',
        "speak": "If you get command not found, install Git. On Windows, download the installer from the git S C M dot com download page, and run it. The default choices are fine. Close and reopen your terminal afterward so it can find Git. On a Mac, download from the same site, or just type git version in Terminal, which often offers to install Apple's command line developer tools, and those include Git. Say yes if it asks. On Ubuntu Linux, run sudo apt install git.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Tell Git Who You Are</div>
    <pre class="code"><code>git config --global user.name "Maya Ortiz"
git config --global user.email "maya@example.com"</code></pre>''',
        "speak": "Every commit records its author, so set your name and email once on each laptop. Use your own name, and the email address you'll use for git hub. The global flag means for every repository on this laptop.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">If You Skip It</div>
    <pre class="code"><code>Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.

fatal: unable to auto-detect email address (got 'maya@laptop.(none)')</code></pre>''',
        "speak": "If you skip that step, your first commit stops with this message, author identity unknown. Run the two git config commands, and try the commit again.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Create a GitHub Account</h2><ul>
      <li><span class="num">1</span><span>Go to <code>github.com/signup</code> and create a free personal account (or use <b>Continue with Google</b>)</span></li>
      <li><span class="num">2</span><span>Verify your email address</span></li>
      <li><span class="num">3</span><span>Turn on two-factor authentication when GitHub suggests it</span></li>
      <li><span class="num">4</span><span>Pick a username that is fine for teammates and mentors to see</span></li>
    </ul></div>''',
        "speak": "Next, a git hub account. Go to github dot com slash signup and follow the prompts. The account is free, and you can also use Continue with Google. Git hub asks you to verify your email address, so do it. Turn on two-factor authentication when git hub suggests it. You'll soon have access to the team's code. Your username is visible to your teammates and mentors, so pick one that's fine for them to see.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Create Your Personal Repository</h2><ul>
      <li><span class="num">1</span><span>A <b>remote</b> is a copy of your repository on another computer &mdash; here, GitHub&rsquo;s</span></li>
      <li><span class="num">2</span><span>Click <b>+</b>, then <b>New repository</b>; name it <code>my-first-repo</code></span></li>
      <li><span class="num">3</span><span>Choose <b>Private</b> or <b>Public</b></span></li>
      <li><span class="num">4</span><span>Turn on <b>add a README file</b>, then click <b>Create repository</b></span></li>
    </ul></div>''',
        "speak": "A remote is a copy of your repository that lives on another computer, and here it's git hub's. Signed in, click the plus icon in the top right and choose New repository. Name it my dash first dash repo. Choose private, so only you can see it, or public. Private is fine for practice.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Create Your Personal Repository</h2><ul>
      <li><span class="num">1</span><span>A <b>remote</b> is a copy of your repository on another computer &mdash; here, GitHub&rsquo;s</span></li>
      <li><span class="num">2</span><span>Click <b>+</b>, then <b>New repository</b>; name it <code>my-first-repo</code></span></li>
      <li><span class="num">3</span><span>Choose <b>Private</b> or <b>Public</b></span></li>
      <li><span class="num">4</span><span>Turn on <b>add a README file</b>, then click <b>Create repository</b></span></li>
    </ul></div>''',
        "speak": "Turn on the option to add a README file. A README is the front page of a project, and adding one gives the repository a first commit, so you have something to clone. Then click Create repository. Git hub's page layout changes now and then, so a button may look a little different, but the options are always there.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Clone It to Your Laptop</div>
    <pre class="code"><code>git clone https://github.com/YOUR-USERNAME/my-first-repo.git</code></pre>''',
        "speak": "Cloning copies a repository, with its full history, from git hub to your laptop. On your repository's page, click the green Code button, make sure H T T P S is selected, and copy the address. In your terminal, go to the folder where you keep projects, then run git clone with that address. Git creates a new folder named my first repo.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">What Cloning Prints</div>
    <pre class="code"><code>Cloning into 'my-first-repo'...
remote: Enumerating objects: 3, done.
remote: Counting objects: 100% (3/3), done.
remote: Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
Receiving objects: 100% (3/3), done.</code></pre>''',
        "speak": "Git prints progress lines as it downloads the repository. The exact numbers may differ for you.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Look Around</div>
    <pre class="code"><code>cd my-first-repo
git status
git remote -v</code></pre>
    <pre class="code"><code>On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
origin	https://github.com/YOUR-USERNAME/my-first-repo.git (fetch)
origin	https://github.com/YOUR-USERNAME/my-first-repo.git (push)</code></pre>''',
        "speak": "Move into the folder, and look around, with git status and git remote dash v. Two things to notice. On branch main is the repository's main line of work, and lesson twenty-nine point three is about branches. And origin is the nickname Git gave the git hub copy when you cloned it. Whenever you hear push to origin, it means send to the git hub copy.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Signing In</h2><ul>
      <li><span class="num">1</span><span>Windows: Git opens a sign-in window in your browser &mdash; approve it</span></li>
      <li><span class="num">2</span><span>macOS and Linux: run Git in VS Code&rsquo;s built-in terminal so VS Code handles the browser sign-in</span></li>
      <li><span class="num">3</span><span>GitHub does <b>not</b> accept your account password at a Git prompt</span></li>
      <li><span class="num">4</span><span>Fallback: <b>Git: Clone</b> from the Command Palette, or ask a mentor</span></li>
    </ul></div>''',
        "speak": "If the repository is private, or when you first push, git hub has to know it's you. On Windows, Git opens a sign-in window in your browser, so approve it there. On a Mac or Linux, the easiest route is to run your Git commands in V S code's built-in terminal, and V S code handles the git hub sign-in in your browser.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Signing In</h2><ul>
      <li><span class="num">1</span><span>Windows: Git opens a sign-in window in your browser &mdash; approve it</span></li>
      <li><span class="num">2</span><span>macOS and Linux: run Git in VS Code&rsquo;s built-in terminal so VS Code handles the browser sign-in</span></li>
      <li><span class="num">3</span><span>GitHub does <b>not</b> accept your account password at a Git prompt</span></li>
      <li><span class="num">4</span><span>Fallback: <b>Git: Clone</b> from the Command Palette, or ask a mentor</span></li>
    </ul></div>''',
        "speak": "Git hub does not accept your account password typed into the terminal for Git, so a password prompt that keeps failing means you need a different sign-in route. If the terminal gives you trouble, clone and push from V S code instead. Open the Command Palette, choose Git colon Clone, and it walks you through signing in. And ask a mentor if you get stuck.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Create a File</div>
    <pre class="code"><code># Robot notes

- Drive motors: 4, CAN IDs 1-4</code></pre>''',
        "speak": "Now your first commit. Create a new file in the my first repo folder named robot notes dot M D, with this text. Any editor is fine, V S code included.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Ask Git What It Sees</div>
    <pre class="code"><code>git status</code></pre>
    <pre class="code"><code>On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add &lt;file&gt;..." to include in what will be committed)
	robot-notes.md

nothing added to commit but untracked files present (use "git add" to track)</code></pre>''',
        "speak": "Run the cycle from lesson twenty-nine point one. First, ask Git what it sees with git status. The file is untracked. Git sees it, but it's not part of any commit yet.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Stage and Commit</div>
    <pre class="code"><code>git add robot-notes.md
git commit -m "Add robot notes"</code></pre>
    <pre class="code"><code>[main 78cea18] Add robot notes
 1 file changed, 3 insertions(+)
 create mode 100644 robot-notes.md</code></pre>''',
        "speak": "Stage the file with git add, then commit it with a message. Git prints the new commit's short I D, and tells you one file changed, with three insertions.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Push</div>
    <pre class="code"><code>git push</code></pre>
    <pre class="code"><code>Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Delta compression using up to 8 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 336 bytes | 336.00 KiB/s, done.
Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/YOUR-USERNAME/my-first-repo.git
   9fefaba..78cea18  main -&gt; main</code></pre>''',
        "speak": "The commit exists, but only on your laptop. Send it to git hub with git push. The last line shows the old and new commit on main, going to main on git hub.",
    },
    {
        "screen": '''<div class="scr-h2" style="text-align:center;">Check Your History</div>
    <pre class="code"><code>78cea18 Add robot notes
9fefaba Initial commit</code></pre>''',
        "speak": "Reload your repository's page on git hub. Robot notes dot M D is there, and the commit list shows both commits. Check your history from the terminal with git log dash dash oneline. Running git push again with nothing new says Everything up to date.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where This Lives in VS Code</h2><ul>
      <li><span class="num">1</span><span><b>Source Control</b> icon in the left bar, or Ctrl+Shift+G</span></li>
      <li><span class="num">2</span><span>Changed or new files appear under <b>Changes</b>; click <b>+</b> to stage (<code>git add</code>)</span></li>
      <li><span class="num">3</span><span>Type a message, click <b>Commit</b> (<code>git commit -m</code>)</span></li>
      <li><span class="num">4</span><span><b>Sync Changes</b> sends and receives; the <b>...</b> menu has a plain <b>Push</b></span></li>
    </ul></div>''',
        "speak": "Open the my first repo folder in V S code, and click the Source Control icon in the left bar. A changed or new file appears under Changes. Hover over it and click the plus to stage it, which is git add. Type your message in the box at the top and click Commit.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Where This Lives in VS Code</h2><ul>
      <li><span class="num">1</span><span><b>Source Control</b> icon in the left bar, or Ctrl+Shift+G</span></li>
      <li><span class="num">2</span><span>Changed or new files appear under <b>Changes</b>; click <b>+</b> to stage (<code>git add</code>)</span></li>
      <li><span class="num">3</span><span>Type a message, click <b>Commit</b> (<code>git commit -m</code>)</span></li>
      <li><span class="num">4</span><span><b>Sync Changes</b> sends and receives; the <b>...</b> menu has a plain <b>Push</b></span></li>
    </ul></div>''',
        "speak": "After a commit, the button changes to Sync Changes, which sends your commits to git hub and also brings down new commits. The three dots menu has a plain Push. The terminal and the panel do the same thing, so mix them. Many people use the panel to see what changed and the terminal to be exact.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Committing without staging &mdash; nothing is recorded</span></li>
      <li><span class="num">2</span><span>Forgetting to push &mdash; a commit lives only on your laptop until you do</span></li>
      <li><span class="num">3</span><span>Using <code>git add .</code> without looking at <code>git status</code></span></li>
      <li><span class="num">4</span><span>Typing your GitHub password at a Git prompt</span></li>
      <li><span class="num">5</span><span>Cloning inside another repository</span></li>
    </ul></div>''',
        "speak": "Common pitfalls. Committing without staging: git commit only records what's staged, so if you skip git add, no commit is made. Forgetting to push: a commit lives only on your laptop until you run git push.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Common Pitfalls</h2><ul>
      <li><span class="num">1</span><span>Committing without staging &mdash; nothing is recorded</span></li>
      <li><span class="num">2</span><span>Forgetting to push &mdash; a commit lives only on your laptop until you do</span></li>
      <li><span class="num">3</span><span>Using <code>git add .</code> without looking at <code>git status</code></span></li>
      <li><span class="num">4</span><span>Typing your GitHub password at a Git prompt</span></li>
      <li><span class="num">5</span><span>Cloning inside another repository</span></li>
    </ul></div>''',
        "speak": "Using git add dot without looking: the dot stages everything in the folder, including scratch files, build output, or a file with a password in it, so run git status first and prefer naming the file you mean. Typing your git hub password at a Git prompt: git hub rejects account passwords for Git, so repeated failures aren't a typo. Use the browser sign-in. And cloning inside another repository: run git clone from an ordinary folder like Documents.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Install Git, check <code>git --version</code>, set your name and email once</span></li>
      <li><span class="num">2</span><span>A remote is a copy on another computer; <code>origin</code> is the default nickname</span></li>
      <li><span class="num">3</span><span><code>git clone</code> copies a repository and its history, and sets up <code>origin</code></span></li>
      <li><span class="num">4</span><span>Edit, <code>git add</code>, <code>git commit -m</code>, <code>git push</code></span></li>
      <li><span class="num">5</span><span>VS Code: <b>+</b> to stage, <b>Commit</b>, <b>Sync Changes</b></span></li>
    </ul></div>''',
        "speak": "Key takeaways. Install Git, check it with git version, and set your name and email once with git config global. A remote is a copy of the repository on another computer, and origin is the default nickname for the one you cloned from.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Key Takeaways</h2><ul>
      <li><span class="num">1</span><span>Install Git, check <code>git --version</code>, set your name and email once</span></li>
      <li><span class="num">2</span><span>A remote is a copy on another computer; <code>origin</code> is the default nickname</span></li>
      <li><span class="num">3</span><span><code>git clone</code> copies a repository and its history, and sets up <code>origin</code></span></li>
      <li><span class="num">4</span><span>Edit, <code>git add</code>, <code>git commit -m</code>, <code>git push</code></span></li>
      <li><span class="num">5</span><span>VS Code: <b>+</b> to stage, <b>Commit</b>, <b>Sync Changes</b></span></li>
    </ul></div>''',
        "speak": "Git clone copies a repository and its full history to your laptop and sets up origin. The cycle is edit, git add, git commit, git push, and a commit isn't on git hub until you push. And V S code's Source Control panel does the same steps: plus to stage, the message box and Commit to commit, and Sync Changes to send and receive.",
    },
    {
        "screen": '''<div class="scr-bullets"><h2 class="scr-h2">Try It Yourself</h2><ul>
      <li><span class="num">1</span><span>Install and check Git, set your name and email</span></li>
      <li><span class="num">2</span><span>Create a GitHub account and <code>my-first-repo</code> with a README</span></li>
      <li><span class="num">3</span><span>Clone it, add <code>robot-notes.md</code>, commit, and push</span></li>
      <li><span class="num">4</span><span>Make a second commit from VS Code&rsquo;s Source Control panel</span></li>
    </ul></div>''',
        "speak": "The lesson page has a Try It Yourself checklist with eight steps. Install Git, create your git hub account and repository, clone it, make your first commit and push, and then make a second commit from V S code's Source Control panel. It tells you what you should see at each step. Try it on your own laptop.",
    },
]
