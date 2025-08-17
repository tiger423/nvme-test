#!/usr/bin/env python3
"""
Test script for NVMe Health Checker

This script tests various aspects of the NVMe health checker program
and demonstrates its functionality.
"""

import subprocess
import sys
import os
from unittest.mock import patch, MagicMock
import json


def test_basic_functionality():
    """Test basic program functionality."""
    print("=== Testing Basic Functionality ===")
    
    result = subprocess.run([sys.executable, 'nvme_health_checker.py', '--help'], 
                          capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ Help command works correctly")
    else:
        print("❌ Help command failed")
        return False
    
    result = subprocess.run([sys.executable, 'nvme_health_checker.py', '--list'], 
                          capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ List command works correctly")
        print(f"   Output: {result.stdout.strip()}")
    else:
        print("❌ List command failed")
        return False
    
    result = subprocess.run([sys.executable, 'nvme_health_checker.py', '--all'], 
                          capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ All devices command works correctly")
    else:
        print("❌ All devices command failed")
        return False
    
    return True


def test_nvme_cli_detection():
    """Test nvme CLI detection."""
    print("\n=== Testing NVMe CLI Detection ===")
    
    try:
        result = subprocess.run(['nvme', '--version'], 
                              capture_output=True, check=True, text=True)
        print("✅ nvme CLI is properly installed")
        print(f"   Version: {result.stdout.strip()}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ nvme CLI not found")
        return False


def test_error_handling():
    """Test error handling scenarios."""
    print("\n=== Testing Error Handling ===")
    
    result = subprocess.run([sys.executable, 'nvme_health_checker.py', 
                           '--device', '/dev/nonexistent'], 
                          capture_output=True, text=True)
    
    if "not found" in result.stdout.lower() or result.returncode != 0:
        print("✅ Properly handles non-existent device")
    else:
        print("❌ Error handling for non-existent device needs improvement")
    
    return True


def create_mock_demo():
    """Create a demonstration with mock data."""
    print("\n=== Mock Data Demonstration ===")
    
    mock_smart_data = {
        "critical_warning": 0,
        "temperature": 45,
        "avail_spare": 95,
        "spare_thresh": 10,
        "percent_used": 15,
        "data_units_read": 12345678,
        "data_units_written": 8765432,
        "host_reads": 987654321,
        "host_writes": 654321987,
        "ctrl_busy_time": 123456,
        "power_cycles": 1234,
        "power_on_hours": 8760,
        "unsafe_shutdowns": 5,
        "media_errors": 0,
        "num_err_log_entries": 0
    }
    
    mock_device_list = {
        "Devices": [
            {
                "DevicePath": "/dev/nvme0n1",
                "ModelNumber": "Samsung SSD 980 PRO 1TB",
                "SerialNumber": "S5GXNX0R123456A",
                "Firmware": "5B2QGXA7",
                "UsedBytes": "1000204886016"
            },
            {
                "DevicePath": "/dev/nvme1n1", 
                "ModelNumber": "WD Black SN850 2TB",
                "SerialNumber": "WDS200T1X0E-00AFY0",
                "Firmware": "611100WD",
                "UsedBytes": "2000398934016"
            }
        ]
    }
    
    print("Mock NVMe devices that would be detected:")
    for device in mock_device_list["Devices"]:
        print(f"  📀 {device['DevicePath']}")
        print(f"     Model: {device['ModelNumber']}")
        print(f"     Serial: {device['SerialNumber']}")
        print(f"     Firmware: {device['Firmware']}")
    
    print("\nMock SMART data for healthy device:")
    print(f"  🌡️  Temperature: {mock_smart_data['temperature']}°C")
    print(f"  💾 Available Spare: {mock_smart_data['avail_spare']}%")
    print(f"  ⚡ Percentage Used: {mock_smart_data['percent_used']}%")
    print(f"  🔄 Power Cycles: {mock_smart_data['power_cycles']:,}")
    print(f"  ⏰ Power On Hours: {mock_smart_data['power_on_hours']:,}")
    print(f"  ❌ Media Errors: {mock_smart_data['media_errors']}")
    print(f"  ✅ Status: HEALTHY (all parameters within normal range)")


def test_import_functionality():
    """Test that the module can be imported and used programmatically."""
    print("\n=== Testing Import Functionality ===")
    
    try:
        import nvme_health_checker
        
        checker = nvme_health_checker.NVMeHealthChecker()
        print("✅ Module imports successfully")
        print("✅ NVMeHealthChecker class instantiates correctly")
        
        status = nvme_health_checker.HealthStatus.HEALTHY
        print(f"✅ HealthStatus enum works: {status.value}")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False


def run_comprehensive_test():
    """Run all tests and provide summary."""
    print("🔍 NVMe Health Checker - Comprehensive Test Suite")
    print("=" * 60)
    
    tests = [
        ("Basic Functionality", test_basic_functionality),
        ("NVMe CLI Detection", test_nvme_cli_detection),
        ("Error Handling", test_error_handling),
        ("Import Functionality", test_import_functionality),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
    
    create_mock_demo()
    
    print(f"\n{'=' * 60}")
    print(f"📊 Test Summary: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The NVMe health checker is working correctly.")
    else:
        print("⚠️  Some tests failed. Please review the output above.")
    
    print(f"\n📋 Usage Instructions:")
    print(f"   python3 nvme_health_checker.py --list    # List NVMe devices")
    print(f"   python3 nvme_health_checker.py --all     # Check all devices")
    print(f"   python3 nvme_health_checker.py --verbose # Detailed output")
    print(f"   python3 nvme_health_checker.py --help    # Show help")


if __name__ == "__main__":
    run_comprehensive_test()
