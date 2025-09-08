#!/bin/bash
"""
Selenium WhatsApp Cron Job Setup for Debian Linux
Creates scheduled WhatsApp messages using Selenium WebDriver
"""

echo "WhatsApp Selenium Scheduler - Cron Job Setup for Debian"
echo "======================================================="

# Get current directory and paths
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_PATH="$SCRIPT_DIR/venv/bin/python"
SELENIUM_SCRIPT="$SCRIPT_DIR/whatsapp_selenium.py"

echo "Script directory: $SCRIPT_DIR"
echo "Python path: $PYTHON_PATH"
echo "Selenium script: $SELENIUM_SCRIPT"

# Check dependencies
echo ""
echo "Checking dependencies..."

# Check Python virtual environment
if [ ! -f "$PYTHON_PATH" ]; then
    echo "❌ Virtual environment not found at $PYTHON_PATH"
    exit 1
fi

# Check if selenium is installed
if ! $PYTHON_PATH -c "import selenium" 2>/dev/null; then
    echo "❌ Selenium not installed in virtual environment"
    echo "Run: source venv/bin/activate && pip install selenium webdriver-manager"
    exit 1
fi

# Check for Chrome/Chromium
if ! command -v google-chrome &> /dev/null && ! command -v chromium-browser &> /dev/null && ! command -v chromium &> /dev/null; then
    echo "❌ Chrome/Chromium browser not found"
    echo "Install with: sudo apt update && sudo apt install -y chromium-browser"
    exit 1
fi

echo "✅ Dependencies check passed"

# Create log directory
mkdir -p "$SCRIPT_DIR/logs"

echo ""
echo "Setting up cron jobs..."

# Cron job templates
echo "Add one of these lines to your crontab (crontab -e):"
echo "====================================================="
echo ""

echo "# Every Monday at 9:00 AM - Weekly team reminder"
echo "0 9 * * 1 $PYTHON_PATH $SELENIUM_SCRIPT 'Team Group' 'Good morning team! Weekly standup at 10 AM.' >> $SCRIPT_DIR/logs/monday.log 2>&1"
echo ""

echo "# Every Friday at 5:00 PM - End of week message"
echo "0 17 * * 5 $PYTHON_PATH $SELENIUM_SCRIPT 'Team Group' 'Great work this week everyone! Have a wonderful weekend! 🎉' >> $SCRIPT_DIR/logs/friday.log 2>&1"
echo ""

echo "# Every day at 8:30 AM - Daily reminder"
echo "30 8 * * * $PYTHON_PATH $SELENIUM_SCRIPT 'Team Group' 'Good morning! Daily standup starts in 30 minutes.' >> $SCRIPT_DIR/logs/daily.log 2>&1"
echo ""

echo "Advanced scheduling examples:"
echo "============================"
echo ""

echo "# Every Monday and Wednesday at 2:00 PM"
echo "0 14 * * 1,3 $PYTHON_PATH $SELENIUM_SCRIPT 'Team Group' 'Reminder: Team meeting in conference room A'"
echo ""

echo "# First Monday of every month at 9:00 AM"
echo "0 9 1-7 * 1 $PYTHON_PATH $SELENIUM_SCRIPT 'Team Group' 'Monthly all-hands meeting today!'"
echo ""

echo "# Every 30 minutes during work hours (9 AM to 5 PM, Mon-Fri)"
echo "*/30 9-17 * * 1-5 $PYTHON_PATH $SELENIUM_SCRIPT 'Team Group' 'Automated status update'"
echo ""

echo "Important Setup Steps:"
echo "====================="
echo ""
echo "1. First, scan QR code to save session:"
echo "   $PYTHON_PATH $SELENIUM_SCRIPT 'YourGroupName' 'Test message' --gui"
echo ""
echo "2. Test headless mode:"
echo "   $PYTHON_PATH $SELENIUM_SCRIPT 'YourGroupName' 'Headless test'"
echo ""
echo "3. Edit crontab:"
echo "   crontab -e"
echo ""
echo "4. Add your chosen cron job from above"
echo ""
echo "5. Check cron logs:"
echo "   tail -f $SCRIPT_DIR/logs/*.log"
echo ""

echo "Environment Variables for Cron:"
echo "==============================="
echo "Add these to the top of your crontab for better reliability:"
echo ""
echo "PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
echo "DISPLAY=:0"
echo "HOME=$HOME"
echo ""

echo "Troubleshooting:"
echo "==============="
echo "- If messages don't send, check: tail -f $SCRIPT_DIR/logs/*.log"
echo "- For GUI issues on headless servers: install xvfb"
echo "- Chrome crashes: check $SCRIPT_DIR/whatsapp_profile permissions"
echo "- Session expired: re-run with --gui to scan QR code again"
echo "- Profile location: $SCRIPT_DIR/whatsapp_profile"