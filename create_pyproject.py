#!/usr/bin/env python3
"""
Create pyproject.toml for openstem-agent project
"""

from pathlib import Path
import sys

def create_pyproject(base_path=".", author_name="Your Name"):
    """Create pyproject.toml file"""
    
    base_path = Path(base_path)
    pyproject_path = base_path / "pyproject.toml"
    
    # Check if file already exists
    if pyproject_path.exists():
        response = input(f"pyproject.toml already exists at {pyproject_path}. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("Aborted.")
            return False
    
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
    
    pyproject_path.write_text(content)
    print(f"✓ Created: {pyproject_path}")
    print(f"✓ Author: {author_name}")
    print(f"\nNext steps:")
    print(f"  1. Update the author name in pyproject.toml")
    print(f"  2. Install in development mode: pip install -e .")
    print(f"  3. Install dev dependencies: pip install -e '.[dev]'")
    
    return True

if __name__ == "__main__":
    base_path = sys.argv[1] if len(sys.argv) > 1 else "."
    author_name = sys.argv[2] if len(sys.argv) > 2 else "Your Name"
    
    create_pyproject(base_path, author_name)
