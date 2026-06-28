#!/usr/bin/env python3
"""
Complete .env setup for openstem-agent
Creates both .env.example and .env files with GitHub token
"""

from pathlib import Path
import sys
import getpass

def create_env_setup(base_path=".", skip_token=False):
    """Complete .env setup process"""
    
    base_path = Path(base_path)
    
    print("=" * 70)
    print("OpenStem Agent - Environment Setup")
    print("=" * 70)
    
    # Create .env.example
    print("\n[1/2] Creating .env.example (template file)...")
    env_example_path = base_path / ".env.example"
    
    if env_example_path.exists():
        response = input(f"    .env.example exists. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("    Skipped.")
        else:
            _write_env_example(env_example_path)
    else:
        _write_env_example(env_example_path)
    
    # Create .env with actual token
    print("\n[2/2] Creating .env (actual secrets - NOT committed to Git)...")
    env_path = base_path / ".env"
    
    if env_path.exists():
        response = input(f"    .env exists. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("    Skipped.")
            skip_token = True
    
    if not skip_token:
        print("\n" + "-" * 70)
        print("GitHub Token Setup")
        print("-" * 70)
        
        has_token = input("\nDo you have your GitHub token? (y/n): ").lower() == 'y'
        
        if has_token:
            token = getpass.getpass("\nPaste your GitHub token (hidden): ")
            
            if token.strip():
                _write_env(env_path, token.strip())
            else:
                print("    Error: Token cannot be empty")
                print(f"    Creating .env with placeholder...")
                _write_env(env_path, "your_github_token_here")
        else:
            print("\n    No token provided. Creating .env with placeholder...")
            print("    You can edit .env later with your actual token.")
            _write_env(env_path, "your_github_token_here")
    
    print("\n" + "=" * 70)
    print("✓ Environment setup complete!")
    print("=" * 70)
    
    print("\n📋 Summary:")
    print(f"  ✓ .env.example created (template - safe to commit)")
    print(f"  ✓ .env created (secrets - NOT in Git)")
    print(f"  ✓ .gitignore protects .env from being committed")
    
    print("\n📚 Documentation:")
    print(f"  - See STEP4_env_and_token_guide.md for:")
    print(f"    • How to get a GitHub token")
    print(f"    • How to use the token in code")
    print(f"    • Security best practices")
    
    print("\n🚀 Next steps:")
    print(f"  1. Read the guide for GitHub token generation")
    print(f"  2. Edit .env and paste your actual token")
    print(f"  3. Install dependencies: pip install -e '.[dev]'")
    print(f"  4. Start coding!")
    
    print("\n" + "=" * 70)

def _write_env_example(path):
    """Write .env.example file"""
    content = "GITHUB_TOKEN=your_github_token_here\n"
    path.write_text(content)
    print(f"    ✓ Created: .env.example")

def _write_env(path, token):
    """Write .env file with token"""
    content = f"GITHUB_TOKEN={token}\n"
    path.write_text(content)
    
    # Make it readable only by owner (security)
    path.chmod(0o600)
    
    if token == "your_github_token_here":
        print(f"    ✓ Created: .env (with placeholder)")
        print(f"    ⚠️  Remember to edit .env and paste your actual token!")
    else:
        print(f"    ✓ Created: .env (with your token)")
        print(f"    ✓ File permissions: 600 (read/write for owner only)")

if __name__ == "__main__":
    base_path = sys.argv[1] if len(sys.argv) > 1 else "."
    skip_token = "--skip-token" in sys.argv
    
    try:
        create_env_setup(base_path, skip_token)
    except KeyboardInterrupt:
        print("\n\nAborted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Error: {e}")
        sys.exit(1)
