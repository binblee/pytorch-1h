#!/usr/bin/env python3
"""
Script to detect MPS GPU information and save it to a file.
"""

import torch
import subprocess
import json
import os

def get_mps_info():
    """Get MPS GPU information."""
    info = {}

    # Basic MPS availability
    info['mps_available'] = torch.backends.mps.is_available()
    info['mps_built'] = torch.backends.mps.is_built()

    # Number of MPS devices
    if info['mps_available']:
        info['mps_device_count'] = torch.mps.device_count()
    else:
        info['mps_device_count'] = 0

    # System hardware information
    try:
        # Get general hardware info
        hw_result = subprocess.run(['system_profiler', 'SPHardwareDataType'],
                                 capture_output=True, text=True, timeout=10)
        hw_lines = hw_result.stdout.splitlines()

        # Find chip/processor info
        for line in hw_lines:
            if 'Chip:' in line or 'Processor:' in line:
                info['chip_info'] = line.strip()
                break

        # Get display/GPU specific info
        gpu_result = subprocess.run(['system_profiler', 'SPDisplaysDataType'],
                                  capture_output=True, text=True, timeout=10)
        gpu_lines = gpu_result.stdout.splitlines()

        # Find GPU core count and Metal info
        for line in gpu_lines:
            if 'Total Number of Cores:' in line:
                info['gpu_cores'] = line.strip()
            elif 'Metal Support:' in line:
                info['metal_support'] = line.strip()

    except subprocess.TimeoutExpired:
        info['system_info_error'] = 'Timeout getting system information'
    except Exception as e:
        info['system_info_error'] = f'Error getting system information: {str(e)}'

    return info

def save_mps_info_to_file(info, filename='mps_info.json'):
    """Save MPS information to a JSON file."""
    try:
        with open(filename, 'w') as f:
            json.dump(info, f, indent=2)
        print(f"MPS information saved to {filename}")
        return True
    except Exception as e:
        print(f"Error saving to file: {e}")
        return False

def main():
    """Main function to detect and save MPS information."""
    print("Detecting MPS GPU information...")

    # Get MPS information
    mps_info = get_mps_info()

    # Display information
    print("\n=== MPS Information ===")
    for key, value in mps_info.items():
        print(f"{key}: {value}")

    # Save to file
    print("\nSaving information to file...")
    if save_mps_info_to_file(mps_info):
        print("Done!")
    else:
        print("Failed to save information to file.")

if __name__ == "__main__":
    main()