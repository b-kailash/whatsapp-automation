# WhatsApp Automation Suite 🤖

A comprehensive WhatsApp automation toolkit for sending scheduled messages to groups using Selenium WebDriver. Perfect for team reminders, automated notifications, and scheduled communications on headless servers.

## 🌟 Features

- **Selenium WebDriver**: Headless-ready browser automation
- **Headless Server Support**: Optimized for Debian/Ubuntu servers without GUI
- **Session Persistence**: Login once, use forever with saved browser sessions
- **Robust Error Handling**: Detailed logging and recovery mechanisms
- **Automated Deployment**: One-script setup for new servers
- **Cron Integration**: Easy scheduling with pre-built templates
- **Debug Tools**: Built-in diagnostics and testing utilities

## 📁 Project Structure

```
whatsapp/
├── whatsapp_selenium.py       # Main automation script
├── test_selenium.py          # Interactive testing script
├── debug_selenium.py         # Debug and diagnostics tool
├── deploy.sh                 # Automated deployment script
├── selenium_cron_setup.sh    # Cron job setup assistant
├── requirements.txt         # Python dependencies
├── quick_start.md          # Quick reference guide
├── DEPLOYMENT.md           # Deployment instructions
├── debian_setup.md         # Debian-specific setup
├── logs/                   # Log files (auto-created)
├── venv/                   # Python virtual environment
└── whatsapp_profile/       # Browser session storage
```

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

```bash
# 1. Clone or download the project files
cd /path/to/whatsapp

# 2. Run the deployment script
chmod +x deploy.sh
./deploy.sh

# 3. First-time login (scan QR code)
source venv/bin/activate
python whatsapp_selenium.py "Your Group Name" "Test message" --gui

# 4. Test headless mode
python whatsapp_selenium.py "Your Group Name" "Headless test"
```

### Option 2: Manual Setup

```bash
# 1. Install system dependencies
sudo apt update
sudo apt install -y chromium-browser python3-venv python3-pip xvfb

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install Python packages
pip install -r requirements.txt

# 4. Test installation
python debug_selenium.py
```

## 📖 Usage Guide

### Selenium WebDriver Automation

```bash
# Send message with GUI (first time only)
python whatsapp_selenium.py "Group Name" "Message text" --gui

# Send message headless (after initial login)
python whatsapp_selenium.py "Group Name" "Message text"

# Interactive testing
python test_selenium.py
```

## ⏰ Scheduling with Cron

### Setup Cron Jobs

```bash
# Generate cron templates
./selenium_cron_setup.sh

# Edit crontab
crontab -e
```

### Example Cron Jobs

```bash
# Monday 9:00 AM - Weekly reminder
0 9 * * 1 /path/to/venv/bin/python /path/to/whatsapp_selenium.py 'Team Group' 'Good morning team! 🌟' >> /path/to/logs/monday.log 2>&1

# Daily 8:30 AM - Daily standup reminder  
30 8 * * * /path/to/venv/bin/python /path/to/whatsapp_selenium.py 'Team Group' 'Daily standup in 30 minutes!' >> /path/to/logs/daily.log 2>&1

# Friday 5:00 PM - Weekend wishes
0 17 * * 5 /path/to/venv/bin/python /path/to/whatsapp_selenium.py 'Team Group' 'Great work this week! Have a wonderful weekend! 🎉' >> /path/to/logs/friday.log 2>&1
```

## 🛠️ System Requirements

### Operating System
- **Recommended**: Debian 11+, Ubuntu 20.04+
- **Also works on**: Other Linux distributions, macOS, Windows (WSL)

### Dependencies
- Python 3.8+
- Chrome/Chromium browser
- Virtual environment support

### Python Packages
- selenium==4.35.0
- webdriver-manager==4.0.2

## 🔧 Configuration

### Environment Setup
- **Browser Profile**: Stored in `whatsapp_profile/`
- **Logs**: Stored in `logs/` directory
- **Virtual Environment**: `venv/`

### Chrome Options (Selenium)
- Headless mode support
- No sandbox mode for servers
- Disabled GPU for stability
- Session persistence
- Anti-detection features

## 📊 Logging & Monitoring

### Log Files
```bash
# View real-time logs
tail -f logs/*.log
tail -f whatsapp_selenium.log

# Check cron execution
grep -i whatsapp /var/log/syslog
```

### Debug Information
```bash
# Run diagnostics
python debug_selenium.py

# Check browser status
ps aux | grep chrome
```

## 🔍 Troubleshooting

### Common Issues

**1. Chrome/Chromium not found**
```bash
sudo apt install chromium-browser
# or
sudo apt install google-chrome-stable
```

**2. Session expired**
```bash
rm -rf whatsapp_profile/
python whatsapp_selenium.py "Group" "Test" --gui  # Re-scan QR
```

**3. Permission denied errors**
```bash
chmod -R 755 whatsapp_profile/
chmod +x *.py *.sh
```

**4. Virtual environment issues**
```bash
rm -rf venv/
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**5. Cron jobs not working**
```bash
# Check cron service
sudo systemctl status cron

# Add environment variables to crontab
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
HOME=/home/username
DISPLAY=:0
```

### Debug Tools

```bash
# System diagnostics
python debug_selenium.py

# Interactive testing
python test_selenium.py

# Check logs
tail -f logs/*.log
```

## 🚢 Deployment

### New Server Deployment

1. **Copy Files**
   ```bash
   rsync -av --exclude='venv' --exclude='whatsapp_profile' --exclude='logs' \
         ./whatsapp/ user@new-server:/home/user/whatsapp/
   ```

2. **Run Deployment**
   ```bash
   ssh user@new-server
   cd /home/user/whatsapp
   ./deploy.sh
   ```

3. **Setup Session**
   ```bash
   source venv/bin/activate
   python whatsapp_selenium.py "Test Group" "Hello" --gui
   ```

See `DEPLOYMENT.md` for detailed deployment instructions.

## 🎯 Key Advantages

- **✅ Headless Support**: Perfect for servers without GUI
- **✅ Session Persistence**: Login once, use forever
- **✅ Server Deployment**: Optimized for production environments  
- **✅ Reliability**: Robust error handling and recovery
- **✅ Anti-Detection**: Advanced Chrome options to avoid blocks

## 📚 Documentation

- [`quick_start.md`](quick_start.md) - Quick reference guide
- [`DEPLOYMENT.md`](DEPLOYMENT.md) - Deployment instructions  
- [`debian_setup.md`](debian_setup.md) - Debian-specific setup

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Important Notes

- **WhatsApp Terms**: Use responsibly and comply with WhatsApp's Terms of Service
- **Rate Limits**: Avoid sending too many messages in short intervals
- **Security**: Keep your session data secure and don't share `whatsapp_profile/`
- **Updates**: WhatsApp Web changes may require script updates

## 🆘 Support

1. Check the troubleshooting section above
2. Run `python debug_selenium.py` for diagnostics
3. Check log files in `logs/` directory
4. Review WhatsApp Web for any changes or notifications

---

**Happy Automating!** 🚀

Made with ❤️ for seamless WhatsApp automation.