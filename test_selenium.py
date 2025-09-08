#!/usr/bin/env python3
"""
Test script for WhatsApp Selenium automation
"""

from whatsapp_selenium import WhatsAppSelenium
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
        logging.FileHandler(os.path.join(logs_dir, 'test_selenium.log')),
        logging.StreamHandler()
    ]
)

def test_with_gui():
    """Test with GUI to scan QR code and save session"""
    print("Testing with GUI - Please scan QR code when prompted")
    logging.info("Starting GUI test")
    
    wa = WhatsAppSelenium(headless=False)
    
    try:
        if wa.setup_driver():
            if wa.login_whatsapp():
                print("✅ Login successful! Session saved for headless mode.")
                logging.info("GUI login successful")
                
                # Test message (replace with your group name)
                group_name = input("Enter your test group name: ")
                if group_name:
                    test_message = "🤖 Test message from Selenium WhatsApp Bot!"
                    if wa.send_group_message(group_name, test_message):
                        logging.info(f"Test message sent to {group_name}")
                    else:
                        logging.error(f"Failed to send test message to {group_name}")
            else:
                print("❌ Login failed")
                logging.error("GUI login failed")
        else:
            print("❌ WebDriver setup failed")
            logging.error("WebDriver setup failed in GUI test")
    except Exception as e:
        print(f"❌ GUI test error: {e}")
        logging.error(f"GUI test failed with exception: {e}")
    finally:
        wa.close()

def test_headless():
    """Test headless mode (requires previous GUI login)"""
    print("Testing headless mode...")
    logging.info("Starting headless test")
    
    wa = WhatsAppSelenium(headless=True)
    
    try:
        if wa.setup_driver():
            if wa.login_whatsapp():
                print("✅ Headless login successful!")
                logging.info("Headless login successful")
                
                group_name = input("Enter your test group name: ")
                if group_name:
                    test_message = "🤖 Headless test message from Selenium Bot!"
                    if wa.send_group_message(group_name, test_message):
                        logging.info(f"Headless test message sent to {group_name}")
                    else:
                        logging.error(f"Failed to send headless test message to {group_name}")
            else:
                print("❌ Headless login failed. Run GUI test first.")
                logging.error("Headless login failed - no saved session")
        else:
            print("❌ WebDriver setup failed")
            logging.error("WebDriver setup failed in headless test")
    except Exception as e:
        print(f"❌ Headless test error: {e}")
        logging.error(f"Headless test failed with exception: {e}")
    finally:
        wa.close()

def main():
    print("WhatsApp Selenium Test")
    print("=====================")
    print("1. Test with GUI (scan QR code)")
    print("2. Test headless mode")
    
    choice = input("Choose option (1 or 2): ")
    
    if choice == "1":
        test_with_gui()
    elif choice == "2":
        test_headless()
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()