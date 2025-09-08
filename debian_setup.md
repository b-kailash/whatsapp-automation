# Debian Linux Setup Guide

## System Dependencies

### Install Required Packages
```bash
# Update system packages
sudo apt update

# Install Chrome/Chromium browser
sudo apt install -y chromium-browser

# Install Python and virtual environment support
sudo apt install -y python3-venv python3-pip

# Install xvfb for headless GUI support (optional)
sudo apt install -y xvfb
```

### Alternative Chrome Installation
```bash
# If chromium-browser not available, install Google Chrome
wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | sudo apt-key add -
echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" | sudo tee /etc/apt/sources.list.d/google-chrome.list
sudo apt update
sudo apt install -y google-chrome-stable
```

## Project Setup

### 1. Create Virtual Environment
```bash
cd /path/to/whatsapp
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Test Installation
```bash
# Run diagnostics
python debug_selenium.py

# Test with GUI (first time)
python whatsapp_selenium.py 'Test Group' 'Hello Debian!' --gui

# Test headless mode
python whatsapp_selenium.py 'Test Group' 'Headless test on Debian'
```

## Cron Configuration

### Environment Setup
Add environment variables to crontab:
```bash
crontab -e
```

Add these lines at the top:
```bash
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
HOME=/home/username
DISPLAY=:0
```

### Example Cron Jobs
```bash
# Monday 9 AM - Use full paths
0 9 * * 1 /home/bkailash/whatsapp/venv/bin/python /home/bkailash/whatsapp/whatsapp_selenium.py 'Team Group' 'Monday reminder' >> /home/bkailash/whatsapp/logs/monday.log 2>&1

# Daily standup reminder  
30 8 * * * /home/bkailash/whatsapp/venv/bin/python /home/bkailash/whatsapp/whatsapp_selenium.py 'Team Group' 'Daily standup in 30 minutes!' >> /home/bkailash/whatsapp/logs/daily.log 2>&1
```

## Troubleshooting

### 1. Chrome Issues
```bash
# Check if Chrome/Chromium is installed
which chromium-browser
which google-chrome

# Test Chrome in headless mode
chromium-browser --headless --no-sandbox --dump-dom https://www.google.com
```

### 2. Permission Issues
```bash
# Make scripts executable
chmod +x *.py *.sh

# Check profile directory permissions
ls -la whatsapp_profile/
chmod -R 755 whatsapp_profile/
```

### 3. Cron Issues
```bash
# Check cron service
sudo systemctl status cron
sudo systemctl enable cron

# View cron logs
grep CRON /var/log/syslog
tail -f /var/log/cron.log
```

### 4. Session Issues
```bash
# Remove corrupted session
rm -rf whatsapp_profile/

# Re-login with GUI
python whatsapp_selenium.py 'Test Group' 'Test' --gui
```

### 5. Memory/Resource Issues
```bash
# Check available memory
free -h

# Add swap if needed (for low-memory VPS)
sudo fallocate -l 1G /swapfile
sudo chmod 600 /swapfile  
sudo mkswap /swapfile
sudo swapon /swapfile
```

## Best Practices

### 1. Use Full Paths in Cron
- Always use absolute paths for Python, scripts, and log files
- Set environment variables explicitly

### 2. Logging
- Direct output to log files for debugging
- Use different log files for different schedules
- Monitor logs regularly

### 3. Resource Management
- Run selenium in headless mode for servers
- Consider memory usage for VPS deployments
- Use appropriate wait times to avoid rate limits

### 4. Session Management
- Keep whatsapp_profile/ directory secure
- Backup session data for quick recovery  
- Monitor for session expiration

## Deployment Checklist

- [ ] Install system dependencies
- [ ] Create virtual environment
- [ ] Install Python packages
- [ ] Run debug diagnostics
- [ ] Test GUI mode (scan QR)
- [ ] Test headless mode
- [ ] Configure cron jobs
- [ ] Set up log monitoring
- [ ] Test scheduled execution