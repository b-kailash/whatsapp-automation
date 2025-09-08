#!/usr/bin/env python3
"""
Debug version of WhatsApp Selenium - helps diagnose issues
"""

import subprocess
import sys
import os
import logging

# Setup logging
script_dir = os.path.dirname(os.path.abspath(__file__))
logs_dir = os.path.join(script_dir, 'logs')
os.makedirs(logs_dir, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(logs_dir, 'debug_selenium.log')),
        logging.StreamHandler()
    ]
)

def check_chrome_installation():
    """Check Chrome/Chromium installation"""
    print("🔍 Checking Chrome/Chromium installation...")
    
    browsers = [
        ('google-chrome', 'Google Chrome'),
        ('chromium-browser', 'Chromium Browser'),
        ('chromium', 'Chromium')
    ]
    
    found = False
    for cmd, name in browsers:
        try:
            result = subprocess.run([cmd, '--version'], capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                print(f"✅ {name}: {result.stdout.strip()}")
                found = True
            else:
                print(f"❌ {name}: Not working")
        except (subprocess.TimeoutExpired, FileNotFoundError) as e:
            print(f"❌ {name}: Not found")
            logging.error(f"Browser check failed for {name}: {e}")
    
    return found

def check_selenium_imports():
    """Check Selenium imports"""
    print("\n🐍 Checking Selenium imports...")
    
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        print("✅ All Selenium imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        logging.error(f"Selenium import failed: {e}")
        return False

def test_minimal_chrome():
    """Test minimal Chrome setup"""
    print("\n🧪 Testing minimal Chrome setup...")
    
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        
        options = Options()
        options.add_argument('--headless=new')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        
        print("Creating ChromeDriver service...")
        service = Service(ChromeDriverManager().install())
        
        print("Initializing Chrome WebDriver...")
        driver = webdriver.Chrome(service=service, options=options)
        
        print("Testing navigation...")
        driver.get("https://www.google.com")
        
        print(f"✅ Success! Page title: {driver.title}")
        driver.quit()
        return True
        
    except Exception as e:
        print(f"❌ Chrome test failed: {e}")
        logging.error(f"Chrome WebDriver test failed: {e}")
        return False

def check_system_resources():
    """Check system resources"""
    print("\n💾 Checking system resources...")
    
    try:
        import shutil
        
        # Check disk space
        total, used, free = shutil.disk_usage('/')
        free_gb = free // (1024**3)
        print(f"💽 Free disk space: {free_gb}GB")
        
        # Check memory
        with open('/proc/meminfo', 'r') as f:
            meminfo = f.read()
            for line in meminfo.split('\n'):
                if 'MemAvailable:' in line:
                    mem_kb = int(line.split()[1])
                    mem_mb = mem_kb // 1024
                    print(f"💾 Available memory: {mem_mb}MB")
                    break
        
        return True
    except Exception as e:
        print(f"❌ Resource check failed: {e}")
        logging.error(f"System resource check failed: {e}")
        return False

def main():
    """Main debug function"""
    print("🔧 WhatsApp Selenium Debug Tool")
    print("==============================")
    
    all_good = True
    
    # Check Chrome
    if not check_chrome_installation():
        all_good = False
        print("\n💡 Fix: Install Chrome/Chromium:")
        print("sudo apt update && sudo apt install chromium-browser")
    
    # Check Selenium
    if not check_selenium_imports():
        all_good = False
        print("\n💡 Fix: Install Selenium:")
        print("pip install selenium webdriver-manager")
    
    # Check resources
    check_system_resources()
    
    # Test minimal setup
    if all_good:
        if test_minimal_chrome():
            print("\n🎉 Chrome WebDriver is working!")
            print("Try running whatsapp_selenium.py again")
        else:
            print("\n🚨 Chrome WebDriver has issues")
            print("Try these fixes:")
            print("1. sudo apt update && sudo apt upgrade")
            print("2. sudo apt install --reinstall chromium-browser")
            print("3. Check /tmp permissions: ls -la /tmp")
    
    print("\n📋 Common Solutions:")
    print("===================")
    print("1. Chrome crashes: Add more --disable-* flags")
    print("2. Permission denied: Check /tmp and profile directory permissions")
    print("3. Memory issues: Add swap space or use lighter options")
    print("4. Network issues: Check internet connection")

if __name__ == "__main__":
    main()