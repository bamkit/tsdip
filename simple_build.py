#!/usr/bin/env python3
"""
Simple build script for CSV to SVP Converter
Author: Keith Villarante
Version: 2.0.0
"""

import os
import sys
import subprocess

def main():
    print("=== CSV to SVP Converter - Simple Build ===")
    print("Author: Keith Villarante")
    print("Version: 2.0.0")
    print()
    
    # Check if main script exists
    if not os.path.exists('csv_to_svp_gui.py'):
        print("ERROR: csv_to_svp_gui.py not found")
        return False
    
    # Install PyInstaller if needed
    try:
        import PyInstaller
        print("PyInstaller found")
    except ImportError:
        print("Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("PyInstaller installed")
    
    # Clean previous builds
    if os.path.exists('build'):
        import shutil
        shutil.rmtree('build')
    if os.path.exists('dist'):
        import shutil
        shutil.rmtree('dist')
    
    # Build executable
    print("Building executable...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "PyInstaller",
            "--onefile",
            "--windowed",
            "--name", "CSV_to_SVP_Converter",
            "csv_to_svp_gui.py"
        ])
        print("Build successful!")
        print("Executable location: dist/CSV_to_SVP_Converter.exe")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Build failed: {e}")
        return False

if __name__ == "__main__":
    main()

