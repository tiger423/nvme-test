#!/usr/bin/env python3
"""
Example usage of the NVMe Health Checker

This script demonstrates various ways to use the NVMeHealthChecker class
programmatically for integration into other applications.
"""

from nvme_health_checker import NVMeHealthChecker, HealthStatus
import time
import json


def basic_health_check():
    """Basic health check example."""
    print("=== Basic Health Check ===")
    checker = NVMeHealthChecker()
    
    devices = checker.get_nvme_devices()
    print(f"Found {len(devices)} NVMe device(s)")
    
    for device in devices:
        health_data = checker.get_health_data(device)
        if health_data:
            print(f"Device: {device.device_path}")
            print(f"Status: {health_data.overall_status.value}")
            print(f"Temperature: {health_data.temperature}°C")
            print(f"Wear: {health_data.percentage_used}%")
            print("-" * 40)


def monitoring_loop():
    """Continuous monitoring example."""
    print("=== Continuous Monitoring (5 iterations) ===")
    checker = NVMeHealthChecker()
    
    for i in range(5):
        print(f"\nMonitoring cycle {i+1}/5")
        devices = checker.get_nvme_devices()
        
        for device in devices:
            health_data = checker.get_health_data(device)
            if health_data:
                status_emoji = {
                    HealthStatus.HEALTHY: "✅",
                    HealthStatus.WARNING: "⚠️",
                    HealthStatus.CRITICAL: "🚨",
                    HealthStatus.UNKNOWN: "❓"
                }
                
                emoji = status_emoji.get(health_data.overall_status, "❓")
                print(f"{emoji} {device.device_path}: {health_data.temperature}°C, "
                      f"{health_data.percentage_used}% wear")
        
        if i < 4:  # Don't sleep on the last iteration
            time.sleep(2)


def json_export_example():
    """Export health data to JSON format."""
    print("=== JSON Export Example ===")
    checker = NVMeHealthChecker()
    
    devices = checker.get_nvme_devices()
    export_data = []
    
    for device in devices:
        health_data = checker.get_health_data(device)
        if health_data:
            device_data = {
                "device_path": health_data.device.device_path,
                "model": health_data.device.model,
                "serial": health_data.device.serial,
                "firmware": health_data.device.firmware,
                "health_status": health_data.overall_status.value,
                "temperature": health_data.temperature,
                "available_spare": health_data.available_spare,
                "percentage_used": health_data.percentage_used,
                "media_errors": health_data.media_errors,
                "power_on_hours": health_data.power_on_hours,
                "power_cycles": health_data.power_cycles,
                "timestamp": time.time()
            }
            export_data.append(device_data)
    
    print(json.dumps(export_data, indent=2))


def alert_system_example():
    """Example of an alert system based on health status."""
    print("=== Alert System Example ===")
    checker = NVMeHealthChecker()
    
    devices = checker.get_nvme_devices()
    alerts = []
    
    for device in devices:
        health_data = checker.get_health_data(device)
        if health_data:
            device_path = health_data.device.device_path
            
            if health_data.overall_status == HealthStatus.CRITICAL:
                alerts.append(f"CRITICAL: {device_path} requires immediate attention!")
            
            elif health_data.overall_status == HealthStatus.WARNING:
                alerts.append(f"WARNING: {device_path} needs monitoring")
            
            if health_data.temperature > 75:
                alerts.append(f"HIGH TEMP: {device_path} at {health_data.temperature}°C")
            
            if health_data.percentage_used > 90:
                alerts.append(f"HIGH WEAR: {device_path} at {health_data.percentage_used}% wear")
            
            if health_data.media_errors > 0:
                alerts.append(f"MEDIA ERRORS: {device_path} has {health_data.media_errors} errors")
    
    if alerts:
        print("🚨 ALERTS DETECTED:")
        for alert in alerts:
            print(f"  - {alert}")
    else:
        print("✅ No alerts - all devices healthy")


def performance_metrics_example():
    """Example of extracting performance metrics."""
    print("=== Performance Metrics Example ===")
    checker = NVMeHealthChecker()
    
    devices = checker.get_nvme_devices()
    
    for device in devices:
        health_data = checker.get_health_data(device)
        if health_data:
            print(f"\nDevice: {device.device_path} ({device.model})")
            print(f"Uptime: {health_data.power_on_hours:,} hours")
            print(f"Power cycles: {health_data.power_cycles:,}")
            print(f"Data read: {health_data.data_units_read:,} units")
            print(f"Data written: {health_data.data_units_written:,} units")
            print(f"Read commands: {health_data.host_read_commands:,}")
            print(f"Write commands: {health_data.host_write_commands:,}")
            
            if health_data.power_on_hours > 0:
                avg_temp = health_data.temperature  # Current temp as proxy
                cycles_per_day = health_data.power_cycles / (health_data.power_on_hours / 24)
                print(f"Average power cycles per day: {cycles_per_day:.2f}")


def main():
    """Run all examples."""
    try:
        basic_health_check()
        print("\n" + "="*60 + "\n")
        
        monitoring_loop()
        print("\n" + "="*60 + "\n")
        
        json_export_example()
        print("\n" + "="*60 + "\n")
        
        alert_system_example()
        print("\n" + "="*60 + "\n")
        
        performance_metrics_example()
        
    except KeyboardInterrupt:
        print("\nMonitoring interrupted by user")
    except Exception as e:
        print(f"Error during monitoring: {e}")


if __name__ == "__main__":
    main()
