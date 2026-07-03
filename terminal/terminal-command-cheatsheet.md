# 💻 Terminal Command Cheatsheet

A practical daily reference guide for using the macOS Terminal while building software engineering projects in PyCharm.

This cheatsheet covers navigation, file and folder management, Python execution, virtual environments, aliases, troubleshooting, and common development commands.

---

# 📋 What Is the Terminal?

The Terminal is a command-line interface that allows you to interact with your computer using text commands.

As a software engineer, the Terminal is used to:

- Navigate project folders
- Run Python scripts
- Activate virtual environments
- Install packages
- Check file structures
- Troubleshoot setup issues
- Run Git commands
- Automate repetitive tasks

---

# 📍 Check Current Folder

pwd

Shows the current directory you are working in.

Example:

/Users/vincent/Documents/PyCharmProjects/engineering-knowledge-base

Use this when you need to confirm you are inside the correct project before running commands.

---

# 📂 List Files and Folders

ls

Lists visible files and folders in the current directory.

---

ls -la

Lists all files and folders, including hidden files.

This is useful for seeing hidden folders like:

- .git
- .venv
- .gitignore
- .DS_Store

---

# 📁 Change Directory

cd folder-name

Moves into a folder.

Example:

cd github

---

cd ..

Moves back one folder.

---

cd ~

Moves to your home directory.

---

cd /Users/vincent/Documents/PyCharmProjects

Moves directly to the PyCharm projects folder.

---

# 🧭 Common Navigation Examples

Move into the PyCharm projects folder:

cd /Users/vincent/Documents/PyCharmProjects

Move into a specific project:

cd /Users/vincent/Documents/PyCharmProjects/engineering-knowledge-base

Move into the GitHub folder inside the handbook:

cd github

Move back to the project root:

cd ..

---

# 📄 Create a New File

touch filename.md

Example:

touch terminal-command-cheatsheet.md

Creates a blank file.

---

# 📁 Create a New Folder

mkdir folder-name

Example:

mkdir terminal

Creates one new folder.

---

# 📁 Create Multiple Folders

mkdir github python documentation terminal

Creates multiple folders at once.

---

# 📁 Create Nested Folders

mkdir -p documentation/templates

Creates parent and child folders if they do not already exist.

---

# ✏️ Rename a File or Folder

mv old-name new-name

Example:

mv old-file.md new-file.md

Rename a folder:

mv engineering-developer-handbook engineering-knowledge-base

---

# 🚚 Move a File

mv filename.md folder-name/

Example:

mv enterprise-software-engineering-portfolio.md portfolio/

Moves the file into the portfolio folder.

---

# 📋 Copy a File

cp original.md copy.md

Example:

cp README.md README-backup.md

---

# 📋 Copy a Folder

cp -R original-folder copied-folder

Example:

cp -R portfolio portfolio-backup

---

# 🗑 Delete a File

rm filename.md

Example:

rm test-file.md

Warning: Terminal delete commands do not move files to Trash.

---

# 🗑 Delete a Folder

rm -rf folder-name

Example:

rm -rf engineering-knowledge-base

Warning: This permanently deletes the folder and everything inside it.

Use carefully.

---

# 🧹 Clear Terminal Screen

clear

Clears the terminal window.

---

# 🕘 View Command History

history

Shows previously used terminal commands.

---

# 🔎 Find a File

find . -name "README.md"

Finds README files starting from the current folder.

Example:

find . -name "*.md"

Finds all Markdown files.

---

# 🔍 Search Inside Files

grep "FastAPI" README.md

Searches for text inside a file.

Search recursively inside folders:

grep -R "FastAPI" .

---

# 📖 View File Contents

cat README.md

Displays the entire file contents in the terminal.

---

# 📖 View First Lines of a File

head README.md

Shows the first few lines.

---

# 📖 View Last Lines of a File

tail README.md

Shows the last few lines.

---

# 🐍 Check Python Version

python --version

Shows the Python version if the python command is configured.

---

python3 --version

Shows the Python 3 version.

On macOS, python3 is often available by default, while python may require an alias.

---

# 🐍 Run a Python Script

python script_name.py

Example:

python create_engineering_knowledge_base.py

---

# 🐍 Run Python Script With python3

python3 script_name.py

Example:

python3 create_engineering_knowledge_base.py

Use this if python is not recognized.

---

# 🧪 Check Which Python Is Being Used

which python

Shows the path to the active python command.

---

which python3

Shows the path to the active python3 command.

---

# 📦 Check Installed Python Packages

pip list

Displays installed Python packages.

---

pip3 list

Displays installed Python 3 packages.

---

# 📦 Install Python Package

pip install package-name

Example:

pip install pandas

---

pip install -r requirements.txt

Installs all packages listed in requirements.txt.

---

# 🐍 Virtual Environment Commands

## Activate Virtual Environment

source .venv/bin/activate

After activation, the terminal should show:

(.venv)

Example:

(.venv) vincent@Vincents-MBP engineering-knowledge-base %

---

## Deactivate Virtual Environment

deactivate

Turns off the virtual environment.

---

## Confirm Virtual Environment Is Active

Look for this at the beginning of the terminal prompt:

(.venv)

You can also run:

which python

The path should point somewhere inside your project’s .venv folder.

---

# ⚠️ Troubleshooting: zsh command not found: python

If you run:

python script_name.py

and see:

zsh: command not found: python

that means your terminal does not currently recognize the python command.

On macOS, this often happens because the system uses python3 instead of python.

---

# ✅ Quick Fix

Run the script using:

python3 script_name.py

Example:

python3 create_engineering_knowledge_base.py

---

# ✅ Permanent Fix: Create Python Alias

To make python work like python3, add an alias to your .zshrc file.

Open .zshrc:

nano ~/.zshrc

Add these lines:

alias python='python3'
alias pip='pip3'

Save the file:

Control + O

Press Enter

Control + X

Reload the terminal configuration:

source ~/.zshrc

Verify:

alias

You should see:

python='python3'
pip='pip3'

Now test:

python --version

---

# 🧠 What Is an Alias?

An alias is a shortcut command.

Example:

alias python='python3'

This tells the terminal:

Whenever I type python, run python3.

Example:

alias pip='pip3'

This tells the terminal:

Whenever I type pip, run pip3.

---

# 📄 Open zsh Configuration File

nano ~/.zshrc

Use this to edit terminal aliases and shell configuration.

---

# 🔄 Reload zsh Configuration

source ~/.zshrc

Use this after editing .zshrc so the changes take effect immediately.

---

# 🔍 View Current Aliases

alias

Shows all active terminal aliases.

Example output:

python='python3'
pip='pip3'
run-help=man
which-command=whence

---

# 🧱 Create a Project Structure Manually

Example:

mkdir portfolio github python architecture documentation snippets templates checklists interview-prep career learning diagrams prompts terminal

This creates all folders in one command.

---

# 🐍 Create a Project Structure With Python

Instead of manually creating folders and files, use a Python setup script.

Example:

python create_engineering_knowledge_base.py

This can automatically create folders and placeholder Markdown files.

This is useful for repeatable project setup.

---

# 🧰 Example Python Structure Generator Pattern

Use this pattern when creating folder/file setup scripts:

from pathlib import Path

ROOT = Path.cwd()

folders = [
    "portfolio",
    "github",
    "python",
    "architecture",
    "documentation",
    "snippets",
    "terminal",
]

for folder in folders:
    (ROOT / folder).mkdir(exist_ok=True)

(ROOT / "README.md").touch(exist_ok=True)

This creates folders and a README in the current project directory.

---

# ⚠️ Important Python Script Tip

If you are already inside the project folder, use:

ROOT = Path.cwd()

Do not use:

ROOT = Path("project-name")

unless you intentionally want to create a new nested project folder.

This prevents accidentally creating duplicate folders like:

engineering-knowledge-base/engineering-knowledge-base

---

# 🧹 Remove Duplicate Nested Folder

If a script accidentally creates a duplicate nested folder:

rm -rf engineering-knowledge-base

Only do this after confirming the important files are not inside that duplicate folder.

Check first:

ls -la engineering-knowledge-base

---

# 📂 Open Current Folder in Finder

open .

Opens the current terminal folder in Finder.

---

# 📂 Open Specific Folder in Finder

open /Users/vincent/Documents/PyCharmProjects

---

# 🧭 Confirm You Are in the Right Project Before Running Scripts

Use:

pwd

Then:

ls -la

Confirm you see expected files like:

- README.md
- create_engineering_knowledge_base.py
- portfolio
- github
- terminal
- .venv

---

# 🧪 Common Terminal Situations

## Situation: I Need to Know Where I Am

pwd

---

## Situation: I Need to See All Files

ls -la

---

## Situation: I Need to Run a Python Script

python script_name.py

If that fails:

python3 script_name.py

---

## Situation: python Command Does Not Work

alias

If python alias is missing:

nano ~/.zshrc

Add:

alias python='python3'
alias pip='pip3'

Then run:

source ~/.zshrc

---

## Situation: I Need to Create a New Markdown File

touch filename.md

Example:

touch github-everyday-checklist.md

---

## Situation: I Need to Create a Folder

mkdir folder-name

Example:

mkdir terminal

---

## Situation: I Need to Delete a Duplicate Folder

ls -la folder-name

Confirm contents first.

Then:

rm -rf folder-name

---

## Situation: I Need to Move a File Into a Folder

mv filename.md folder-name/

Example:

mv terminal-command-cheatsheet.md terminal/

---

## Situation: I Need to Rename a File

mv old-name.md new-name.md

---

# 🏁 Daily Terminal Workflow

When starting work:

pwd

ls -la

source .venv/bin/activate

python --version

Then begin work.

When running scripts:

python script_name.py

When troubleshooting:

pwd

ls -la

which python

alias

---

# ⭐ Most Used Terminal Commands

pwd

ls

ls -la

cd folder-name

cd ..

mkdir folder-name

touch filename.md

mv old-name new-name

rm filename

rm -rf folder-name

clear

history

python --version

python script_name.py

source .venv/bin/activate

deactivate

which python

alias

nano ~/.zshrc

source ~/.zshrc

open .

---

# 🧠 Personal Rule

Before running any command that creates, deletes, or moves files, ask:

Am I in the correct folder?

Check with:

pwd

and:

ls -la

This prevents accidental changes in the wrong project.

---

Last Updated: July 2026