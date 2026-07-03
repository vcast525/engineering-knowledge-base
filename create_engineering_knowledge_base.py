"""
Engineering Knowledge Base Generator

Creates a complete folder and file structure for maintaining
software engineering documentation, templates, checklists,
architecture references, reusable snippets, interview prep,
career notes, learning resources, diagrams, terminal references,
and prompts.

Author: Vincent Castillo
"""

from pathlib import Path


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

ROOT = Path.cwd()

STRUCTURE = {
    "portfolio": [
        "enterprise-software-engineering-portfolio.md",
        "project-roadmap.md",
        "readme-templates.md",
    ],
    "github": [
        "github-everyday-checklist.md",
        "git-command-cheatsheet.md",
        "commit-message-guide.md",
        "branch-and-pr-workflow.md",
    ],
    "python": [
        "project-setup-checklist.md",
        "virtual-environment-guide.md",
        "common-python-patterns.md",
    ],
    "architecture": [
        "system-design-templates.md",
        "api-design-template.md",
        "database-design-template.md",
    ],
    "documentation": [
        "readme-master-template.md",
        "technical-design-template.md",
        "lessons-learned-template.md",
    ],
    "snippets": [
        "fastapi-snippets.md",
        "streamlit-snippets.md",
        "pandas-snippets.md",
        "markdown-snippets.md",
    ],
    "templates": [
        "project-readme-template.md",
        "requirements-template.md",
        "technical-design-template.md",
        "architecture-template.md",
        "lessons-learned-template.md",
    ],
    "checklists": [
        "new-project-checklist.md",
        "github-publish-checklist.md",
        "readme-review-checklist.md",
        "project-closeout-checklist.md",
    ],
    "interview-prep": [
        "software-engineering-talking-points.md",
        "project-interview-stories.md",
        "behavioral-interview-notes.md",
        "technical-interview-review.md",
    ],
    "career": [
        "resume-notes.md",
        "recruiter-brief.md",
        "target-roles.md",
        "salary-and-role-strategy.md",
    ],
    "learning": [
        "current-learning-roadmap.md",
        "react-learning-notes.md",
        "fastapi-learning-notes.md",
        "cloud-learning-notes.md",
        "ai-engineering-notes.md",
    ],
    "diagrams": [
        "architecture-diagram-notes.md",
        "data-flow-diagram-notes.md",
        "sequence-diagram-notes.md",
    ],
    "prompts": [
        "project-planning-prompts.md",
        "readme-generation-prompts.md",
        "debugging-prompts.md",
        "documentation-prompts.md",
    ],
    "terminal": [
        "terminal-command-cheatsheet.md",
        "terminal-navigation-guide.md",
        "virtual-environment-guide.md",
        "terminal-troubleshooting.md",
    ],
}


# ============================================================
# CREATE DIRECTORY STRUCTURE
# ============================================================

(ROOT / "README.md").touch(exist_ok=True)

for folder, files in STRUCTURE.items():
    folder_path = ROOT / folder
    folder_path.mkdir(parents=True, exist_ok=True)

    for filename in files:
        file_path = folder_path / filename
        file_path.touch(exist_ok=True)


# ============================================================
# SUMMARY
# ============================================================

print("=" * 70)
print("Engineering Knowledge Base Structure Verified")
print("=" * 70)
print(f"Location: {ROOT.resolve()}")
print()

print("Folders Verified:")

for folder in STRUCTURE:
    print(f"  ✓ {folder}")

print()
print("README.md verified.")
print("=" * 70)