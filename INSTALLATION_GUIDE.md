# NVMe SSD Health Checker - Installation & Setup Guide

## Quick Start

1. **Install nvme-cli utility:**
   ```bash
   sudo apt update
   sudo apt install nvme-cli
   ```

2. **Download and run the health checker:**
   ```bash
   # Make the script executable
   chmod +x nvme_health_checker.py
   
   # Check all NVMe devices
   python3 nvme_health_checker.py
   
   # List available devices
   python3 nvme_health_checker.py --list
   
   # Get detailed information
   python3 nvme_health_checker.py --verbose
   ```

## System Requirements

- **Operating System:** Linux (Ubuntu/Debian recommended)
- **Python:** Version 3.6 or higher
- **Dependencies:** nvme-cli package
- **Permissions:** Some operations may require sudo privileges

## Installation Steps

### Step 1: Install nvme-cli
```bash
# Ubuntu/Debian
sudo apt update && sudo apt install nvme-cli

# CentOS/RHEL/Fedora
sudo yum install nvme-cli
# or
sudo dnf install nvme-cli

# Arch Linux
sudo pacman -S nvme-cli
```

### Step 2: Verify Installation
```bash
nvme --version
nvme list
```

### Step 3: Download the Health Checker
```bash
# Download all files
wget https://example.com/nvme_health_checker.py
wget https://example.com/example_usage.py
wget https://example.com/test_nvme_checker.py

# Or copy the files from this directory
```

### Step 4: Test the Installation
```bash
python3 test_nvme_checker.py
```

## Usage Examples

### Basic Health Check
```bash
# Check all NVMe devices
python3 nvme_health_checker.py

# Check specific device
python3 nvme_health_checker.py --device /dev/nvme0n1

# Get detailed output
python3 nvme_health_checker.py --verbose
```

### Programmatic Usage
```python
from nvme_health_checker import NVMeHealthChecker, HealthStatus

checker = NVMeHealthChecker()
devices = checker.get_nvme_devices()

for device in devices:
    health_data = checker.get_health_data(device)
    if health_data:
        print(f"Device: {device.device_path}")
        print(f"Status: {health_data.overall_status.value}")
        print(f"Temperature: {health_data.temperature}°C")
```

### Automation & Monitoring
```bash
# Add to crontab for daily monitoring
0 9 * * * /usr/bin/python3 /path/to/nvme_health_checker.py >> /var/log/nvme_health.log 2>&1

# Create a simple monitoring script
#!/bin/bash
python3 nvme_health_checker.py | grep -E "(CRITICAL|WARNING)" && \
  echo "NVMe health issues detected!" | mail -s "NVMe Alert" admin@example.com
```

## Troubleshooting

### Common Issues

1. **"nvme CLI utility not found"**
   - Install nvme-cli: `sudo apt install nvme-cli`
   - Verify installation: `which nvme`

2. **"No NVMe devices found"**
   - Check if NVMe drives are installed: `lsblk | grep nvme`
   - Verify drives are detected: `nvme list`
   - Some systems may need kernel modules loaded

3. **Permission denied errors**
   - Run with sudo: `sudo python3 nvme_health_checker.py`
   - Add user to appropriate groups if needed

4. **JSON parsing errors**
   - Update nvme-cli to latest version
   - Check nvme command output manually: `nvme list -o json`

### Getting Help

- Check the README.md for detailed documentation
- Run the test suite: `python3 test_nvme_checker.py`
- Use the help command: `python3 nvme_health_checker.py --help`
- Review example usage: `python3 example_usage.py`

## Security Considerations

- The program only reads device information (no modifications)
- Some SMART data access may require elevated privileges
- All operations are read-only and safe to run
- No sensitive data is transmitted or stored

## Performance Impact

- Minimal system impact (read-only operations)
- Typical execution time: < 1 second per device
- Safe to run frequently for monitoring
- No impact on SSD performance or lifespan
