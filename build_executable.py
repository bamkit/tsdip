#!/usr/bin/env python3
"""
Build script for creating executable from CSV to SVP Converter GUI
This script helps create a standalone executable that can be easily patched.

Author: Keith Villarante
Version: 2.0.0
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_pyinstaller():
    """Check if PyInstaller is installed, install if not."""
    try:
        import PyInstaller
        print("[OK] PyInstaller is already installed")
        return True
    except ImportError:
        print("Installing PyInstaller...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("[OK] PyInstaller installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("[ERROR] Failed to install PyInstaller")
            return False

def create_spec_file():
    """Create a PyInstaller spec file for better control."""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['csv_to_svp_gui.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='CSV_to_SVP_Converter',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)
'''
    
    with open('csv_to_svp_gui.spec', 'w') as f:
        f.write(spec_content)
    print("[OK] Created PyInstaller spec file")

def build_executable():
    """Build the executable using PyInstaller."""
    print("Building executable...")
    
    # Clean previous builds
    if os.path.exists('build'):
        shutil.rmtree('build')
    if os.path.exists('dist'):
        shutil.rmtree('dist')
    
    # Build using spec file
    try:
        subprocess.check_call([
            sys.executable, "-m", "PyInstaller", 
            "--clean", 
            "csv_to_svp_gui.spec"
        ])
        print("[OK] Executable built successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Build failed: {e}")
        return False

def create_patch_system():
    """Create a simple patching system."""
    patch_script = '''#!/usr/bin/env python3
"""
Patch system for CSV to SVP Converter
This allows easy updates to the executable.
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

def apply_patch(patch_file):
    """Apply a patch to the executable."""
    if not os.path.exists(patch_file):
        print(f"Patch file {patch_file} not found")
        return False
    
    # Backup current executable
    exe_path = "CSV_to_SVP_Converter.exe"
    backup_path = "CSV_to_SVP_Converter_backup.exe"
    
    if os.path.exists(exe_path):
        shutil.copy2(exe_path, backup_path)
        print(f"✓ Backed up current executable to {backup_path}")
    
    # Replace with new version
    shutil.copy2(patch_file, exe_path)
    print(f"✓ Applied patch from {patch_file}")
    return True

def main():
    if len(sys.argv) != 2:
        print("Usage: python patch_system.py <patch_file.exe>")
        return
    
    patch_file = sys.argv[1]
    if apply_patch(patch_file):
        print("✓ Patch applied successfully")
    else:
        print("✗ Patch failed")

if __name__ == "__main__":
    main()
'''
    
    with open('patch_system.py', 'w', encoding='utf-8') as f:
        f.write(patch_script)
    print("[OK] Created patch system")

def create_build_instructions():
    """Create build instructions."""
    instructions = '''# CSV to SVP Converter - Build Instructions

## Building the Executable

1. **Install PyInstaller** (if not already installed):
   ```bash
   pip install pyinstaller
   ```

2. **Run the build script**:
   ```bash
   python build_executable.py
   ```

3. **Find your executable**:
   - Location: `dist/CSV_to_SVP_Converter.exe`
   - Copy this file to your desired location

## Patching the Executable

### Method 1: Simple Replacement
1. Build a new executable with your fixes
2. Replace the old executable with the new one
3. Test the new version

### Method 2: Using the Patch System
1. Build a new executable
2. Run: `python patch_system.py new_executable.exe`
3. The system will backup the old version and apply the new one

## File Structure After Build
```
dist/
├── CSV_to_SVP_Converter.exe    # Main executable
├── _internal/                   # Dependencies (if not one-file)
└── ...

build/                          # Build artifacts (can be deleted)
├── CSV_to_SVP_Converter/
└── ...

csv_to_svp_gui.spec            # PyInstaller spec file
patch_system.py                # Patching utility
```

## Tips for Patching
- Always test the new executable before distributing
- Keep backups of working versions
- Use version numbers in executable names for tracking
- Document changes in a changelog

## Troubleshooting
- If the executable is too large, consider using `--onefile` option
- If it's slow to start, try `--onedir` instead of `--onefile`
- For debugging, add `--console` to see error messages
'''
    
    with open('BUILD_INSTRUCTIONS.md', 'w', encoding='utf-8') as f:
        f.write(instructions)
    print("[OK] Created build instructions")

def main():
    """Main build process."""
    print("=== CSV to SVP Converter - Build System ===")
    print("Author: Keith Villarante")
    print("Version: 2.0.0")
    print()
    
    # Check if main script exists
    if not os.path.exists('csv_to_svp_gui.py'):
        print("[ERROR] csv_to_svp_gui.py not found in current directory")
        return False
    
    # Install PyInstaller if needed
    if not check_pyinstaller():
        return False
    
    # Create spec file
    create_spec_file()
    
    # Create patch system
    create_patch_system()
    
    # Create build instructions
    create_build_instructions()
    
    # Build executable
    if build_executable():
        print("\n=== Build Complete ===")
        print("[OK] Executable created: dist/CSV_to_SVP_Converter.exe")
        print("[OK] Patch system created: patch_system.py")
        print("[OK] Build instructions: BUILD_INSTRUCTIONS.md")
        print("\nTo distribute:")
        print("1. Copy dist/CSV_to_SVP_Converter.exe to your target location")
        print("2. For updates, use patch_system.py")
        return True
    else:
        print("\n=== Build Failed ===")
        return False

if __name__ == "__main__":
    main()
