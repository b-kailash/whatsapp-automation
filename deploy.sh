#!/bin/bash
"""
WhatsApp Selenium Bot - Deployment Script for New Debian Server
This script sets up the environment and dependencies on a fresh server
"""

set -e  # Exit on any error

echo "🚀 WhatsApp Selenium Bot - Deployment Setup"
echo "============================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo -e "${YELLOW}📁 Working in: $SCRIPT_DIR${NC}"

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# 1. Update system packages
echo -e "\n${YELLOW}🔄 Updating system packages...${NC}"
if command_exists apt; then
    sudo apt update
    echo -e "${GREEN}✅ System packages updated${NC}"
else
    echo -e "${RED}❌ This script is for Debian/Ubuntu systems${NC}"
    exit 1
fi

# 2. Install system dependencies
echo -e "\n${YELLOW}📦 Installing system dependencies...${NC}"
sudo apt install -y \
    python3 \
    python3-venv \
    python3-pip \
    curl \
    wget \
    xvfb

# Install Chrome/Chromium (try different package names)
echo -e "\n${YELLOW}🌐 Installing Chrome/Chromium browser...${NC}"
if sudo apt install -y chromium-browser 2>/dev/null; then
    echo -e "${GREEN}✅ chromium-browser installed${NC}"
elif sudo apt install -y chromium 2>/dev/null; then
    echo -e "${GREEN}✅ chromium installed${NC}"
else
    echo -e "${YELLOW}⚠️  Chromium package not found, installing Google Chrome...${NC}"
    # Install Google Chrome as fallback
    wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | sudo apt-key add -
    echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" | sudo tee /etc/apt/sources.list.d/google-chrome.list
    sudo apt update
    sudo apt install -y google-chrome-stable
    echo -e "${GREEN}✅ Google Chrome installed${NC}"
fi

echo -e "${GREEN}✅ System dependencies installed${NC}"

# 3. Create Python virtual environment
echo -e "\n${YELLOW}🐍 Creating Python virtual environment...${NC}"
if [ -d "venv" ]; then
    echo -e "${YELLOW}⚠️  Virtual environment already exists. Removing...${NC}"
    rm -rf venv
fi

python3 -m venv venv
echo -e "${GREEN}✅ Virtual environment created${NC}"

# 4. Activate virtual environment and install Python packages
echo -e "\n${YELLOW}📚 Installing Python packages...${NC}"
source venv/bin/activate

# Upgrade pip first
pip install --upgrade pip

# Install from requirements.txt
pip install -r requirements.txt

echo -e "${GREEN}✅ Python packages installed${NC}"

# 5. Create necessary directories
echo -e "\n${YELLOW}📁 Creating directories...${NC}"
mkdir -p logs
mkdir -p config

echo -e "${GREEN}✅ Directories created${NC}"

# 6. Make scripts executable
echo -e "\n${YELLOW}🔧 Setting script permissions...${NC}"
chmod +x whatsapp_selenium.py
chmod +x test_selenium.py
chmod +x selenium_cron_setup.sh
chmod +x deploy.sh

echo -e "${GREEN}✅ Script permissions set${NC}"

# 7. Test the installation
echo -e "\n${YELLOW}🧪 Testing installation...${NC}"

# Test Python imports
if source venv/bin/activate && python3 -c "import selenium, webdriver_manager; print('All imports successful')"; then
    echo -e "${GREEN}✅ Python packages working correctly${NC}"
else
    echo -e "${RED}❌ Python package test failed${NC}"
    exit 1
fi

# Test Chrome/Chromium
if command_exists chromium-browser || command_exists chromium || command_exists google-chrome; then
    echo -e "${GREEN}✅ Chrome/Chromium browser found${NC}"
else
    echo -e "${RED}❌ No Chrome/Chromium browser found${NC}"
    exit 1
fi

# 8. Display next steps
echo -e "\n${GREEN}🎉 Deployment completed successfully!${NC}"
echo -e "\n${YELLOW}📋 Next Steps:${NC}"
echo "============="
echo "1. First-time setup (scan QR code):"
echo "   source venv/bin/activate"
echo "   python whatsapp_selenium.py 'Your Group Name' 'Test message' --gui"
echo ""
echo "2. Test headless mode:"
echo "   python whatsapp_selenium.py 'Your Group Name' 'Headless test'"
echo ""
echo "3. Set up cron jobs:"
echo "   ./selenium_cron_setup.sh"
echo ""
echo "4. View quick start guide:"
echo "   cat quick_start.md"

echo -e "\n${YELLOW}💡 Tips:${NC}"
echo "- For headless servers, you may need to run the first setup on a machine with GUI"
echo "- Session data will be stored in: $SCRIPT_DIR/whatsapp_profile/"
echo "- Logs will be stored in: $SCRIPT_DIR/logs/"

echo -e "\n${GREEN}🚀 Ready to send WhatsApp messages!${NC}"