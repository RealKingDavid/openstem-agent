#!/usr/bin/env python3
"""
Create LICENSE file for openstem-agent project (MIT License)
"""

from pathlib import Path
from datetime import datetime
import sys

def create_license(base_path=".", copyright_holder="OpenSTEM Agent", year=None):
    """Create MIT LICENSE file"""
    
    if year is None:
        year = datetime.now().year
    
    base_path = Path(base_path)
    license_path = base_path / "LICENSE"
    
    # Check if file already exists
    if license_path.exists():
        response = input(f"LICENSE already exists at {license_path}. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("Aborted.")
            return False
    
    content = f"""MIT License

Copyright (c) {year} {copyright_holder}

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
    
    license_path.write_text(content)
    print(f"✓ Created: {license_path}")
    print(f"✓ License Type: MIT")
    print(f"✓ Copyright: (c) {year} {copyright_holder}")
    print(f"\nNext steps:")
    print(f"  1. Review the license text")
    print(f"  2. Commit to Git: git add LICENSE && git commit -m 'Add MIT License'")
    print(f"  3. Continue with Step 6: README.md")
    
    return True

if __name__ == "__main__":
    base_path = sys.argv[1] if len(sys.argv) > 1 else "."
    copyright_holder = sys.argv[2] if len(sys.argv) > 2 else "OpenSTEM Agent"
    year = int(sys.argv[3]) if len(sys.argv) > 3 else None
    
    create_license(base_path, copyright_holder, year)
