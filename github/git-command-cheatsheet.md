# 🐙 Git Command Cheatsheet

A practical daily reference guide for using Git during software engineering projects.

This cheatsheet is designed for everyday development work including checking project status, staging files, committing changes, connecting to GitHub, pushing updates, pulling changes, working with branches, and troubleshooting common Git situations.

---

# 📋 What Is Git?

Git is a version control system that tracks changes in your project files over time.

It helps you:

- Track what changed
- Save project milestones
- Revert mistakes
- Work on branches
- Collaborate with others
- Push code to GitHub

Git runs locally on your computer.

GitHub is the website where your Git repository can be stored online.

---

# 🧭 Daily Git Workflow

This is the most common workflow for personal projects.

git status

git add .

git commit -m "Meaningful commit message"

git push

## What This Means

| Command | Purpose |
|---------|---------|
| git status | Shows what changed |
| git add . | Stages all changes |
| git commit -m "message" | Saves a snapshot locally |
| git push | Uploads commits to GitHub |

---

# 📍 Check Current Folder

pwd

Shows your current directory.

Example:

/Users/vincent/Documents/PyCharmProjects/academy-awards-poster-automation-engine

Use this when you want to confirm you are working inside the correct project folder.

---

# 📂 List Files

ls

Lists files and folders in the current directory.

More detailed version:

ls -la

Shows hidden files too, including:

- .git
- .venv
- .gitignore
- .DS_Store

Use this when checking whether a folder is a Git repository or whether hidden files exist.

---

# 🔎 Check Git Status

git status

Shows:

- Current branch
- Files changed
- Files staged
- Files not staged
- Untracked files
- Whether your branch is ahead or behind GitHub

## Example Output

On branch main

Changes not staged for commit:

modified: README.md

Untracked files:

new_file.py

## When To Use

Use this constantly.

This should be the first command you run before committing anything.

---

# ➕ Stage Files

## Stage All Files

git add .

Stages all modified, deleted, and new files.

Use this when you want Git to include everything in your next commit.

## Stage One Specific File

git add README.md

Stages only the README file.

Example:

git add src/main.py

Use this when you only want to commit one file.

## Stage One Folder

git add docs/

Stages everything inside the docs folder.

Example:

git add src/

---

# 📦 Commit Changes

git commit -m "Update project README"

Creates a local snapshot of the staged changes.

## Good Commit Messages

git commit -m "Add project architecture documentation"

git commit -m "Update README with installation instructions"

git commit -m "Fix API authentication error"

git commit -m "Implement dashboard filtering"

git commit -m "Refactor reporting workflow"

## Avoid

git commit -m "stuff"

git commit -m "changes"

git commit -m "final"

git commit -m "updates"

---

# 🚀 Push Changes to GitHub

git push

Uploads local commits to GitHub.

If this is the first push for a new branch:

git push -u origin main

or for a feature branch:

git push -u origin feature/new-feature

---

# ⬇️ Pull Latest Changes

git pull

Downloads the latest changes from GitHub into your local project.

Use this before starting work if changes may have been made from another computer or directly on GitHub.

---

# 🌐 View Remote Repository

git remote -v

Shows which GitHub repository your local project is connected to.

## Example

origin  https://github.com/vcast525/academy-awards-poster-automation-engine.git (fetch)

origin  https://github.com/vcast525/academy-awards-poster-automation-engine.git (push)

Use this when verifying that your local project is connected to the correct GitHub repo.

---

# 🔗 Add Remote Repository

git remote add origin https://github.com/username/repository-name.git

Example:

git remote add origin https://github.com/vcast525/project-management-portal.git

Use this when connecting a local project to a new GitHub repository.

---

# ✏️ Change Remote Repository

git remote set-url origin https://github.com/username/new-repository-name.git

Example:

git remote set-url origin https://github.com/vcast525/academy-awards-poster-automation-engine.git

Use this if the project is connected to the wrong GitHub repository.

---

# 🧱 Initialize a Git Repository

git init

Turns the current folder into a Git repository.

This creates a hidden .git folder.

Use this only once per project.

---

# 🧹 Remove Git Tracking From a Folder

rm -rf .git

Removes Git history and disconnects the folder from its current Git repository.

Use carefully.

This does not delete your project files.

This only removes the hidden Git tracking folder.

## When This Is Useful

Use this when:

- A folder is accidentally connected to the wrong GitHub repo
- You copied a project and it still points to the old repository
- Git status shows unrelated deleted files from another project

---

# 🌿 Branch Commands

## View Branches

git branch

Shows local branches.

The current branch has an asterisk:

* main

## Create and Switch to a New Branch

git checkout -b feature/new-feature

Example:

git checkout -b feature/add-dashboard-filters

Use this when working on a new feature.

## Switch Branches

git checkout main

Switches back to the main branch.

Example:

git checkout feature/add-dashboard-filters

## Rename Current Branch to Main

git branch -M main

Commonly used after initializing a new repository.

## Delete Local Branch

git branch -d feature/new-feature

Use after the branch has been merged.

Force delete:

git branch -D feature/new-feature

Only use force delete when you are sure.

---

# 📜 View Commit History

git log

Shows detailed commit history.

Compact version:

git log --oneline

Example:

a1b2c3d Update README documentation

f4e5g6h Add project architecture

---

# 👀 View File Differences

git diff

Shows unstaged changes.

Use this before staging if you want to review what changed.

## View Staged Differences

git diff --staged

Shows changes already staged for commit.

---

# ↩️ Undo Commands

## Unstage a File

git restore --staged README.md

Removes a file from staging but keeps the actual file changes.

## Discard Local Changes to a File

git restore README.md

Warning: this removes local changes to that file.

Use only when you are sure.

## Restore Deleted File

git restore path/to/file

Example:

git restore README.md

---

# 🧪 Common Git Situations

## Situation: I Changed README Only

git status

git add README.md

git commit -m "Update README documentation"

git push

## Situation: I Created a New Project

git init

git add .

git commit -m "Initial project release"

git branch -M main

git remote add origin https://github.com/username/repository-name.git

git push -u origin main

## Situation: I Need to Confirm the Repo Is Correct

git remote -v

Make sure the URL matches the project you are working on.

## Situation: Git Shows Files From the Wrong Project

Stop.

Do not commit.

Run:

pwd

git remote -v

git status

If the remote is wrong:

rm -rf .git

git init

Then reconnect to the correct repository.

## Situation: I Edited README Directly on GitHub

Before working locally again, run:

git pull

This brings the GitHub changes into your local project.

---

# 🧼 Clean Daily Workflow

Use this whenever you sit down to work.

pwd

git status

git pull

Then work on the project.

Before finishing:

git status

git add .

git commit -m "Meaningful commit message"

git push

---

# 🏁 End-of-Day Checklist

- Run the application
- Confirm changes work
- Check git status
- Stage files
- Commit changes
- Push to GitHub
- Open GitHub repository
- Confirm README/screenshots/files display correctly

---

# 🧠 Personal Rule

Before every commit, ask:

Do I understand what I am about to commit?

If the answer is no, run:

git status

and review the files first.

---

# ⭐ Most Used Commands

pwd

ls -la

git status

git add .

git commit -m "message"

git push

git pull

git remote -v

git log --oneline

---

Last Updated: July 2026