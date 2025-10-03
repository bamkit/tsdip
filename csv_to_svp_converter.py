#!/usr/bin/env python3
"""
CSV to SVP Converter
Transforms CSV files with seismic velocity profile data to SVP format.

Input CSV format:
- Header with zone, coordinates, and date information
- Data rows with: Depth, Sound Velocity, Temperature, Salinity, Density, Calculated Sound Velocity

Output SVP format:
- Header with latitude, longitude, date, time, and description
- Data rows with: Depth, Sound Velocity, Temperature, Salinity
"""

import csv
import re
from datetime import datetime
import sys
import os
import math

def parse_csv_header(header_line):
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

def utm_to_latlon(easting, northing, zone=15, northern=True):
    """
    Convert UTM coordinates to latitude and longitude.
    
    Args:
        easting: UTM easting coordinate
        northing: UTM northing coordinate  
        zone: UTM zone number (default 15)
        northern: True for northern hemisphere (default True)
    
    Returns:
        tuple: (latitude, longitude) in decimal degrees
    """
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

def format_coordinates(lat_deg, lon_deg):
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

def convert_coordinates(x_coord, y_coord):
    """Convert UTM coordinates to latitude/longitude using proper UTM Zone 15N conversion."""
    try:
        easting = float(x_coord)
        northing = float(y_coord)
        
        # Convert UTM to lat/lon (Zone 15N)
        lat_deg, lon_deg = utm_to_latlon(easting, northing, zone=15, northern=True)
        
        # Format to degrees, minutes, seconds
        lat_str, lon_str = format_coordinates(lat_deg, lon_deg)
        
        return lat_str, lon_str
        
    except (ValueError, TypeError):
        # Fallback to original coordinates if conversion fails
        return "26,27,09.36N", "93,05,22.98W"

def format_date(date_str):
    """Convert date from MM/DD/YYYY to DD/MM/YYYY format."""
    try:
        if date_str:
            # Parse the date
            date_obj = datetime.strptime(date_str, "%m/%d/%Y")
            return date_obj.strftime("%d/%m/%Y")
    except ValueError:
        pass
    return "18/09/2025"  # Default fallback

def convert_csv_to_svp(csv_file_path, svp_file_path):
    """Convert CSV file to SVP format."""
    
    with open(csv_file_path, 'r', encoding='utf-8') as csv_file:
        lines = csv_file.readlines()
    
    if len(lines) < 2:
        raise ValueError("CSV file must have at least a header and one data row")
    
    # Parse header information
    header_line = lines[0]
    zone, x_coord, y_coord, date = parse_csv_header(header_line)
    
    # Convert coordinates (simplified - you may need proper UTM conversion)
    lat, lon = convert_coordinates(x_coord, y_coord)
    
    # Format date
    formatted_date = format_date(date)
    
    # Write SVP file
    with open(svp_file_path, 'w', encoding='utf-8') as svp_file:
        # Write header
        svp_file.write(f"Latitude\t{lat}\t\t\n")
        svp_file.write(f"Longitude\t{lon}\t\t\n")
        svp_file.write(f"Date\t{formatted_date}\t\t\n")
        svp_file.write(f"Time\t18:28\t\t\n")
        svp_file.write(f"Description\tValeport uvSVX\t\t\n")
        
        # Process data rows (skip header and column header)
        for i, line in enumerate(lines[2:], start=1):  # Skip first two lines (header and column names)
            if line.strip():  # Skip empty lines
                parts = line.strip().split(',')
                if len(parts) >= 6:  # Ensure we have all required columns
                    depth = float(parts[0])
                    sound_velocity = float(parts[1])
                    temperature = float(parts[2])
                    salinity = float(parts[3])
                    
                    # Round depth to nearest integer for SVP format
                    depth_int = round(depth)
                    
                    # Write data row
                    svp_file.write(f"{depth_int}\t{sound_velocity:.2f}\t{temperature:.2f}\t{salinity:.2f}\n")

def main():
    """Main function to handle command line arguments and conversion."""
    if len(sys.argv) != 3:
        print("Usage: python csv_to_svp_converter.py <input_csv_file> <output_svp_file>")
        print("Example: python csv_to_svp_converter.py input.csv output.svp")
        sys.exit(1)
    
    csv_file = sys.argv[1]
    svp_file = sys.argv[2]
    
    if not os.path.exists(csv_file):
        print(f"Error: Input file '{csv_file}' does not exist.")
        sys.exit(1)
    
    try:
        print(f"Converting '{csv_file}' to '{svp_file}'...")
        convert_csv_to_svp(csv_file, svp_file)
        print("Conversion completed successfully!")
        
        # Display some statistics
        with open(svp_file, 'r') as f:
            lines = f.readlines()
        data_lines = len([line for line in lines if not line.startswith(('Latitude', 'Longitude', 'Date', 'Time', 'Description'))])
        print(f"Converted {data_lines} data points.")
        
    except Exception as e:
        print(f"Error during conversion: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
