# NVMe SSD Health Status Checker

A comprehensive Python program that uses the nvme CLI utility to monitor and report the health status of NVMe SSDs.

## Features

- **Device Discovery**: Automatically detects all NVMe devices in the system
- **Health Monitoring**: Comprehensive SMART data analysis including:
  - Temperature monitoring
  - Available spare capacity
  - Wear leveling (percentage used)
  - Media errors
  - Power cycles and uptime
  - Critical warnings
- **Status Classification**: Categorizes device health as HEALTHY, WARNING, or CRITICAL
- **Detailed Reporting**: Optional verbose output with detailed statistics
- **Multiple Device Support**: Can check individual devices or all devices at once
- **Color-coded Output**: Visual status indicators for quick assessment

## Prerequisites

### System Requirements
- Linux system with NVMe SSDs
- Python 3.6 or higher
- nvme-cli package

### Installation

1. Install nvme-cli:
```bash
sudo apt update
sudo apt install nvme-cli
```

2. Download the script:
```bash
# The script is self-contained and requires no additional Python packages
chmod +x nvme_health_checker.py
```

## Usage

### Basic Usage

Check all NVMe devices:
```bash
python3 nvme_health_checker.py
# or
python3 nvme_health_checker.py --all
```

Check a specific device:
```bash
python3 nvme_health_checker.py --device /dev/nvme0n1
```

List available devices:
```bash
python3 nvme_health_checker.py --list
```

### Advanced Usage

Get detailed information:
```bash
python3 nvme_health_checker.py --verbose
python3 nvme_health_checker.py --device /dev/nvme0n1 --verbose
```

### Command Line Options

- `-d, --device DEVICE`: Check specific device (e.g., /dev/nvme0n1)
- `-a, --all`: Check all NVMe devices (default behavior)
- `-v, --verbose`: Show detailed SMART statistics
- `-l, --list`: List available NVMe devices
- `-h, --help`: Show help message

## Sample Output

```
============================================================
NVMe Device Health Report
============================================================
Device: /dev/nvme0n1
Model: Samsung SSD 980 PRO 1TB
Serial: S5GXNX0R123456A
Firmware: 5B2QGXA7

Overall Status: HEALTHY

============================================================
Health Metrics
============================================================
Temperature: 45°C
Available Spare: 100%
Available Spare Threshold: 10%
Percentage Used: 2%
Media Errors: 0
Critical Warning: 0

============================================================
Recommendations
============================================================
✅ Device appears healthy. Continue regular monitoring.
```

## Health Status Interpretation

### HEALTHY ✅
- No critical warnings
- Temperature under 70°C
- Available spare above threshold + 10%
- Wear level under 80%
- No media errors

### WARNING ⚠️
- Temperature above 70°C
- Wear level above 80%
- Available spare close to threshold
- No critical errors

### CRITICAL 🚨
- Critical warning flags set
- Media errors detected
- Available spare at or below threshold
- Immediate attention required

## Monitored Parameters

### Critical Health Indicators
- **Critical Warning**: Hardware-level critical status flags
- **Media Errors**: Data integrity issues
- **Available Spare**: Remaining spare blocks for wear leveling

### Performance Indicators
- **Temperature**: Current device temperature
- **Percentage Used**: Wear leveling indicator (0-100%)
- **Power Cycles**: Number of power on/off cycles
- **Power On Hours**: Total operational time

### Usage Statistics
- **Data Units Read/Written**: Total data transferred
- **Host Read/Write Commands**: Command count
- **Controller Busy Time**: Processing time
- **Unsafe Shutdowns**: Unexpected power loss events

## Troubleshooting

### Permission Issues
Some nvme commands may require root privileges:
```bash
sudo python3 nvme_health_checker.py
```

### nvme-cli Not Found
Install the nvme-cli package:
```bash
sudo apt install nvme-cli
```

### No Devices Found
- Ensure you have NVMe SSDs installed
- Check if devices are properly detected: `lsblk | grep nvme`
- Verify nvme-cli can see devices: `nvme list`

## Automation

### Cron Job Example
Monitor devices daily and log results:
```bash
# Add to crontab (crontab -e)
0 9 * * * /usr/bin/python3 /path/to/nvme_health_checker.py >> /var/log/nvme_health.log 2>&1
```

### Integration with Monitoring Systems
The script returns appropriate exit codes:
- 0: All devices healthy
- 1: Warning conditions detected
- 2: Critical conditions detected

## Security Considerations

- The script only reads device information and does not modify any settings
- Some operations may require elevated privileges
- SMART data access is read-only and safe

## License

This script is provided as-is for educational and monitoring purposes. Use at your own discretion.
