#!/usr/bin/env python3
"""
Combined script: Create pyproject.toml and .gitignore
Run this from your project root to set up both files at once
"""

from pathlib import Path
import sys

def create_all_config_files(base_path=".", author_name="Your Name"):
    """Create pyproject.toml and .gitignore"""
    
    base_path = Path(base_path)
    
    print("=" * 60)
    print("Creating Python Project Configuration Files")
    print("=" * 60)
    
    # Create pyproject.toml
    print("\n[1/2] Creating pyproject.toml...")
    pyproject_path = base_path / "pyproject.toml"
    
    if pyproject_path.exists():
        response = input(f"    pyproject.toml exists. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("    Skipped.")
        else:
            _write_pyproject(pyproject_path, author_name)
    else:
        _write_pyproject(pyproject_path, author_name)
    
    # Create .gitignore
    print("\n[2/2] Creating .gitignore...")
    gitignore_path = base_path / ".gitignore"
    
    if gitignore_path.exists():
        response = input(f"    .gitignore exists. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("    Skipped.")
        else:
            _write_gitignore(gitignore_path)
    else:
        _write_gitignore(gitignore_path)
    
    print("\n" + "=" * 60)
    print("✓ Configuration files created successfully!")
    print("=" * 60)
    print("\nNext steps:")
    print("  1. Install in dev mode:  pip install -e .")
    print("  2. Install dev tools:    pip install -e '.[dev]'")
    print("  3. Initialize Git:       git init")
    print("  4. Make first commit:    git add . && git commit -m 'Initial setup'")
    print("=" * 60)

def _write_pyproject(path, author_name):
    """Write pyproject.toml file"""
    content = f"""[project]
name = "openstem-agent"
version = "0.1.0"
description = "An open-source AI research assistant for STEM resources from GitHub and educational sources."
authors = [{{ name = "{author_name}" }}]
readme = "README.md"
requires-python = ">=3.10"
license = {{ text = "MIT" }}
dependencies = [
    "requests",
    "python-dotenv"
]

[project.optional-dependencies]
dev = [
    "pytest",
    "ruff",
    "black",
]

[tool.ruff]
line-length = 100

[tool.black]
line-length = 100

[build-system]
requires = ["setuptools"]
build-backend = "setuptools.build_meta"
"""
    path.write_text(content)
    print(f"    ✓ Created: pyproject.toml")
    print(f"    ✓ Author: {author_name}")

def _write_gitignore(path):
    """Write .gitignore file"""
    content = """__pycache__/
*.pyc
.env
.venv/
dist/
build/
*.egg-info/
.DS_Store
"""
    path.write_text(content)
    print(f"    ✓ Created: .gitignore")

if __name__ == "__main__":
    base_path = sys.argv[1] if len(sys.argv) > 1 else "."
    author_name = sys.argv[2] if len(sys.argv) > 2 else "Your Name"
    
    try:
        create_all_config_files(base_path, author_name)
    except Exception as e:
        print(f"✗ Error: {e}")
        sys.exit(1)
