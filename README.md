# CSV to SVP Converter

**Author:** Keith Villarante  
**Version:** 2.0.0  
**Project:** Seismic Fulmar

A comprehensive GUI application for converting CSV files to SVP (Sound Velocity Profile) format with UTM coordinate conversion and statistical analysis.

## Features

- **GUI Interface**: User-friendly Tkinter-based interface
- **UTM Conversion**: Proper UTM Zone 15N to lat/lon conversion using WGS84
- **Format Detection**: Automatic detection of various CSV formats
- **Error Handling**: Comprehensive error logging and validation
- **Statistics Analysis**: Sound velocity statistics at specific depths and water column
- **Version Management**: Built-in versioning and patching system

## Quick Start

### Running the Application

1. **Python Script** (Development):
   ```bash
   python csv_to_svp_gui.py
   ```

2. **Executable** (Distribution):
   ```bash
   dist/CSV_to_SVP_Converter.exe
   ```

### Building Executable

1. **Simple Build**:
   ```bash
   python simple_build.py
   ```

2. **Advanced Build**:
   ```bash
   python build_executable.py
   ```

3. **Windows Batch**:
   ```bash
   build.bat
   ```

## File Structure

```
CSV_to_SVP_Converter/
├── csv_to_svp_gui.py          # Main GUI application
├── csv_to_svp_converter.py    # Command-line version
├── simple_build.py            # Simple build script
├── build_executable.py       # Advanced build system
├── update_system.py          # Version management
├── version_manager.py         # Version control
├── requirements.txt          # Dependencies
├── build.bat                 # Windows build script
├── install.bat              # Installer script
├── dist/                     # Built executables
│   └── CSV_to_SVP_Converter.exe
├── build/                    # Build artifacts
└── version_info.json        # Version tracking
```

## Usage

### Basic Conversion

1. **Select Input**: Choose your CSV file
2. **Set Output**: Specify SVP output location
3. **Configure UTM**: Set zone and hemisphere
4. **Convert**: Click "Convert CSV to SVP"
5. **View Results**: Check statistics window

### Supported CSV Formats

- **Standard**: Zone, X, Y, DATE headers
- **Alternative**: lowercase headers (zone, x, y, date)
- **Coordinate**: Easting, Northing, Latitude, Longitude
- **Simple**: Direct data with coordinate extraction

### Output Features

- **SVP File**: Standard SVP format with proper headers
- **Statistics Window**: Detailed analysis of sound velocity data
- **Error Log**: Comprehensive error reporting
- **Export Options**: Save statistics and error logs

## Patching and Updates

### Creating Patches

1. **Build New Version**:
   ```bash
   python update_system.py build 2.1.0 "Fixed coordinate conversion bug"
   ```

2. **Create Patch Package**:
   ```bash
   python update_system.py package 2.1.0
   ```

3. **Apply Patch**:
   ```bash
   python update_system.py patch CSV_to_SVP_Converter_v2.1.0_Patch
   ```

### Version Management

- **Check Version**: `python update_system.py info`
- **Build Version**: `python update_system.py build <version> <description>`
- **Create Package**: `python update_system.py package <version>`
- **Apply Patch**: `python update_system.py patch <folder>`

## Technical Details

### Dependencies

- **Python 3.11+**
- **Tkinter** (built-in)
- **PyInstaller** (for building executables)

### Build Options

- **One File**: Single executable (larger, slower startup)
- **One Directory**: Multiple files (smaller, faster startup)
- **Windowed**: No console window (GUI only)
- **Console**: With console for debugging

### Error Handling

- **Format Detection**: Automatic CSV format recognition
- **Data Validation**: Range checking and type validation
- **Coordinate Conversion**: UTM to lat/lon with error handling
- **File Encoding**: Automatic encoding detection and fallback

## Distribution

### For End Users

1. **Copy Executable**: `dist/CSV_to_SVP_Converter.exe`
2. **Run Application**: Double-click executable
3. **No Installation**: Portable application

### For Developers

1. **Source Code**: All Python files included
2. **Build System**: Complete build and patch system
3. **Version Control**: JSON-based version tracking
4. **Documentation**: Comprehensive README and comments

## Troubleshooting

### Common Issues

1. **Executable Won't Run**:
   - Check Windows Defender/antivirus
   - Ensure all dependencies are included
   - Try running from command line for error messages

2. **Build Fails**:
   - Install PyInstaller: `pip install pyinstaller`
   - Check Python version compatibility
   - Verify all source files are present

3. **CSV Format Issues**:
   - Check file encoding (UTF-8 or Latin-1)
   - Verify header format matches supported types
   - Use error log to identify specific issues

### Debug Mode

For debugging, build with console:
```bash
python -m PyInstaller --onefile --console --name CSV_to_SVP_Converter csv_to_svp_gui.py
```

## Support

- **Author**: Keith Villarante
- **Project**: Seismic Fulmar
- **Version**: 2.0.0
- **Date**: 2025

## License

This application is developed for the Seismic Fulmar project. All rights reserved by Keith Villarante.

## Changelog

### Version 2.0.0
- Initial release with GUI interface
- UTM coordinate conversion (Zone 15N, WGS84)
- Comprehensive error handling
- Sound velocity statistics analysis
- Version management system
- Multiple CSV format support
- Export capabilities for statistics and error logs

