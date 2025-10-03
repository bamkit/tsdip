#!/usr/bin/env python3
"""
Update System for CSV to SVP Converter
Handles versioning, patching, and distribution.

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

class UpdateSystem:
    def __init__(self):
        self.version_file = "version_info.json"
        self.current_version = "2.0.0"
        self.author = "Keith Villarante"
        self.app_name = "CSV_to_SVP_Converter"
        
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
                "changelog": [
                    {
                        "version": "2.0.0",
                        "date": datetime.now().isoformat(),
                        "changes": "Initial release with GUI, UTM conversion, and statistics"
                    }
                ]
            }
    
    def save_version_info(self, version_info):
        """Save version information."""
        with open(self.version_file, 'w') as f:
            json.dump(version_info, f, indent=2)
    
    def build_new_version(self, new_version, changelog_entry):
        """Build a new version of the application."""
        print(f"Building version {new_version}...")
        
        # Update version info
        version_info = self.get_version_info()
        version_info["version"] = new_version
        version_info["build_date"] = datetime.now().isoformat()
        version_info["changelog"].append({
            "version": new_version,
            "date": datetime.now().isoformat(),
            "changes": changelog_entry
        })
        self.save_version_info(version_info)
        
        # Clean previous builds
        if os.path.exists('build'):
            shutil.rmtree('build')
        if os.path.exists('dist'):
            shutil.rmtree('dist')
        
        # Build new executable
        try:
            subprocess.check_call([
                sys.executable, "-m", "PyInstaller",
                "--onefile",
                "--windowed",
                "--name", f"{self.app_name}_v{new_version}",
                "csv_to_svp_gui.py"
            ])
            
            # Rename to standard name
            old_name = f"dist/{self.app_name}_v{new_version}.exe"
            new_name = f"dist/{self.app_name}.exe"
            
            if os.path.exists(old_name):
                if os.path.exists(new_name):
                    os.remove(new_name)
                shutil.move(old_name, new_name)
            
            print(f"Version {new_version} built successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Build failed: {e}")
            return False
    
    def create_patch_package(self, version):
        """Create a patch package for distribution."""
        version_info = self.get_version_info()
        
        # Create patch folder
        patch_folder = f"CSV_to_SVP_Converter_v{version}_Patch"
        if os.path.exists(patch_folder):
            shutil.rmtree(patch_folder)
        os.makedirs(patch_folder)
        
        # Copy executable
        exe_source = f"dist/{self.app_name}.exe"
        exe_dest = f"{patch_folder}/{self.app_name}.exe"
        
        if os.path.exists(exe_source):
            shutil.copy2(exe_source, exe_dest)
            print(f"Copied executable to {patch_folder}")
        else:
            print(f"ERROR: Executable not found at {exe_source}")
            return False
        
        # Create patch info
        patch_info = {
            "version": version,
            "author": self.author,
            "build_date": version_info["build_date"],
            "changelog": version_info["changelog"]
        }
        
        with open(f"{patch_folder}/patch_info.json", 'w') as f:
            json.dump(patch_info, f, indent=2)
        
        # Create README for patch
        readme_content = f"""# CSV to SVP Converter v{version} - Patch Package

## Author
{self.author}

## Installation
1. Backup your current CSV_to_SVP_Converter.exe
2. Replace with the new executable
3. Test the application

## Changes in this version:
"""
        
        for entry in version_info["changelog"]:
            if entry["version"] == version:
                readme_content += f"- {entry['changes']}\n"
        
        readme_content += f"""
## Version History
"""
        
        for entry in version_info["changelog"]:
            readme_content += f"- v{entry['version']}: {entry['changes']}\n"
        
        with open(f"{patch_folder}/README.txt", 'w') as f:
            f.write(readme_content)
        
        print(f"Patch package created: {patch_folder}")
        return patch_folder
    
    def apply_patch(self, patch_folder):
        """Apply a patch package."""
        if not os.path.exists(patch_folder):
            print(f"Patch folder {patch_folder} not found")
            return False
        
        # Backup current executable
        current_exe = f"{self.app_name}.exe"
        if os.path.exists(current_exe):
            backup_name = f"{self.app_name}_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.exe"
            shutil.copy2(current_exe, backup_name)
            print(f"Backed up current executable to {backup_name}")
        
        # Apply patch
        patch_exe = f"{patch_folder}/{self.app_name}.exe"
        if os.path.exists(patch_exe):
            shutil.copy2(patch_exe, current_exe)
            print(f"Applied patch from {patch_folder}")
            
            # Update version info
            patch_info_file = f"{patch_folder}/patch_info.json"
            if os.path.exists(patch_info_file):
                with open(patch_info_file, 'r') as f:
                    patch_info = json.load(f)
                self.save_version_info(patch_info)
                print("Updated version information")
            
            return True
        else:
            print(f"Patch executable not found in {patch_folder}")
            return False
    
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
    
    def create_installer_script(self):
        """Create a simple installer script."""
        installer_script = f'''@echo off
REM CSV to SVP Converter Installer
REM Author: {self.author}

echo ========================================
echo CSV to SVP Converter - Installer
echo Author: {self.author}
echo ========================================
echo.

REM Check if executable exists
if not exist "{self.app_name}.exe" (
    echo ERROR: {self.app_name}.exe not found in current directory
    echo Please ensure the executable is in the same folder as this installer
    pause
    exit /b 1
)

REM Create desktop shortcut (optional)
set /p create_shortcut="Create desktop shortcut? (y/n): "
if /i "%create_shortcut%"=="y" (
    echo Creating desktop shortcut...
    powershell "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\\Desktop\\CSV to SVP Converter.lnk'); $Shortcut.TargetPath = '%CD%\\{self.app_name}.exe'; $Shortcut.Save()"
    echo Desktop shortcut created
)

echo.
echo Installation complete!
echo You can now run {self.app_name}.exe
echo.
pause
'''
        
        with open('install.bat', 'w') as f:
            f.write(installer_script)
        print("Created installer script: install.bat")

def main():
    """Main function for the update system."""
    updater = UpdateSystem()
    
    if len(sys.argv) < 2:
        print("CSV to SVP Converter - Update System")
        print("Author: Keith Villarante")
        print("\nUsage:")
        print("  python update_system.py info                    - Show version info")
        print("  python update_system.py build <version> <desc>  - Build new version")
        print("  python update_system.py patch <folder>          - Apply patch")
        print("  python update_system.py package <version>       - Create patch package")
        print("  python update_system.py installer               - Create installer")
        return
    
    command = sys.argv[1]
    
    if command == "info":
        updater.show_version_info()
    
    elif command == "build":
        if len(sys.argv) < 4:
            print("Usage: python update_system.py build <version> <description>")
            return
        
        version = sys.argv[2]
        description = sys.argv[3]
        
        if updater.build_new_version(version, description):
            print(f"Version {version} built successfully")
        else:
            print(f"Failed to build version {version}")
    
    elif command == "patch":
        if len(sys.argv) < 3:
            print("Usage: python update_system.py patch <patch_folder>")
            return
        
        patch_folder = sys.argv[2]
        if updater.apply_patch(patch_folder):
            print("Patch applied successfully")
        else:
            print("Patch failed")
    
    elif command == "package":
        if len(sys.argv) < 3:
            print("Usage: python update_system.py package <version>")
            return
        
        version = sys.argv[2]
        patch_folder = updater.create_patch_package(version)
        if patch_folder:
            print(f"Patch package created: {patch_folder}")
        else:
            print("Failed to create patch package")
    
    elif command == "installer":
        updater.create_installer_script()
        print("Installer script created: install.bat")
    
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()

