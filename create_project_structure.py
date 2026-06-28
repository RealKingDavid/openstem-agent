#!/usr/bin/env python3
"""
Create openstem-agent project directory structure
"""

import os
from pathlib import Path

def create_project_structure(base_path="."):
    """Create the openstem-agent directory structure"""
    
    base_path = Path(base_path)
    
    # Define all directories to create
    directories = [
        "openstem",
        "openstem/core",
        "openstem/github",
        "openstem/ranking",
        "openstem/search",
        "openstem/utils",
        "tests",
        "docs",
        "examples",
        "scripts",
    ]
    
    # Create all directories
    for directory in directories:
        (base_path / directory).mkdir(parents=True, exist_ok=True)
        print(f"✓ Created: {directory}/")
    
    # Create __init__.py files
    init_files = [
        "openstem/__init__.py",
        "openstem/core/__init__.py",
        "openstem/github/__init__.py",
        "openstem/ranking/__init__.py",
        "openstem/search/__init__.py",
        "openstem/utils/__init__.py",
    ]
    
    for init_file in init_files:
        file_path = base_path / init_file
        file_path.touch(exist_ok=True)
        print(f"✓ Created: {init_file}")
    
    # Create pyproject.toml
    pyproject_content = """[build-system]
requires = ["setuptools>=45", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "openstem-agent"
version = "0.1.0"
description = "OpenStem Agent"
readme = "README.md"
license = {text = "MIT"}
authors = [
    {name = "Your Name", email = "your.email@example.com"},
]
requires-python = ">=3.8"
dependencies = [
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0",
    "black>=22.0",
    "flake8>=4.0",
    "mypy>=0.950",
]

[tool.setuptools.packages.find]
where = ["."]
include = ["openstem*"]
"""
    
    (base_path / "pyproject.toml").write_text(pyproject_content)
    print("✓ Created: pyproject.toml")
    
    # Create README.md
    readme_content = """# OpenStem Agent

A Python project for OpenStem Agent.

## Installation

```bash
pip install -e .
```

## Development

Install development dependencies:

```bash
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest
```

## Project Structure

- `openstem/` - Main package
  - `core/` - Core functionality
  - `github/` - GitHub integration
  - `ranking/` - Ranking module
  - `search/` - Search module
  - `utils/` - Utility functions
- `tests/` - Test suite
- `docs/` - Documentation
- `examples/` - Example scripts
- `scripts/` - Utility scripts

## License

MIT
"""
    
    (base_path / "README.md").write_text(readme_content)
    print("✓ Created: README.md")
    
    # Create LICENSE
    license_content = """MIT License

Copyright (c) 2024

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
    
    (base_path / "LICENSE").write_text(license_content)
    print("✓ Created: LICENSE")
    
    # Create .gitignore
    gitignore_content = """# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so

# Distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
pip-wheel-metadata/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# PyInstaller
*.manifest
*.spec

# Unit test / coverage reports
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.py,cover
.hypothesis/
.pytest_cache/

# Virtual environments
venv/
ENV/
env/
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# Environment variables
.env
.env.local
.env.*.local

# Project specific
.DS_Store
"""
    
    (base_path / ".gitignore").write_text(gitignore_content)
    print("✓ Created: .gitignore")
    
    # Create .env.example
    env_example_content = """# Environment variables example
# Copy this file to .env and fill in your values

# Example configuration
DEBUG=False
LOG_LEVEL=INFO
"""
    
    (base_path / ".env.example").write_text(env_example_content)
    print("✓ Created: .env.example")
    
    print("\n✓ Project structure created successfully!")

if __name__ == "__main__":
    import sys
    
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    create_project_structure(path)
