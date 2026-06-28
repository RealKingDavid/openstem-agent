#!/usr/bin/env python3
"""
Create .gitignore for openstem-agent project
"""

from pathlib import Path
import sys

def create_gitignore(base_path="."):
    """Create .gitignore file"""
    
    base_path = Path(base_path)
    gitignore_path = base_path / ".gitignore"
    
    # Check if file already exists
    if gitignore_path.exists():
        response = input(f".gitignore already exists at {gitignore_path}. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("Aborted.")
            return False
    
    content = """__pycache__/
*.pyc
.env
.venv/
dist/
build/
*.egg-info/
.DS_Store
"""
    
    gitignore_path.write_text(content)
    print(f"✓ Created: {gitignore_path}")
    print(f"\nNext steps:")
    print(f"  1. Verify file exists: ls -la .gitignore (Mac/Linux) or dir .gitignore (Windows)")
    print(f"  2. Initialize Git: git init")
    print(f"  3. Check status: git status")
    
    return True

if __name__ == "__main__":
    base_path = sys.argv[1] if len(sys.argv) > 1 else "."
    create_gitignore(base_path)
