# WhatsApp Selenium Automation - Quick Start

## Setup (One-time)

1. **Install system dependencies (Debian/Ubuntu):**
   ```bash
   sudo apt update
   sudo apt install -y chromium-browser python3-venv
   ```

2. **Activate virtual environment and install packages:**
   ```bash
   source venv/bin/activate
   # Already installed: selenium, webdriver-manager
   ```

## Usage

### Step 1: First-time Login (GUI Mode)
```bash
source venv/bin/activate
python whatsapp_selenium.py "Your Group Name" "Test message" --gui
```
- Browser opens → Scan QR code → Session saved for headless use

### Step 2: Test Headless Mode
```bash
python whatsapp_selenium.py "Your Group Name" "Headless test message"
```

### Step 3: Schedule Messages
```bash
# Run setup script for cron templates
./selenium_cron_setup.sh

# Edit crontab
crontab -e

# Add line for Monday 9 AM messages:
0 9 * * 1 /home/bkailash/whatsapp/venv/bin/python /home/bkailash/whatsapp/whatsapp_selenium.py 'Team Group' 'Good morning team!' >> /home/bkailash/whatsapp/logs/monday.log 2>&1
```

## Examples

```bash
# Send now
python whatsapp_selenium.py "Family Group" "Hello everyone!"

# With GUI (for first time)
python whatsapp_selenium.py "Work Team" "Meeting reminder" --gui

# Test both modes
python test_selenium.py
```

## Advantages over pywhatkit

✅ **Better for headless servers** - No GUI automation required  
✅ **Session persistence** - Login once, use forever (stored in `whatsapp_profile/`)  
✅ **More reliable** - Handles WhatsApp Web changes better  
✅ **Better error handling** - Detailed logs and recovery  
✅ **Debian compatible** - Works on servers without display  
✅ **Project-local storage** - Profile saved in project directory  

## Cron Schedule Examples

```bash
# Monday 9 AM
0 9 * * 1 python whatsapp_selenium.py "Group" "Weekly reminder"

# Daily 8:30 AM
30 8 * * * python whatsapp_selenium.py "Group" "Daily standup"

# Friday 5 PM
0 17 * * 5 python whatsapp_selenium.py "Group" "Happy weekend!"
```