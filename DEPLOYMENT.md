# WhatsApp Selenium Bot - Deployment Guide

## 📋 Files to Copy to New Server

### Required Files (copy these):
```
whatsapp_selenium.py       # Main automation script
test_selenium.py          # Testing script
requirements.txt          # Python dependencies
deploy.sh                 # Automated deployment script
selenium_cron_setup.sh    # Cron job setup
quick_start.md            # Quick reference
DEPLOYMENT.md             # This file
.gitignore               # Git ignore rules (optional)
```

### DON'T Copy These:
```
venv/                    # Virtual environment (create fresh)
whatsapp_profile/        # Browser session (create fresh)
logs/                    # Log files (create fresh)
*.log                    # Individual log files
__pycache__/            # Python cache
```

## 🚀 Quick Deployment (Recommended)

### 1. Copy Files to New Server
```bash
# On your local machine
scp whatsapp_selenium.py test_selenium.py requirements.txt deploy.sh selenium_cron_setup.sh quick_start.md user@new-server:/home/user/whatsapp/

# Or use rsync (excludes unwanted files)
rsync -av --exclude='venv' --exclude='whatsapp_profile' --exclude='logs' --exclude='*.log' /home/bkailash/whatsapp/ user@new-server:/home/user/whatsapp/
```

### 2. Run Deployment Script
```bash
# On new server
cd /home/user/whatsapp
chmod +x deploy.sh
./deploy.sh
```

**That's it! The script handles everything automatically.**

## 🛠️ Manual Deployment (Step by Step)

If you prefer manual setup:

### 1. Install System Dependencies
```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip chromium-browser xvfb
```

### 2. Create Virtual Environment
```bash
cd /home/user/whatsapp
python3 -m venv venv
```

### 3. Install Python Packages
```bash
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Make Scripts Executable
```bash
chmod +x *.py *.sh
```

### 5. Create Directories
```bash
mkdir -p logs whatsapp_profile
```

## 🔧 First-Time Setup on New Server

### Option A: If New Server Has GUI
```bash
source venv/bin/activate
python whatsapp_selenium.py "Test Group" "Hello from new server!" --gui
```

### Option B: If New Server is Headless
1. **Copy session from old server** (if you have one):
   ```bash
   scp -r old-server:/home/user/whatsapp/whatsapp_profile/ ./
   ```

2. **Or set up on a machine with GUI first**, then copy the `whatsapp_profile/` folder.

## 🔄 Migration Checklist

- [ ] Copy required files (not venv/)
- [ ] Run `./deploy.sh` or manual setup
- [ ] Test with GUI mode (scan QR if needed)
- [ ] Test headless mode
- [ ] Set up cron jobs with `./selenium_cron_setup.sh`
- [ ] Verify logs in `logs/` directory

## 🚨 Common Issues & Solutions

### Chrome/Chromium Not Found
```bash
# Ubuntu/Debian
sudo apt install chromium-browser

# Alternative: Install Google Chrome
wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | sudo apt-key add -
sudo sh -c 'echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list'
sudo apt update
sudo apt install google-chrome-stable
```

### Virtual Environment Issues
```bash
# If python3-venv is missing
sudo apt install python3-venv

# If pip is outdated
source venv/bin/activate
pip install --upgrade pip
```

### Session Not Working
- Delete `whatsapp_profile/` and re-scan QR code
- Check file permissions: `chmod -R 755 whatsapp_profile/`

## 📁 Final Directory Structure
```
/home/user/whatsapp/
├── whatsapp_selenium.py
├── test_selenium.py  
├── requirements.txt
├── deploy.sh
├── selenium_cron_setup.sh
├── quick_start.md
├── venv/                    # Fresh virtual environment
├── whatsapp_profile/        # Browser session (created after first run)
└── logs/                    # Log files
```