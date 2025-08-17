#!/usr/bin/env python3
"""
NVMe SSD Health Status Checker

This program uses the nvme CLI utility to check the health status of NVMe SSDs.
It provides comprehensive health monitoring including SMART data, temperature,
wear leveling, and overall device health.

Requirements:
- nvme-cli package installed (sudo apt install nvme-cli)
- Root privileges for some operations
"""

import subprocess
import json
import sys
import argparse
import re
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class HealthStatus(Enum):
    HEALTHY = "HEALTHY"
    WARNING = "WARNING"
    CRITICAL = "CRITICAL"
    UNKNOWN = "UNKNOWN"


@dataclass
class NVMeDevice:
    device_path: str
    model: str
    serial: str
    firmware: str
    capacity: str


@dataclass
class HealthData:
    device: NVMeDevice
    temperature: int
    available_spare: int
    available_spare_threshold: int
    percentage_used: int
    data_units_read: int
    data_units_written: int
    host_read_commands: int
    host_write_commands: int
    controller_busy_time: int
    power_cycles: int
    power_on_hours: int
    unsafe_shutdowns: int
    media_errors: int
    error_log_entries: int
    critical_warning: int
    overall_status: HealthStatus


class NVMeHealthChecker:
    def __init__(self):
        self.check_nvme_cli_availability()
    
    def check_nvme_cli_availability(self) -> None:
        """Check if nvme CLI utility is available."""
        try:
            subprocess.run(['nvme', '--version'], 
                         capture_output=True, check=True, text=True)
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("Error: nvme CLI utility not found.")
            print("Please install it using: sudo apt install nvme-cli")
            sys.exit(1)
    
    def get_nvme_devices(self) -> List[NVMeDevice]:
        """Get list of available NVMe devices."""
        devices = []
        try:
            result = subprocess.run(['nvme', 'list', '-o', 'json'], 
                                  capture_output=True, check=True, text=True)
            data = json.loads(result.stdout)
            
            for device_info in data.get('Devices', []):
                device = NVMeDevice(
                    device_path=device_info.get('DevicePath', ''),
                    model=device_info.get('ModelNumber', '').strip(),
                    serial=device_info.get('SerialNumber', '').strip(),
                    firmware=device_info.get('Firmware', '').strip(),
                    capacity=device_info.get('UsedBytes', 'Unknown')
                )
                devices.append(device)
                
        except subprocess.CalledProcessError as e:
            print(f"Error listing NVMe devices: {e}")
        except json.JSONDecodeError as e:
            print(f"Error parsing device list: {e}")
            
        return devices
    
    def get_smart_data(self, device_path: str) -> Optional[Dict]:
        """Get SMART data for a specific NVMe device."""
        try:
            result = subprocess.run(['nvme', 'smart-log', device_path, '-o', 'json'],
                                  capture_output=True, check=True, text=True)
            return json.loads(result.stdout)
        except subprocess.CalledProcessError as e:
            print(f"Error getting SMART data for {device_path}: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing SMART data: {e}")
            return None
    
    def get_device_info(self, device_path: str) -> Optional[Dict]:
        """Get detailed device information."""
        try:
            result = subprocess.run(['nvme', 'id-ctrl', device_path, '-o', 'json'],
                                  capture_output=True, check=True, text=True)
            return json.loads(result.stdout)
        except subprocess.CalledProcessError as e:
            print(f"Error getting device info for {device_path}: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing device info: {e}")
            return None
    
    def analyze_health_status(self, smart_data: Dict) -> HealthStatus:
        """Analyze SMART data to determine overall health status."""
        critical_warning = smart_data.get('critical_warning', 0)
        temperature = smart_data.get('temperature', 0)
        available_spare = smart_data.get('avail_spare', 100)
        available_spare_threshold = smart_data.get('spare_thresh', 10)
        percentage_used = smart_data.get('percent_used', 0)
        media_errors = smart_data.get('media_errors', 0)
        
        if critical_warning > 0:
            return HealthStatus.CRITICAL
        
        if media_errors > 0:
            return HealthStatus.CRITICAL
            
        if available_spare <= available_spare_threshold:
            return HealthStatus.CRITICAL
        
        if temperature > 70:  # Temperature above 70°C
            return HealthStatus.WARNING
            
        if percentage_used > 80:  # More than 80% wear
            return HealthStatus.WARNING
            
        if available_spare < available_spare_threshold + 10:
            return HealthStatus.WARNING
        
        return HealthStatus.HEALTHY
    
    def get_health_data(self, device: NVMeDevice) -> Optional[HealthData]:
        """Get comprehensive health data for a device."""
        smart_data = self.get_smart_data(device.device_path)
        if not smart_data:
            return None
        
        overall_status = self.analyze_health_status(smart_data)
        
        return HealthData(
            device=device,
            temperature=smart_data.get('temperature', 0),
            available_spare=smart_data.get('avail_spare', 0),
            available_spare_threshold=smart_data.get('spare_thresh', 0),
            percentage_used=smart_data.get('percent_used', 0),
            data_units_read=smart_data.get('data_units_read', 0),
            data_units_written=smart_data.get('data_units_written', 0),
            host_read_commands=smart_data.get('host_reads', 0),
            host_write_commands=smart_data.get('host_writes', 0),
            controller_busy_time=smart_data.get('ctrl_busy_time', 0),
            power_cycles=smart_data.get('power_cycles', 0),
            power_on_hours=smart_data.get('power_on_hours', 0),
            unsafe_shutdowns=smart_data.get('unsafe_shutdowns', 0),
            media_errors=smart_data.get('media_errors', 0),
            error_log_entries=smart_data.get('num_err_log_entries', 0),
            critical_warning=smart_data.get('critical_warning', 0),
            overall_status=overall_status
        )
    
    def format_bytes(self, bytes_value: int) -> str:
        """Format bytes into human readable format."""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB', 'PB']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.2f} {unit}"
            bytes_value /= 1024.0
        return f"{bytes_value:.2f} EB"
    
    def print_health_report(self, health_data: HealthData, detailed: bool = False) -> None:
        """Print formatted health report."""
        device = health_data.device
        status_color = {
            HealthStatus.HEALTHY: '\033[92m',    # Green
            HealthStatus.WARNING: '\033[93m',    # Yellow
            HealthStatus.CRITICAL: '\033[91m',   # Red
            HealthStatus.UNKNOWN: '\033[94m'     # Blue
        }
        reset_color = '\033[0m'
        
        print(f"\n{'='*60}")
        print(f"NVMe Device Health Report")
        print(f"{'='*60}")
        print(f"Device: {device.device_path}")
        print(f"Model: {device.model}")
        print(f"Serial: {device.serial}")
        print(f"Firmware: {device.firmware}")
        
        status_str = health_data.overall_status.value
        color = status_color.get(health_data.overall_status, '')
        print(f"Overall Status: {color}{status_str}{reset_color}")
        
        print(f"\n{'='*60}")
        print(f"Health Metrics")
        print(f"{'='*60}")
        print(f"Temperature: {health_data.temperature}°C")
        print(f"Available Spare: {health_data.available_spare}%")
        print(f"Available Spare Threshold: {health_data.available_spare_threshold}%")
        print(f"Percentage Used: {health_data.percentage_used}%")
        print(f"Media Errors: {health_data.media_errors}")
        print(f"Critical Warning: {health_data.critical_warning}")
        
        if detailed:
            print(f"\n{'='*60}")
            print(f"Detailed Statistics")
            print(f"{'='*60}")
            print(f"Data Units Read: {health_data.data_units_read:,}")
            print(f"Data Units Written: {health_data.data_units_written:,}")
            print(f"Host Read Commands: {health_data.host_read_commands:,}")
            print(f"Host Write Commands: {health_data.host_write_commands:,}")
            print(f"Controller Busy Time: {health_data.controller_busy_time:,}")
            print(f"Power Cycles: {health_data.power_cycles:,}")
            print(f"Power On Hours: {health_data.power_on_hours:,}")
            print(f"Unsafe Shutdowns: {health_data.unsafe_shutdowns:,}")
            print(f"Error Log Entries: {health_data.error_log_entries:,}")
        
        print(f"\n{'='*60}")
        print(f"Recommendations")
        print(f"{'='*60}")
        
        if health_data.overall_status == HealthStatus.CRITICAL:
            print("⚠️  CRITICAL: Immediate attention required!")
            if health_data.media_errors > 0:
                print("   - Media errors detected. Consider backing up data immediately.")
            if health_data.available_spare <= health_data.available_spare_threshold:
                print("   - Available spare capacity is critically low.")
            if health_data.critical_warning > 0:
                print("   - Critical warning flags are set. Check device status.")
                
        elif health_data.overall_status == HealthStatus.WARNING:
            print("⚠️  WARNING: Monitor closely")
            if health_data.temperature > 70:
                print("   - Temperature is high. Check cooling.")
            if health_data.percentage_used > 80:
                print("   - High wear level. Consider replacement planning.")
            if health_data.available_spare < health_data.available_spare_threshold + 10:
                print("   - Available spare is getting low.")
                
        else:
            print("✅ Device appears healthy. Continue regular monitoring.")
    
    def check_all_devices(self, detailed: bool = False) -> List[HealthData]:
        """Check health status of all NVMe devices."""
        devices = self.get_nvme_devices()
        health_reports = []
        
        if not devices:
            print("No NVMe devices found.")
            return health_reports
        
        for device in devices:
            health_data = self.get_health_data(device)
            if health_data:
                health_reports.append(health_data)
                self.print_health_report(health_data, detailed)
            else:
                print(f"Failed to get health data for {device.device_path}")
        
        return health_reports
    
    def check_specific_device(self, device_path: str, detailed: bool = False) -> Optional[HealthData]:
        """Check health status of a specific device."""
        devices = self.get_nvme_devices()
        target_device = None
        
        for device in devices:
            if device.device_path == device_path:
                target_device = device
                break
        
        if not target_device:
            print(f"Device {device_path} not found.")
            return None
        
        health_data = self.get_health_data(target_device)
        if health_data:
            self.print_health_report(health_data, detailed)
        else:
            print(f"Failed to get health data for {device_path}")
        
        return health_data


def main():
    parser = argparse.ArgumentParser(description='NVMe SSD Health Status Checker')
    parser.add_argument('-d', '--device', help='Specific device to check (e.g., /dev/nvme0n1)')
    parser.add_argument('-a', '--all', action='store_true', help='Check all NVMe devices')
    parser.add_argument('-v', '--verbose', action='store_true', help='Show detailed information')
    parser.add_argument('-l', '--list', action='store_true', help='List available NVMe devices')
    
    args = parser.parse_args()
    
    checker = NVMeHealthChecker()
    
    if args.list:
        devices = checker.get_nvme_devices()
        if devices:
            print("Available NVMe devices:")
            for device in devices:
                print(f"  {device.device_path} - {device.model} ({device.serial})")
        else:
            print("No NVMe devices found.")
        return
    
    if args.device:
        checker.check_specific_device(args.device, args.verbose)
    elif args.all:
        checker.check_all_devices(args.verbose)
    else:
        checker.check_all_devices(args.verbose)


if __name__ == "__main__":
    main()
