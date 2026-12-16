# Git: a short introduction for beginners

Git is a **version control system**. It saves snapshots of your project over
time, so you can see what changed, undo mistakes, and work together with other
people without overwriting each other's files.

Think of Git as a time machine for your project folder. Every saved snapshot
is called a **commit**.

> **Git and GitHub are not the same thing.** Git is the program that runs on
> your computer. GitHub (or GitLab, Bitbucket, ...) is a website that stores a
> copy of your Git repository online.

## Why use Git?

- **Undo mistakes:** go back to a version that worked before.
- **History:** see what changed, when, and why.
- **Experiment safely:** try a new idea on a branch without breaking `main`.
- **Collaboration:** several people can work on the same project and merge
  their changes.
- **Backup:** push your repository to GitHub or another remote server.

## How Git works

Git has three main places on your computer, plus an optional remote copy:

| Place | What it holds | How changes get there |
|---|---|---|
| Working directory | the files you edit | you change files as usual |
| Staging area | changes selected for the next commit | `git add` |
| Local repository | the saved history of commits | `git commit` |
| Remote repository | a copy on GitHub/GitLab | `git push` / `git pull` |

The basic cycle looks like this:

```
edit files → git add → git commit → git push
             (stage)   (save snapshot)   (upload)
```

## Install Git

Check whether Git is already installed:

```bash
git --version
```

If the command is not found, install Git from
[git-scm.com](https://git-scm.com/downloads) or with your system's package
manager.

## Set up Git once

Before your first commit, tell Git your name and email. They will be written
into every commit you create.

```bash
git config --global user.name "John Doe"
git config --global user.email "johndoe@example.com"
git config --global init.defaultBranch main
```

- `--global` applies the setting to all repositories on your computer. Omit
  it to set a value only for the current repository.
- Use the same email you use on GitHub if you want your commits linked to your
  GitHub account.
- `init.defaultBranch main` makes `main` the name of new repositories. Older
  Git versions used `master` by default.

Check your settings:

```bash
git config --list
```

## Create or get a repository

A **repository** (or *repo*) is a project tracked by Git. It is a normal
folder with a hidden `.git` folder inside, where Git stores the history.

Start tracking a new project:

```bash
cd my-project
git init
```

Or download an existing repository from GitHub:

```bash
git clone https://github.com/user/project.git
cd project
```

`git clone` creates the folder, downloads the history, and sets up the remote
address for you.

## The basic workflow

These commands are the heart of everyday Git use:

```bash
git status                       # what changed?
git diff                         # show changed lines
git add file.py                  # stage a file
git commit -m "Add login form"   # save a snapshot
git log --oneline                # show recent commits
```

Let's go through them one by one.

### 1. Check the status

```bash
git status
```

`git status` shows which branch you are on, which files were changed, and
which changes are already staged. Run it often.

### 2. Review your changes

```bash
git diff
```

`git diff` shows the exact lines you changed but have not staged yet.
`git diff --staged` shows what is already staged for the next commit.

### 3. Stage the changes you want to commit

```bash
git add file.py
```

The staging area lets you choose exactly what goes into the next commit. For
example, you can stage one file and leave another for later.

To stage all changed files in the current folder and its subfolders:

```bash
git add .
```

Look at `git status` first so you do not accidentally stage files that should
not be committed.

### 4. Create a commit

```bash
git commit -m "Add login form"
```

A commit saves the staged changes as one snapshot. The message after `-m`
describes the change. Use a short, clear message:

- Good: `Fix tax rounding in invoice total`
- Less helpful: `changes`, `update`, `fix stuff`

A commit is local: it does not upload anything to GitHub yet.

### 5. Look at the history

```bash
git log --oneline
```

This lists commits, newest first, with a short hash (ID) and the message. You
can use that hash to refer to a specific commit later.

## Do not commit everything: use `.gitignore`

Some files should stay out of Git: passwords and API keys, virtual
environments, caches, temporary logs, and often large data files.

Create a file called `.gitignore` in the root of your repository and list
patterns to ignore:

```gitignore
# Python
__pycache__/
*.pyc
.venv/

# Secrets and local files
.env
*.log
```

Then commit `.gitignore` itself, because your teammates need the same rules.

> **Note:** `.gitignore` only affects files that are not tracked yet. If you
> already committed a file by mistake, remove it from tracking before ignoring
> it: `git rm --cached secret.env`.

## Branches: work on a new idea safely

A **branch** is an independent line of development. The main branch is usually
called `main`. You can create a branch, experiment on it, and merge it back
when it works.

```bash
git branch                      # list branches
git switch -c feature/login     # create and switch to a new branch
git switch main                 # go back to main
git merge feature/login         # merge the branch into main
git branch -d feature/login     # delete the branch after merging
```

A typical small feature looks like this:

```bash
git switch -c fix-invoice
# edit files
git add .
git commit -m "Fix invoice rounding"
git switch main
git merge fix-invoice
```

If two branches changed the same lines, Git may report a **merge conflict**.
It marks the conflicting lines in the file; edit the file to the result you
want, then stage it with `git add` and finish with `git commit`.

## Working with GitHub (remote repositories)

A **remote** is a named address of a repository stored somewhere else, usually
called `origin`.

Clone an existing project:

```bash
git clone https://github.com/user/project.git
```

Or connect a local repository to a new empty GitHub repository and upload it
for the first time:

```bash
git remote add origin https://github.com/user/project.git
git push -u origin main
```

If your branch is still called `master`, rename it once with
`git branch -M main` before pushing.

After the first push, `-u` remembers the connection, so you can simply run:

```bash
git push        # upload your local commits
git pull        # download and merge new commits from the remote
```

A typical day working with other people:

```bash
git pull
# edit files
git add .
git commit -m "Add stock summary"
git push
```

`git pull` is really `git fetch` (download) followed by `git merge` (merge
into your branch). If you work with others, pull before you start editing and
push your commits regularly.

GitHub may ask you to sign in the first time you push. Use a personal access
token or an SSH key as described on GitHub; a normal account password is not
accepted for Git operations.

## Undo common beginner mistakes

| What happened | Command | Warning |
|---|---|---|
| I want to discard changes in a file | `git restore file.py` | This permanently throws away uncommitted changes |
| I staged a file by mistake | `git restore --staged file.py` | The file stays changed, only unstaged |
| My last commit message is wrong | `git commit --amend -m "New message"` | Only amend commits that have not been pushed |
| I want to undo the last commit but keep the changes | `git reset --soft HEAD~1` | Rewrites history; avoid on shared branches |

Two things that save beginners:

- If you committed something bad, your work is usually still in the history.
  Take a breath and inspect it with `git log` and `git status` instead of
  deleting the `.git` folder.
- Never commit passwords, tokens, or `.env` files. If you commit a secret by
  mistake, change/revoke it immediately; removing it from Git history is not
  enough because it may already have been copied.

## Good habits

- Commit small, focused changes with clear messages.
- Run `git status` and `git diff` before every commit.
- Pull before starting work on a shared branch.
- Use a new branch for larger changes or experiments.
- Commit often locally; push regularly as a backup.
- Read the error message Git prints. Git rarely deletes committed work, and it
  usually tells you exactly which command can fix the situation.

## Quick command reference

| Task | Command |
|---|---|
| Check Git version | `git --version` |
| Start a new repository | `git init` |
| Download an existing repository | `git clone URL` |
| Show status | `git status` |
| Show unstaged changes | `git diff` |
| Stage a file | `git add file.py` |
| Stage all changes | `git add .` |
| Save a snapshot | `git commit -m "Message"` |
| Show history | `git log --oneline` |
| List branches | `git branch` |
| Create and switch branch | `git switch -c branch-name` |
| Switch branch | `git switch branch-name` |
| Merge a branch | `git merge branch-name` |
| Add a remote | `git remote add origin URL` |
| Upload commits | `git push` |
| Download and merge commits | `git pull` |
| Discard changes in a file | `git restore file.py` |
| Unstage a file | `git restore --staged file.py` |
