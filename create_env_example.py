#!/usr/bin/env python3
"""
Create .env.example for openstem-agent project
"""

from pathlib import Path
import sys

def create_env_example(base_path="."):
    """Create .env.example file"""
    
    base_path = Path(base_path)
    env_example_path = base_path / ".env.example"
    
    # Check if file already exists
    if env_example_path.exists():
        response = input(f".env.example already exists at {env_example_path}. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("Aborted.")
            return False
    
    content = "GITHUB_TOKEN=your_github_token_here\n"
    
    env_example_path.write_text(content)
    print(f"✓ Created: {env_example_path}")
    print(f"\nNext steps:")
    print(f"  1. Get your GitHub token (see guide for details)")
    print(f"  2. Create .env from .env.example: cp .env.example .env (Mac/Linux)")
    print(f"  3. Edit .env and paste your actual token")
    print(f"  4. Verify .env is in .gitignore (don't commit it!)")
    
    return True

if __name__ == "__main__":
    base_path = sys.argv[1] if len(sys.argv) > 1 else "."
    create_env_example(base_path)
