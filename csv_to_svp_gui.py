#!/usr/bin/env python3
"""
CSV to SVP Converter GUI
A Tkinter-based graphical interface for converting CSV files to SVP format.

Version: 2.0.0
Author: Keith Villarante
Date: 2025

Features:
- File selection dialogs
- UTM coordinate conversion (Zone 15N, WGS84)
- Progress indication
- Comprehensive error handling and user feedback
- Support for various CSV formats and header variations
- Sound velocity statistics analysis
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import sys
import math
from datetime import datetime

class CSVToSVPConverter:
    VERSION = "2.0.0"
    AUTHOR = "Dell (Seismic Fulmar Project)"
    
    def __init__(self, root):
        self.root = root
        self.root.title(f"CSV to SVP Converter v{self.VERSION} - GJE")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Variables
        self.input_file = tk.StringVar()
        self.output_file = tk.StringVar()
        self.utm_zone = tk.StringVar(value="15")
        self.northern_hemisphere = tk.BooleanVar(value=True)
        
        # Error log
        self.error_log = []
        
        self.setup_ui()
        
    def setup_ui(self):
        """Set up the user interface."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="CSV to SVP Converter", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 5))
        
        # Author info
        author_label = ttk.Label(main_frame, text="Good Job Everybody", 
                                font=("Arial", 10, "italic"))
        author_label.grid(row=1, column=0, columnspan=3, pady=(0, 20))
        
        # Input file selection
        ttk.Label(main_frame, text="Input CSV File:").grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.input_file, width=50).grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(5, 5))
        ttk.Button(main_frame, text="Browse", command=self.browse_input_file).grid(row=2, column=2, padx=(5, 0))
        
        # Output file selection
        ttk.Label(main_frame, text="Output SVP File:").grid(row=3, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_file, width=50).grid(row=3, column=1, sticky=(tk.W, tk.E), padx=(5, 5))
        ttk.Button(main_frame, text="Browse", command=self.browse_output_file).grid(row=3, column=2, padx=(5, 0))
        
        # UTM Zone settings
        utm_frame = ttk.LabelFrame(main_frame, text="UTM Coordinate Settings", padding="10")
        utm_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=20)
        utm_frame.columnconfigure(1, weight=1)
        
        ttk.Label(utm_frame, text="UTM Zone:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(utm_frame, textvariable=self.utm_zone, width=10).grid(row=0, column=1, sticky=tk.W, padx=(5, 0))
        
        ttk.Checkbutton(utm_frame, text="Northern Hemisphere", 
                       variable=self.northern_hemisphere).grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        # Convert button
        convert_button = ttk.Button(main_frame, text="Convert CSV to SVP", 
                                   command=self.convert_file, style="Accent.TButton")
        convert_button.grid(row=5, column=0, columnspan=3, pady=20)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # Status label
        self.status_label = ttk.Label(main_frame, text="Ready to convert", foreground="green")
        self.status_label.grid(row=7, column=0, columnspan=3, pady=5)
        
        # Log text area
        log_frame = ttk.LabelFrame(main_frame, text="Conversion Log", padding="5")
        log_frame.grid(row=8, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        self.log_text = tk.Text(log_frame, height=10, width=70)
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configure main frame grid weights
        main_frame.rowconfigure(8, weight=1)
        
    def browse_input_file(self):
        """Browse for input CSV file."""
        filename = filedialog.askopenfilename(
            title="Select CSV File",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            self.input_file.set(filename)
            # Auto-suggest output filename
            base_name = os.path.splitext(filename)[0]
            self.output_file.set(base_name + "_converted.svp")
            
    def browse_output_file(self):
        """Browse for output SVP file."""
        filename = filedialog.asksaveasfilename(
            title="Save SVP File As",
            defaultextension=".svp",
            filetypes=[("SVP files", "*.svp"), ("All files", "*.*")]
        )
        if filename:
            self.output_file.set(filename)
            
    def log_message(self, message):
        """Add message to log."""
        self.log_text.insert(tk.END, f"{datetime.now().strftime('%H:%M:%S')} - {message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def log_error(self, error_type, message, details=None):
        """Log an error with type and details."""
        error_entry = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'type': error_type,
            'message': message,
            'details': details
        }
        self.error_log.append(error_entry)
        self.log_message(f"ERROR [{error_type}]: {message}")
        if details:
            self.log_message(f"Details: {details}")
    
    def detect_csv_format(self, lines):
        """Detect CSV format and header structure."""
        if len(lines) < 2:
            raise ValueError("CSV file must have at least 2 lines")
        
        # Try to detect header structure
        header_line = lines[0].strip()
        column_line = lines[1].strip() if len(lines) > 1 else ""
        
        # Common header patterns
        header_patterns = {
            'standard': ['Zone', 'X', 'Y', 'DATE'],
            'alternative': ['zone', 'x', 'y', 'date'],
            'coordinates': ['Easting', 'Northing', 'Latitude', 'Longitude'],
            'simple': ['Depth', 'Sound Velocity', 'Temperature', 'Salinity']
        }
        
        detected_format = None
        header_info = {}
        
        # Check for standard format
        if any(pattern in header_line for pattern in header_patterns['standard']):
            detected_format = 'standard'
            header_info = self.parse_standard_header(header_line)
        elif any(pattern in header_line for pattern in header_patterns['alternative']):
            detected_format = 'alternative'
            header_info = self.parse_alternative_header(header_line)
        elif any(pattern in header_line for pattern in header_patterns['coordinates']):
            detected_format = 'coordinates'
            header_info = self.parse_coordinates_header(header_line)
        else:
            # Try to detect data format from column headers
            if 'Depth' in column_line and 'Sound Velocity' in column_line:
                detected_format = 'simple'
                header_info = self.parse_simple_header(header_line, column_line)
            else:
                raise ValueError("Unable to detect CSV format. Please check file structure.")
        
        return detected_format, header_info
    
    def parse_standard_header(self, header_line):
        """Parse standard header format."""
        parts = header_line.split(',')
        info = {}
        
        for i, part in enumerate(parts):
            part = part.strip()
            if part == 'Zone' and i + 1 < len(parts):
                info['zone'] = parts[i + 1].strip()
            elif part == 'X' and i + 1 < len(parts):
                info['x'] = parts[i + 1].strip()
            elif part == 'Y' and i + 1 < len(parts):
                info['y'] = parts[i + 1].strip()
            elif part == 'DATE' and i + 1 < len(parts):
                info['date'] = parts[i + 1].strip()
        
        return info
    
    def parse_alternative_header(self, header_line):
        """Parse alternative header format (lowercase)."""
        parts = header_line.split(',')
        info = {}
        
        for i, part in enumerate(parts):
            part = part.strip().lower()
            if part == 'zone' and i + 1 < len(parts):
                info['zone'] = parts[i + 1].strip()
            elif part == 'x' and i + 1 < len(parts):
                info['x'] = parts[i + 1].strip()
            elif part == 'y' and i + 1 < len(parts):
                info['y'] = parts[i + 1].strip()
            elif part == 'date' and i + 1 < len(parts):
                info['date'] = parts[i + 1].strip()
        
        return info
    
    def parse_coordinates_header(self, header_line):
        """Parse header with coordinate information."""
        parts = header_line.split(',')
        info = {}
        
        for i, part in enumerate(parts):
            part = part.strip()
            if 'easting' in part.lower() and i + 1 < len(parts):
                info['x'] = parts[i + 1].strip()
            elif 'northing' in part.lower() and i + 1 < len(parts):
                info['y'] = parts[i + 1].strip()
            elif 'latitude' in part.lower() and i + 1 < len(parts):
                info['lat'] = parts[i + 1].strip()
            elif 'longitude' in part.lower() and i + 1 < len(parts):
                info['lon'] = parts[i + 1].strip()
            elif 'date' in part.lower() and i + 1 < len(parts):
                info['date'] = parts[i + 1].strip()
        
        return info
    
    def parse_simple_header(self, header_line, column_line):
        """Parse simple header format."""
        info = {}
        
        # Try to extract any coordinate information from header
        if 'X' in header_line or 'x' in header_line:
            # Look for coordinate patterns
            import re
            x_match = re.search(r'[Xx][\s]*[:=]?[\s]*(\d+\.?\d*)', header_line)
            y_match = re.search(r'[Yy][\s]*[:=]?[\s]*(\d+\.?\d*)', header_line)
            
            if x_match:
                info['x'] = x_match.group(1)
            if y_match:
                info['y'] = y_match.group(1)
        
        # Try to extract date
        date_match = re.search(r'(\d{1,2}[/-]\d{1,2}[/-]\d{4})', header_line)
        if date_match:
            info['date'] = date_match.group(1)
        
        return info
    
    def validate_data_row(self, row_data, row_number):
        """Validate a data row and return cleaned data."""
        try:
            if len(row_data) < 4:
                raise ValueError(f"Row {row_number}: Insufficient columns (expected at least 4, got {len(row_data)})")
            
            # Try to parse depth
            try:
                depth = float(row_data[0])
            except (ValueError, IndexError):
                raise ValueError(f"Row {row_number}: Invalid depth value '{row_data[0] if row_data else 'None'}'")
            
            # Try to parse sound velocity
            try:
                sound_velocity = float(row_data[1])
            except (ValueError, IndexError):
                raise ValueError(f"Row {row_number}: Invalid sound velocity value '{row_data[1] if len(row_data) > 1 else 'None'}'")
            
            # Try to parse temperature
            try:
                temperature = float(row_data[2])
            except (ValueError, IndexError):
                raise ValueError(f"Row {row_number}: Invalid temperature value '{row_data[2] if len(row_data) > 2 else 'None'}'")
            
            # Try to parse salinity
            try:
                salinity = float(row_data[3])
            except (ValueError, IndexError):
                raise ValueError(f"Row {row_number}: Invalid salinity value '{row_data[3] if len(row_data) > 3 else 'None'}'")
            
            # Validate reasonable ranges
            if depth < 0 or depth > 10000:
                self.log_error("WARNING", f"Row {row_number}: Depth {depth}m seems unusual", "Depth should typically be 0-10000m")
            
            if sound_velocity < 1400 or sound_velocity > 1600:
                self.log_error("WARNING", f"Row {row_number}: Sound velocity {sound_velocity} m/s seems unusual", "Typical range is 1400-1600 m/s")
            
            if temperature < -2 or temperature > 40:
                self.log_error("WARNING", f"Row {row_number}: Temperature {temperature}°C seems unusual", "Typical range is -2 to 40°C")
            
            if salinity < 0 or salinity > 50:
                self.log_error("WARNING", f"Row {row_number}: Salinity {salinity} PSU seems unusual", "Typical range is 0-50 PSU")
            
            return {
                'depth': depth,
                'sound_velocity': sound_velocity,
                'temperature': temperature,
                'salinity': salinity
            }
            
        except Exception as e:
            self.log_error("DATA_VALIDATION", f"Row {row_number} validation failed: {str(e)}")
            return None
        
    def utm_to_latlon(self, easting, northing, zone=15, northern=True):
        """Convert UTM coordinates to latitude and longitude."""
        # WGS84 ellipsoid parameters
        a = 6378137.0  # Semi-major axis
        f = 1/298.257223563  # Flattening
        e2 = 2*f - f*f  # First eccentricity squared
        e1 = (1 - math.sqrt(1 - e2)) / (1 + math.sqrt(1 - e2))  # Second eccentricity
        
        # UTM parameters
        k0 = 0.9996  # Scale factor
        E0 = 500000  # False easting
        N0 = 0 if northern else 10000000  # False northing
        
        # Remove false easting and northing
        x = easting - E0
        y = northing - N0
        
        # Calculate meridian arc
        M = y / k0
        
        # Calculate mu
        mu = M / (a * (1 - e2/4 - 3*e2*e2/64 - 5*e2*e2*e2/256))
        
        # Calculate latitude
        lat_rad = (mu + (3*e1/2 - 27*e1*e1*e1/32)*math.sin(2*mu) + 
                   (21*e1*e1/16 - 55*e1*e1*e1*e1/32)*math.sin(4*mu) + 
                   (151*e1*e1*e1/96)*math.sin(6*mu))
        
        # Calculate longitude
        lon0 = (zone - 1)*6 - 180 + 3  # Central meridian
        lon_rad = math.radians(lon0) + (x / (k0 * a * math.cos(lat_rad))) / (1 - e2*math.sin(lat_rad)*math.sin(lat_rad))
        
        # Convert to degrees
        lat_deg = math.degrees(lat_rad)
        lon_deg = math.degrees(lon_rad)
        
        return lat_deg, lon_deg
        
    def format_coordinates(self, lat_deg, lon_deg):
        """Format decimal degrees to degrees, minutes, seconds format."""
        # Latitude
        lat_abs = abs(lat_deg)
        lat_deg_int = int(lat_abs)
        lat_min_float = (lat_abs - lat_deg_int) * 60
        lat_min_int = int(lat_min_float)
        lat_sec = (lat_min_float - lat_min_int) * 60
        lat_hemisphere = "N" if lat_deg >= 0 else "S"
        
        # Longitude
        lon_abs = abs(lon_deg)
        lon_deg_int = int(lon_abs)
        lon_min_float = (lon_abs - lon_deg_int) * 60
        lon_min_int = int(lon_min_float)
        lon_sec = (lon_min_float - lon_min_int) * 60
        lon_hemisphere = "E" if lon_deg >= 0 else "W"
        
        lat_str = f"{lat_deg_int},{lat_min_int:02d},{lat_sec:05.2f}{lat_hemisphere}"
        lon_str = f"{lon_deg_int},{lon_min_int:02d},{lon_sec:05.2f}{lon_hemisphere}"
        
        return lat_str, lon_str
    
    def show_statistics_window(self, sv_8m, sv_10m, water_column_stats, data_count):
        """Display statistics in a separate window."""
        stats_window = tk.Toplevel(self.root)
        stats_window.title("Sound Velocity Statistics")
        stats_window.geometry("500x400")
        stats_window.resizable(True, True)
        
        # Make it modal
        stats_window.transient(self.root)
        stats_window.grab_set()
        
        # Main frame
        main_frame = ttk.Frame(stats_window, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Sound Velocity Profile Statistics", 
                               font=("Arial", 14, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Statistics text area
        stats_text = tk.Text(main_frame, height=15, width=60, wrap=tk.WORD)
        stats_scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=stats_text.yview)
        stats_text.configure(yscrollcommand=stats_scrollbar.set)
        
        # Create statistics content
        stats_content = "=== SOUND VELOCITY PROFILE STATISTICS ===\n"
        stats_content += f"Generated by: {self.AUTHOR}\n"
        stats_content += f"Application: CSV to SVP Converter v{self.VERSION}\n"
        stats_content += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        stats_content += f"Total Data Points: {data_count}\n\n"
        
        stats_content += "=== DEPTH-SPECIFIC SOUND VELOCITY ===\n"
        if sv_8m:
            stats_content += f"Sound velocity at 8m: {sv_8m:.2f} m/s\n"
        else:
            stats_content += "Sound velocity at 8m: No data point found\n"
            
        if sv_10m:
            stats_content += f"Sound velocity at 10m: {sv_10m:.2f} m/s\n"
        else:
            stats_content += "Sound velocity at 10m: No data point found\n"
        
        if water_column_stats:
            stats_content += "\n=== WATER COLUMN STATISTICS ===\n"
            
            # Sound velocity stats
            sv_stats = water_column_stats['sound_velocity']
            stats_content += f"\nSOUND VELOCITY:\n"
            stats_content += f"  Minimum: {sv_stats['min']:.2f} m/s\n"
            stats_content += f"  Maximum: {sv_stats['max']:.2f} m/s\n"
            stats_content += f"  Average: {sv_stats['avg']:.2f} m/s\n"
            stats_content += f"  Range: {sv_stats['max'] - sv_stats['min']:.2f} m/s\n"
            
            # Temperature stats
            temp_stats = water_column_stats['temperature']
            stats_content += f"\nTEMPERATURE:\n"
            stats_content += f"  Minimum: {temp_stats['min']:.2f} °C\n"
            stats_content += f"  Maximum: {temp_stats['max']:.2f} °C\n"
            stats_content += f"  Average: {temp_stats['avg']:.2f} °C\n"
            stats_content += f"  Range: {temp_stats['max'] - temp_stats['min']:.2f} °C\n"
            
            # Salinity stats
            sal_stats = water_column_stats['salinity']
            stats_content += f"\nSALINITY:\n"
            stats_content += f"  Minimum: {sal_stats['min']:.2f} PSU\n"
            stats_content += f"  Maximum: {sal_stats['max']:.2f} PSU\n"
            stats_content += f"  Average: {sal_stats['avg']:.2f} PSU\n"
            stats_content += f"  Range: {sal_stats['max'] - sal_stats['min']:.2f} PSU\n"
        
        stats_content += "\n=== CONVERSION COMPLETED ==="
        
        # Insert content and configure
        stats_text.insert(tk.END, stats_content)
        stats_text.config(state=tk.DISABLED)  # Make read-only
        
        # Pack text area and scrollbar
        stats_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        stats_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Buttons frame
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X, pady=(20, 0))
        
        # Save statistics button
        def save_statistics():
            filename = filedialog.asksaveasfilename(
                title="Save Statistics As",
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(stats_content)
                messagebox.showinfo("Success", f"Statistics saved to {filename}")
        
        ttk.Button(buttons_frame, text="Save Statistics", command=save_statistics).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="View Error Log", command=lambda: self.show_error_log()).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="Close", command=stats_window.destroy).pack(side=tk.RIGHT)
        
        # Center the window
        stats_window.update_idletasks()
        x = (stats_window.winfo_screenwidth() // 2) - (stats_window.winfo_width() // 2)
        y = (stats_window.winfo_screenheight() // 2) - (stats_window.winfo_height() // 2)
        stats_window.geometry(f"+{x}+{y}")
    
    def show_error_log(self):
        """Display error log in a separate window."""
        if not self.error_log:
            messagebox.showinfo("Error Log", "No errors or warnings were encountered during conversion.")
            return
        
        error_window = tk.Toplevel(self.root)
        error_window.title("Error Log")
        error_window.geometry("700x500")
        error_window.resizable(True, True)
        
        # Make it modal
        error_window.transient(self.root)
        error_window.grab_set()
        
        # Main frame
        main_frame = ttk.Frame(error_window, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text=f"Error Log - {len(self.error_log)} entries", 
                               font=("Arial", 14, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Error log text area
        error_text = tk.Text(main_frame, height=20, width=80, wrap=tk.WORD)
        error_scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=error_text.yview)
        error_text.configure(yscrollcommand=error_scrollbar.set)
        
        # Create error log content
        error_content = f"=== ERROR LOG - CSV to SVP Converter v{self.VERSION} ===\n"
        error_content += f"Author: {self.AUTHOR}\n"
        error_content += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        error_content += f"Total entries: {len(self.error_log)}\n\n"
        
        for i, error in enumerate(self.error_log, 1):
            error_content += f"--- Entry {i} ---\n"
            error_content += f"Timestamp: {error['timestamp']}\n"
            error_content += f"Type: {error['type']}\n"
            error_content += f"Message: {error['message']}\n"
            if error['details']:
                error_content += f"Details: {error['details']}\n"
            error_content += "\n"
        
        error_content += "=== END OF ERROR LOG ==="
        
        # Insert content and configure
        error_text.insert(tk.END, error_content)
        error_text.config(state=tk.DISABLED)  # Make read-only
        
        # Pack text area and scrollbar
        error_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        error_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Buttons frame
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X, pady=(20, 0))
        
        # Save error log button
        def save_error_log():
            filename = filedialog.asksaveasfilename(
                title="Save Error Log As",
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(error_content)
                messagebox.showinfo("Success", f"Error log saved to {filename}")
        
        ttk.Button(buttons_frame, text="Save Error Log", command=save_error_log).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(buttons_frame, text="Close", command=error_window.destroy).pack(side=tk.RIGHT)
        
        # Center the window
        error_window.update_idletasks()
        x = (error_window.winfo_screenwidth() // 2) - (error_window.winfo_width() // 2)
        y = (error_window.winfo_screenheight() // 2) - (error_window.winfo_height() // 2)
        error_window.geometry(f"+{x}+{y}")
        
    def parse_csv_header(self, header_line):
        """Parse the header line to extract zone, coordinates, and date information."""
        parts = header_line.strip().split(',')
        zone = None
        x_coord = None
        y_coord = None
        date = None
        
        for i, part in enumerate(parts):
            if part == 'Zone' and i + 1 < len(parts):
                zone = parts[i + 1]
            elif part == 'X' and i + 1 < len(parts):
                x_coord = parts[i + 1]
            elif part == 'Y' and i + 1 < len(parts):
                y_coord = parts[i + 1]
            elif part == 'DATE' and i + 1 < len(parts):
                date = parts[i + 1]
        
        return zone, x_coord, y_coord, date
        
    def format_date(self, date_str):
        """Convert date from MM/DD/YYYY to DD/MM/YYYY format."""
        try:
            if date_str:
                date_obj = datetime.strptime(date_str, "%m/%d/%Y")
                return date_obj.strftime("%d/%m/%Y")
        except ValueError:
            pass
        return "18/09/2025"  # Default fallback
        
    def find_sound_velocity_at_depth(self, data_points, target_depth, tolerance=0.5):
        """Find sound velocity at a specific depth with tolerance."""
        closest_point = None
        min_diff = float('inf')
        
        for point in data_points:
            depth_diff = abs(point['depth'] - target_depth)
            if depth_diff < min_diff and depth_diff <= tolerance:
                min_diff = depth_diff
                closest_point = point
                
        return closest_point['sound_velocity'] if closest_point else None
    
    def calculate_water_column_stats(self, data_points):
        """Calculate statistics for the entire water column."""
        if not data_points:
            return None
            
        sound_velocities = [point['sound_velocity'] for point in data_points]
        temperatures = [point['temperature'] for point in data_points]
        salinities = [point['salinity'] for point in data_points]
        
        return {
            'sound_velocity': {
                'min': min(sound_velocities),
                'max': max(sound_velocities),
                'avg': sum(sound_velocities) / len(sound_velocities),
                'count': len(sound_velocities)
            },
            'temperature': {
                'min': min(temperatures),
                'max': max(temperatures),
                'avg': sum(temperatures) / len(temperatures)
            },
            'salinity': {
                'min': min(salinities),
                'max': max(salinities),
                'avg': sum(salinities) / len(salinities)
            }
        }
    
    def convert_file(self):
        """Convert CSV file to SVP format."""
        if not self.input_file.get():
            messagebox.showerror("Error", "Please select an input CSV file.")
            return
            
        if not self.output_file.get():
            messagebox.showerror("Error", "Please specify an output SVP file.")
            return
            
        try:
            self.progress.start()
            self.status_label.config(text="Converting...", foreground="blue")
            self.log_text.delete(1.0, tk.END)
            self.error_log.clear()  # Clear previous error log
            
            self.log_message(f"CSV to SVP Converter v{self.VERSION}")
            self.log_message("Starting conversion...")
            self.log_message(f"Input file: {self.input_file.get()}")
            self.log_message(f"Output file: {self.output_file.get()}")
            
            # Read CSV file with error handling
            try:
                with open(self.input_file.get(), 'r', encoding='utf-8') as csv_file:
                    lines = csv_file.readlines()
            except UnicodeDecodeError:
                # Try with different encoding
                try:
                    with open(self.input_file.get(), 'r', encoding='latin-1') as csv_file:
                        lines = csv_file.readlines()
                    self.log_error("WARNING", "File encoding issue detected", "Used latin-1 encoding instead of utf-8")
                except Exception as e:
                    raise ValueError(f"Unable to read file: {str(e)}")
            
            if len(lines) < 2:
                raise ValueError("CSV file must have at least a header and one data row")
            
            self.log_message(f"Read {len(lines)} lines from CSV file")
            
            # Detect CSV format
            try:
                detected_format, header_info = self.detect_csv_format(lines)
                self.log_message(f"Detected CSV format: {detected_format}")
                self.log_message(f"Header info: {header_info}")
            except Exception as e:
                self.log_error("FORMAT_DETECTION", f"Failed to detect CSV format: {str(e)}")
                raise
            
            # Extract coordinates and date from header info
            x_coord = header_info.get('x', '0')
            y_coord = header_info.get('y', '0')
            date = header_info.get('date', '')
            zone = header_info.get('zone', '15')
            
            self.log_message(f"Extracted - Zone: {zone}, X: {x_coord}, Y: {y_coord}, Date: {date}")
            
            # Convert coordinates
            try:
                easting = float(x_coord) if x_coord else 0
                northing = float(y_coord) if y_coord else 0
                zone_num = int(zone) if zone else int(self.utm_zone.get())
                
                if easting == 0 and northing == 0:
                    self.log_error("WARNING", "No coordinates found in header", "Using fallback coordinates")
                    lat_str, lon_str = "26,27,09.36N", "93,05,22.98W"
                else:
                    lat_deg, lon_deg = self.utm_to_latlon(easting, northing, zone_num, self.northern_hemisphere.get())
                    lat_str, lon_str = self.format_coordinates(lat_deg, lon_deg)
                    self.log_message(f"Converted coordinates: {lat_str}, {lon_str}")
                
            except (ValueError, TypeError) as e:
                self.log_error("COORDINATE_CONVERSION", f"Coordinate conversion failed: {e}")
                lat_str, lon_str = "26,27,09.36N", "93,05,22.98W"  # Fallback
                self.log_message(f"Using fallback coordinates: {lat_str}, {lon_str}")
            
            # Format date
            formatted_date = self.format_date(date)
            self.log_message(f"Formatted date: {formatted_date}")
            
            # Collect data points for analysis with validation
            data_points = []
            data_count = 0
            skipped_rows = 0
            
            # Determine data start row based on format
            data_start_row = 2 if detected_format in ['standard', 'alternative', 'coordinates'] else 1
            
            self.log_message(f"Processing data starting from row {data_start_row + 1}")
            
            for i, line in enumerate(lines[data_start_row:], start=data_start_row + 1):
                if line.strip():
                    parts = line.strip().split(',')
                    
                    # Validate and clean data row
                    validated_data = self.validate_data_row(parts, i)
                    if validated_data:
                        data_points.append(validated_data)
                        data_count += 1
                    else:
                        skipped_rows += 1
                        
                    if data_count % 1000 == 0:
                        self.log_message(f"Processed {data_count} valid data points...")
            
            if skipped_rows > 0:
                self.log_error("WARNING", f"Skipped {skipped_rows} invalid rows", "Check log for details")
            
            self.log_message(f"Collected {data_count} valid data points for analysis")
            
            if data_count == 0:
                raise ValueError("No valid data points found in CSV file")
            
            # Calculate sound velocity statistics
            sv_8m = self.find_sound_velocity_at_depth(data_points, 8.0)
            sv_10m = self.find_sound_velocity_at_depth(data_points, 10.0)
            water_column_stats = self.calculate_water_column_stats(data_points)
            
            # Log statistics
            if sv_8m:
                self.log_message(f"Sound velocity at 8m: {sv_8m:.2f} m/s")
            else:
                self.log_message("No data point found at 8m depth")
                
            if sv_10m:
                self.log_message(f"Sound velocity at 10m: {sv_10m:.2f} m/s")
            else:
                self.log_message("No data point found at 10m depth")
            
            if water_column_stats:
                sv_stats = water_column_stats['sound_velocity']
                self.log_message(f"Water column sound velocity - Min: {sv_stats['min']:.2f}, Max: {sv_stats['max']:.2f}, Avg: {sv_stats['avg']:.2f} m/s")
            
            # Write SVP file
            with open(self.output_file.get(), 'w', encoding='utf-8') as svp_file:
                # Write header
                svp_file.write(f"Latitude\t{lat_str}\t\t\n")
                svp_file.write(f"Longitude\t{lon_str}\t\t\n")
                svp_file.write(f"Date\t{formatted_date}\t\t\n")
                svp_file.write(f"Time\t18:28\t\t\n")
                svp_file.write(f"Description\tValeport uvSVX\t\t\n")
                
                # Process data rows
                for point in data_points:
                    depth_int = round(point['depth'])
                    svp_file.write(f"{depth_int}\t{point['sound_velocity']:.2f}\t{point['temperature']:.2f}\t{point['salinity']:.2f}\n")
            
            self.log_message(f"Conversion completed successfully!")
            self.log_message(f"Converted {data_count} data points.")
            
            if self.error_log:
                self.log_message(f"Encountered {len(self.error_log)} warnings/errors during processing")
            
            self.status_label.config(text="Conversion completed successfully!", foreground="green")
            
            # Show statistics in separate window
            self.show_statistics_window(sv_8m, sv_10m, water_column_stats, data_count)
            
        except Exception as e:
            error_msg = f"Error during conversion: {str(e)}"
            self.log_error("CONVERSION_ERROR", error_msg)
            self.status_label.config(text="Conversion failed", foreground="red")
            messagebox.showerror("Error", error_msg)
            
        finally:
            self.progress.stop()

def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = CSVToSVPConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()
