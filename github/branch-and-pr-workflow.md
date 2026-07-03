# 🌿 Git Branch & Pull Request Workflow Guide

A practical reference guide for creating branches, managing feature development, opening Pull Requests, and merging code using professional Git workflows.

Although many of my personal portfolio projects are developed directly on the **main** branch, understanding branching strategies and Pull Requests is an essential software engineering skill used by enterprise development teams.

---

# 📋 What Is a Git Branch?

A branch is an independent line of development within a Git repository.

Instead of making changes directly to the main codebase, developers create separate branches where they can safely build new features, fix bugs, or experiment without affecting production code.

Once the work has been reviewed and tested, the branch is merged back into the main branch.

---

# 🏗 Typical Enterprise Workflow

Most software engineering teams follow a workflow similar to this:

Main Branch

↓

Create Feature Branch

↓

Develop Feature

↓

Test Changes

↓

Commit Changes

↓

Push Branch

↓

Open Pull Request

↓

Code Review

↓

Approve Changes

↓

Merge into Main

↓

Delete Feature Branch

---

# 🌿 View Existing Branches

git branch

Displays all local branches.

Example:

* main

feature/user-authentication

feature/dashboard-redesign

The asterisk (*) identifies the branch you are currently working on.

---

# ➕ Create a New Branch

git checkout -b feature/new-feature

Example:

git checkout -b feature/dashboard-filters

This command does two things:

- Creates a new branch
- Switches you to that branch immediately

---

# 🔄 Switch Between Branches

Switch back to the main branch:

git checkout main

Switch to another feature branch:

git checkout feature/dashboard-filters

Use this when working on multiple features.

---

# 🚀 Develop Your Feature

Once inside your feature branch:

- Write code
- Test the application
- Update documentation
- Review changes
- Fix bugs
- Validate functionality

Continue committing your work as development progresses.

---

# 📦 Commit Your Changes

git status

git add .

git commit -m "Add dashboard filtering"

Commit often.

Small, meaningful commits are easier to understand and review than one large commit containing dozens of unrelated changes.

---

# ☁️ Push Your Branch to GitHub

git push -u origin feature/dashboard-filters

The first push connects your local branch to GitHub.

Future pushes only require:

git push

---

# 🔍 Verify Your Branch

View local branches:

git branch

View remote branches:

git branch -r

View all branches:

git branch -a

---

# 🔀 Open a Pull Request

After pushing your feature branch:

1. Open GitHub
2. Navigate to your repository
3. GitHub will usually display:

Compare & Pull Request

4. Click the button
5. Review your changes
6. Add a meaningful title
7. Write a description of what changed
8. Submit the Pull Request

---

# ✍️ Writing a Good Pull Request

A Pull Request should explain:

## What Changed

Example:

- Added dashboard filtering
- Updated API endpoint
- Improved validation logic

## Why It Changed

Explain the business or technical reason.

Example:

Added filtering to improve usability when viewing large deployment datasets.

## Testing Performed

Include:

- Application tested successfully
- API endpoints verified
- Documentation updated
- Screenshots reviewed

---

# 👀 Code Review

In most enterprise environments, another software engineer reviews your Pull Request.

They may check:

- Code quality
- Naming conventions
- Documentation
- Performance
- Security
- Testing
- Maintainability

After feedback is addressed, the Pull Request is approved.

---

# ✅ Merge into Main

After approval:

Click:

Merge Pull Request

↓

Confirm Merge

Your feature is now part of the main branch.

---

# 🗑 Delete the Feature Branch

Delete the local branch:

git branch -d feature/dashboard-filters

Delete the remote branch:

git push origin --delete feature/dashboard-filters

Deleting merged branches helps keep repositories clean.

---

# 🌱 Common Branch Naming Conventions

Feature

feature/dashboard

feature/user-authentication

feature/reporting-engine

---

Bug Fix

bugfix/login-error

bugfix/report-export

---

Documentation

docs/readme-update

docs/architecture

---

Refactoring

refactor/api-cleanup

refactor/database-layer

---

Hot Fix

hotfix/security-patch

hotfix/login-issue

---

# 🏢 Enterprise Workflow Example

Imagine you're assigned to add a Dashboard Filter feature.

Your workflow would look like this:

git checkout -b feature/dashboard-filters

↓

Develop feature

↓

Test application

↓

git add .

↓

git commit -m "Add dashboard filtering"

↓

git push -u origin feature/dashboard-filters

↓

Open Pull Request

↓

Peer Review

↓

Merge

↓

Delete Branch

---

# 🤔 When Should I Create a Branch?

Create a branch when:

- Building a new feature
- Fixing a bug
- Refactoring code
- Updating documentation
- Testing a new idea
- Working with multiple developers

---

# 🤔 When Can I Commit Directly to Main?

For personal projects, committing directly to the **main** branch is perfectly acceptable when:

- Updating README documentation
- Making small fixes
- Learning Git
- Building portfolio projects independently

For professional software teams, new work is typically completed in feature branches and merged into **main** through Pull Requests after review.

---

# ⭐ Benefits of Branching

- Keeps the main branch stable
- Allows multiple developers to work simultaneously
- Makes code reviews easier
- Reduces deployment risk
- Encourages organized development
- Supports collaborative software engineering

---

# 🏁 Daily Workflow Summary

Create Branch

↓

Develop Feature

↓

Test

↓

Commit

↓

Push

↓

Open Pull Request

↓

Review

↓

Merge

↓

Delete Branch

---

# 💡 Personal Note

For my current software engineering portfolio, I generally develop directly on the **main** branch because I am the sole contributor.

However, I understand and practice feature branching and Pull Request workflows because they are standard practices used by professional software engineering teams.

---

Last Updated:
July 2026