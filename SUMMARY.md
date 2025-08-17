# NVMe SSD Health Checker - Complete Package

## 📦 What's Included

This package contains a complete Python program for monitoring NVMe SSD health status using the nvme CLI utility.

### Core Files
- **`nvme_health_checker.py`** - Main program with comprehensive health monitoring
- **`example_usage.py`** - Examples showing programmatic usage
- **`test_nvme_checker.py`** - Test suite to verify functionality
- **`README.md`** - Detailed documentation and usage guide
- **`INSTALLATION_GUIDE.md`** - Step-by-step setup instructions
- **`requirements.txt`** - Dependencies (none required beyond nvme-cli)

## 🚀 Quick Start

```bash
# 1. Install nvme-cli
sudo apt install nvme-cli

# 2. Run the health checker
python3 nvme_health_checker.py

# 3. Get help
python3 nvme_health_checker.py --help
```

## ✨ Key Features

### Health Monitoring
- ✅ Temperature monitoring with thresholds
- ✅ Available spare capacity tracking
- ✅ Wear leveling analysis (percentage used)
- ✅ Media error detection
- ✅ Power cycle and uptime tracking
- ✅ Critical warning flag monitoring

### Status Classification
- 🟢 **HEALTHY** - All parameters within normal range
- 🟡 **WARNING** - Some parameters need monitoring
- 🔴 **CRITICAL** - Immediate attention required

### Output Options
- 📋 Summary view (default)
- 📊 Detailed verbose output
- 🎯 Single device or all devices
- 📝 JSON export capability

### Error Handling
- ✅ Graceful handling of missing nvme-cli
- ✅ Proper error messages for missing devices
- ✅ Safe operation (read-only, no modifications)
- ✅ Permission handling for restricted operations

## 🧪 Testing Results

All tests passed successfully:
- ✅ Basic functionality works correctly
- ✅ NVMe CLI detection and version checking
- ✅ Error handling for edge cases
- ✅ Module import and programmatic usage
- ✅ Mock data demonstration shows expected output

## 📋 Usage Examples

### Command Line Usage
```bash
# List all NVMe devices
python3 nvme_health_checker.py --list

# Check all devices with basic output
python3 nvme_health_checker.py --all

# Check specific device with detailed output
python3 nvme_health_checker.py --device /dev/nvme0n1 --verbose
```

### Programmatic Usage
```python
from nvme_health_checker import NVMeHealthChecker, HealthStatus

checker = NVMeHealthChecker()
devices = checker.get_nvme_devices()

for device in devices:
    health_data = checker.get_health_data(device)
    if health_data.overall_status == HealthStatus.CRITICAL:
        print(f"ALERT: {device.device_path} needs attention!")
```

## 🔧 System Requirements

- **OS**: Linux (Ubuntu/Debian/CentOS/RHEL/Fedora/Arch)
- **Python**: 3.6 or higher
- **Dependencies**: nvme-cli package
- **Hardware**: NVMe SSD drives
- **Permissions**: Some operations may need sudo

## 📈 Monitoring Integration

### Cron Job Example
```bash
# Daily health check at 9 AM
0 9 * * * /usr/bin/python3 /path/to/nvme_health_checker.py >> /var/log/nvme_health.log 2>&1
```

### Alert Script Example
```bash
#!/bin/bash
python3 nvme_health_checker.py | grep -E "(CRITICAL|WARNING)" && \
  echo "NVMe health issues detected!" | mail -s "NVMe Alert" admin@example.com
```

## 🛡️ Safety & Security

- **Read-only operations** - No modifications to SSD settings
- **No data exposure** - Only reads health metrics
- **Safe to run frequently** - Minimal performance impact
- **No network access** - Completely local operation

## 📞 Support & Troubleshooting

1. **Run the test suite**: `python3 test_nvme_checker.py`
2. **Check installation**: Verify nvme-cli is installed
3. **Review documentation**: See README.md for detailed info
4. **Check permissions**: Some operations may need sudo

## 🎯 Real-World Usage

This program is designed for:
- **System administrators** monitoring server health
- **Data center operations** tracking SSD wear
- **Home users** checking personal computer health
- **Automated monitoring** systems and scripts
- **Preventive maintenance** planning

The program provides enterprise-grade health monitoring capabilities while remaining simple enough for personal use.
