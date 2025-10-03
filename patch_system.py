#!/usr/bin/env python3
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
