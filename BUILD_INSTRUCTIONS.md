# CSV to SVP Converter - Build Instructions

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
