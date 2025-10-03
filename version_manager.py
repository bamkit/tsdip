#!/usr/bin/env python3
"""
Version Manager for CSV to SVP Converter
Handles version tracking and easy patching.

Author: Keith Villarante
Version: 2.0.0
"""

import os
import json
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

class VersionManager:
    def __init__(self):
        self.version_file = "version_info.json"
        self.current_version = "2.0.0"
        self.author = "Keith Villarante"
        
    def get_version_info(self):
        """Get current version information."""
        if os.path.exists(self.version_file):
            with open(self.version_file, 'r') as f:
                return json.load(f)
        else:
            return {
                "version": self.current_version,
                "author": self.author,
                "build_date": datetime.now().isoformat(),
                "changelog": []
            }
    
    def save_version_info(self, version_info):
        """Save version information."""
        with open(self.version_file, 'w') as f:
            json.dump(version_info, f, indent=2)
    
    def create_patch(self, new_version, changelog_entry):
        """Create a patch for the new version."""
        version_info = self.get_version_info()
        
        # Update version info
        version_info["version"] = new_version
        version_info["build_date"] = datetime.now().isoformat()
        version_info["changelog"].append({
            "version": new_version,
            "date": datetime.now().isoformat(),
            "changes": changelog_entry
        })
        
        self.save_version_info(version_info)
        
        # Build new executable
        print(f"Building version {new_version}...")
        if self.build_executable():
            print(f"✓ Version {new_version} built successfully")
            return True
        else:
            print(f"✗ Failed to build version {new_version}")
            return False
    
    def build_executable(self):
        """Build the executable."""
        try:
            # Clean previous builds
            if os.path.exists('build'):
                shutil.rmtree('build')
            if os.path.exists('dist'):
                shutil.rmtree('dist')
            
            # Build using PyInstaller
            result = subprocess.run([
                sys.executable, "-m", "PyInstaller",
                "--onefile",
                "--windowed",
                "--name", f"CSV_to_SVP_Converter_v{self.get_version_info()['version']}",
                "csv_to_svp_gui.py"
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                return True
            else:
                print(f"Build error: {result.stderr}")
                return False
        except Exception as e:
            print(f"Build exception: {e}")
            return False
    
    def apply_patch(self, patch_file):
        """Apply a patch file."""
        if not os.path.exists(patch_file):
            print(f"Patch file {patch_file} not found")
            return False
        
        # Backup current executable
        exe_name = "CSV_to_SVP_Converter.exe"
        if os.path.exists(exe_name):
            backup_name = f"CSV_to_SVP_Converter_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.exe"
            shutil.copy2(exe_name, backup_name)
            print(f"✓ Backed up current executable to {backup_name}")
        
        # Apply patch
        shutil.copy2(patch_file, exe_name)
        print(f"✓ Applied patch from {patch_file}")
        return True
    
    def show_version_info(self):
        """Display current version information."""
        version_info = self.get_version_info()
        
        print("=== CSV to SVP Converter - Version Information ===")
        print(f"Version: {version_info['version']}")
        print(f"Author: {version_info['author']}")
        print(f"Build Date: {version_info['build_date']}")
        print("\nChangelog:")
        
        for entry in version_info['changelog']:
            print(f"  v{entry['version']} ({entry['date'][:10]}): {entry['changes']}")
    
    def create_distribution_package(self):
        """Create a distribution package."""
        version_info = self.get_version_info()
        version = version_info['version']
        
        # Create distribution folder
        dist_folder = f"CSV_to_SVP_Converter_v{version}"
        if os.path.exists(dist_folder):
            shutil.rmtree(dist_folder)
        os.makedirs(dist_folder)
        
        # Copy executable
        exe_name = f"CSV_to_SVP_Converter_v{version}.exe"
        if os.path.exists(f"dist/{exe_name}"):
            shutil.copy2(f"dist/{exe_name}", f"{dist_folder}/CSV_to_SVP_Converter.exe")
        
        # Copy documentation
        files_to_copy = [
            "BUILD_INSTRUCTIONS.md",
            "requirements.txt",
            "version_info.json"
        ]
        
        for file in files_to_copy:
            if os.path.exists(file):
                shutil.copy2(file, dist_folder)
        
        # Create README for distribution
        readme_content = f"""# CSV to SVP Converter v{version}

## Author
Keith Villarante

## Installation
1. Copy CSV_to_SVP_Converter.exe to your desired location
2. Run the executable

## Features
- Convert CSV files to SVP format
- UTM coordinate conversion (Zone 15N, WGS84)
- Sound velocity statistics analysis
- Comprehensive error handling
- Support for various CSV formats

## Support
For issues or updates, contact the author.

## Version History
"""
        
        for entry in version_info['changelog']:
            readme_content += f"- v{entry['version']}: {entry['changes']}\n"
        
        with open(f"{dist_folder}/README.txt", 'w') as f:
            f.write(readme_content)
        
        print(f"✓ Distribution package created: {dist_folder}")
        return dist_folder

def main():
    """Main function for version management."""
    manager = VersionManager()
    
    if len(sys.argv) < 2:
        print("CSV to SVP Converter - Version Manager")
        print("Author: Keith Villarante")
        print("\nUsage:")
        print("  python version_manager.py info                    - Show version info")
        print("  python version_manager.py build <version> <desc> - Build new version")
        print("  python version_manager.py patch <file>           - Apply patch")
        print("  python version_manager.py package               - Create distribution")
        return
    
    command = sys.argv[1]
    
    if command == "info":
        manager.show_version_info()
    
    elif command == "build":
        if len(sys.argv) < 4:
            print("Usage: python version_manager.py build <version> <description>")
            return
        
        version = sys.argv[2]
        description = sys.argv[3]
        
        if manager.create_patch(version, description):
            print(f"✓ Version {version} created successfully")
        else:
            print(f"✗ Failed to create version {version}")
    
    elif command == "patch":
        if len(sys.argv) < 3:
            print("Usage: python version_manager.py patch <patch_file>")
            return
        
        patch_file = sys.argv[2]
        if manager.apply_patch(patch_file):
            print("✓ Patch applied successfully")
        else:
            print("✗ Patch failed")
    
    elif command == "package":
        dist_folder = manager.create_distribution_package()
        print(f"✓ Distribution package ready: {dist_folder}")
    
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()

