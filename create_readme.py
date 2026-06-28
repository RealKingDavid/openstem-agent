#!/usr/bin/env python3
"""
Create README.md for openstem-agent project
"""

from pathlib import Path
import sys

def create_readme(base_path=".", project_name="OpenSTEM Agent"):
    """Create README.md file"""
    
    base_path = Path(base_path)
    readme_path = base_path / "README.md"
    
    # Check if file already exists
    if readme_path.exists():
        response = input(f"README.md already exists at {readme_path}. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("Aborted.")
            return False
    
    content = f"""# {project_name}

An open-source AI research assistant that discovers, explains, and links to high-quality STEM resources from public repositories and educational sources.

---

## 🌍 Vision

{project_name} helps learners, researchers, and developers explore STEM concepts by finding and explaining real implementations, lecture notes, and educational repositories from GitHub and other open sources.

Instead of generating answers from memory, it **grounds every response in real repositories and documentation.**

---

## 🚀 Current Status

**Phase 0: Project Initialization**

- [x] Architecture design
- [x] Project structure
- [x] Python packaging setup
- [ ] GitHub repository creation
- [ ] First GitHub search prototype

---

## 🧠 Core Idea

When a user asks a question like:

> "Explain the Finite Element Method"

The system will:

1. Search GitHub repositories
2. Rank relevant sources
3. Extract documentation and examples
4. Return explanations WITH links to sources

---

## 🛠 Tech Stack (All Open Source)

- Python
- FastAPI
- Streamlit
- LangGraph
- FAISS
- sentence-transformers
- GitHub API

---

## 📦 Project Structure

See `/openstem`

---

## 🧪 Roadmap

- Phase 1: GitHub repository search engine
- Phase 2: Repository understanding & summarization
- Phase 3: Semantic search with embeddings
- Phase 4: Multi-source STEM knowledge agent

---

## 🤝 Contributing

Coming soon.

---

## 📄 License

MIT License
"""
    
    readme_path.write_text(content)
    print(f"✓ Created: {readme_path}")
    print(f"✓ Project: {project_name}")
    print(f"\nNext steps:")
    print(f"  1. Review and customize the README")
    print(f"  2. Add installation instructions if needed")
    print(f"  3. Commit to Git: git add README.md && git commit -m 'Add README'")
    print(f"  4. Push to GitHub and view it rendered!")
    
    return True

if __name__ == "__main__":
    base_path = sys.argv[1] if len(sys.argv) > 1 else "."
    project_name = sys.argv[2] if len(sys.argv) > 2 else "OpenSTEM Agent"
    
    create_readme(base_path, project_name)
