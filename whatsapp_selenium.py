#!/usr/bin/env python3
"""
WhatsApp Selenium Scheduler - Better for headless Debian servers
Uses selenium WebDriver instead of pyautogui for better headless support
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time
import logging
import sys
import os

# Setup logging
script_dir = os.path.dirname(os.path.abspath(__file__))
logs_dir = os.path.join(script_dir, 'logs')
os.makedirs(logs_dir, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(logs_dir, 'whatsapp_selenium.log')),
        logging.StreamHandler()
    ]
)

class WhatsAppSelenium:
    def __init__(self, headless=True):
        self.driver = None
        self.headless = headless
        # Get the directory where this script is located
        self.script_dir = os.path.dirname(os.path.abspath(__file__))
        self.profile_dir = os.path.join(self.script_dir, 'whatsapp_profile')
        
    def setup_driver(self):
        """Setup Chrome WebDriver with appropriate options"""
        chrome_options = Options()
        
        # Essential Chrome options for Linux stability
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-web-security')
        chrome_options.add_argument('--disable-features=VizDisplayCompositor')
        chrome_options.add_argument('--disable-background-timer-throttling')
        chrome_options.add_argument('--disable-backgrounding-occluded-windows')
        chrome_options.add_argument('--disable-renderer-backgrounding')
        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument('--disable-plugins')
        chrome_options.add_argument('--disable-ipc-flooding-protection')
        chrome_options.add_argument('--window-size=1920,1080')
        chrome_options.add_argument('--start-maximized')
        chrome_options.add_argument('--remote-debugging-port=9222')
        
        if self.headless:
            chrome_options.add_argument('--headless=new')
            chrome_options.add_argument('--disable-software-rasterizer')
            
        chrome_options.add_argument(f'--user-data-dir={self.profile_dir}')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Add prefs to disable notifications and other popups
        prefs = {
            "profile.default_content_setting_values.notifications": 2,
            "profile.default_content_settings.popups": 0,
            "profile.managed_default_content_settings.images": 2
        }
        chrome_options.add_experimental_option("prefs", prefs)
        
        try:
            # Create profile directory if it doesn't exist
            os.makedirs(self.profile_dir, exist_ok=True)
            logging.info(f"Using profile directory: {self.profile_dir}")
            
            # Try to get chrome driver
            try:
                service = Service(ChromeDriverManager().install())
                logging.info(f"ChromeDriver service created")
            except Exception as e:
                logging.error(f"Failed to get ChromeDriver: {e}")
                return False
            
            # Initialize driver with timeout
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # Set page load timeout
            self.driver.set_page_load_timeout(60)
            self.driver.implicitly_wait(15)
            
            # Remove webdriver property
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            logging.info("WebDriver initialized successfully")
            return True
            
        except Exception as e:
            logging.error(f"Failed to initialize WebDriver: {e}")
            logging.error(f"Chrome options used: {chrome_options.arguments}")
            return False
    
    def login_whatsapp(self):
        """Open WhatsApp Web and handle login"""
        try:
            self.driver.get("https://web.whatsapp.com")
            logging.info("Opened WhatsApp Web")
            
            # Wait for page to load completely
            time.sleep(3)
            
            # Try multiple selectors for login detection
            login_selectors = [
                '//div[@data-testid="chat-list"]',
                '//div[contains(@class, "two-factor-verification")]',
                '//div[@id="side"]',
                '//div[contains(@class, "landing-main")]',
                '//span[contains(text(), "WhatsApp Web")]'
            ]
            
            # Check if already logged in
            for selector in login_selectors[:3]:  # Only check logged-in selectors
                try:
                    WebDriverWait(self.driver, 3).until(
                        EC.presence_of_element_located((By.XPATH, selector))
                    )
                    logging.info("Already logged in!")
                    return True
                except:
                    continue
            
            if not self.headless:
                logging.info("Please scan the QR code to login...")
                
                # Wait for QR code to appear first
                try:
                    WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((By.XPATH, '//canvas[@aria-label="Scan me!"]'))
                    )
                    logging.info("QR code detected, waiting for scan...")
                except:
                    logging.info("QR code not found, but continuing...")
                
                # Wait for successful login with multiple possible indicators
                login_success = False
                wait_time = 90  # Increased wait time
                
                for attempt in range(wait_time):
                    try:
                        # Check for any of the login success indicators
                        for selector in login_selectors[:3]:
                            try:
                                element = self.driver.find_element(By.XPATH, selector)
                                if element and element.is_displayed():
                                    logging.info(f"Login successful! Found element: {selector}")
                                    time.sleep(2)  # Give it time to fully load
                                    return True
                            except:
                                continue
                        
                        # Check if QR code still exists (means not logged in yet)
                        try:
                            qr_code = self.driver.find_element(By.XPATH, '//canvas[@aria-label="Scan me!"]')
                            if attempt % 10 == 0:  # Log every 10 seconds
                                logging.info(f"Still waiting for QR scan... ({attempt}s)")
                        except:
                            # QR code disappeared, might be logging in
                            logging.info("QR code disappeared, checking login status...")
                        
                        time.sleep(1)
                        
                    except Exception as e:
                        if attempt % 15 == 0:  # Log every 15 seconds
                            logging.info(f"Waiting for login... ({attempt}s)")
                        time.sleep(1)
                
                logging.error("Login timeout - QR code might not have been scanned properly")
                return False
                
            else:
                # For headless mode, wait and check if session exists
                logging.info("Waiting for saved session...")
                try:
                    for selector in login_selectors[:3]:
                        try:
                            WebDriverWait(self.driver, 5).until(
                                EC.presence_of_element_located((By.XPATH, selector))
                            )
                            logging.info("Session restored successfully")
                            return True
                        except:
                            continue
                    
                    logging.error("No saved session found. Please run with --gui first to scan QR code")
                    return False
                    
                except Exception as e:
                    logging.error(f"Session check failed: {e}")
                    return False
            
        except Exception as e:
            logging.error(f"Login failed: {e}")
            logging.error(f"Current URL: {self.driver.current_url if self.driver else 'No driver'}")
            return False
    
    def send_group_message(self, group_name, message):
        """Send message to WhatsApp group"""
        try:
            logging.info(f"Attempting to send message to group: {group_name}")
            
            # Wait for chat interface to be fully loaded
            time.sleep(3)
            
            # Multiple search box selectors to try
            search_selectors = [
                '//div[@contenteditable="true"][@data-tab="3"]',
                '//div[@contenteditable="true"][contains(@title, "Search")]',
                '//div[contains(@class, "copyable-text")][@contenteditable="true"]',
                '//input[@placeholder="Search or start new chat"]',
                '//div[@role="textbox"][@contenteditable="true"]'
            ]
            
            search_box = None
            for selector in search_selectors:
                try:
                    search_box = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    logging.info(f"Found search box with selector: {selector}")
                    break
                except:
                    continue
            
            if not search_box:
                logging.error("Could not find search box")
                return False
            
            # Clear any existing text and search
            search_box.click()
            time.sleep(1)
            search_box.clear()
            search_box.send_keys(group_name)
            logging.info(f"Searching for group: {group_name}")
            time.sleep(3)  # Wait for search results
            
            # Try multiple selectors for finding the group
            group_selectors = [
                f'//span[@title="{group_name}"]',
                f'//span[contains(text(), "{group_name}")]',
                f'//div[contains(@title, "{group_name}")]',
                f'//div[contains(text(), "{group_name}")]'
            ]
            
            group_chat = None
            for selector in group_selectors:
                try:
                    group_chat = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    logging.info(f"Found group with selector: {selector}")
                    break
                except:
                    continue
            
            if not group_chat:
                logging.error(f"Could not find group '{group_name}' in search results")
                return False
            
            # Click on the group
            group_chat.click()
            logging.info("Clicked on group chat")
            time.sleep(3)
            
            # Multiple message box selectors to try
            message_selectors = [
                '//div[@contenteditable="true"][@data-tab="10"]',
                '//div[@contenteditable="true"][@role="textbox"]',
                '//div[contains(@class, "copyable-text")][@contenteditable="true"]',
                '//div[@aria-label="Type a message"]',
                '//div[@title="Type a message"]'
            ]
            
            message_box = None
            for selector in message_selectors:
                try:
                    message_box = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    logging.info(f"Found message box with selector: {selector}")
                    break
                except:
                    continue
            
            if not message_box:
                logging.error("Could not find message input box")
                return False
            
            # Send message
            message_box.click()
            time.sleep(1)
            message_box.clear()
            message_box.send_keys(message)
            time.sleep(1)
            
            # Try to send message with Enter key
            message_box.send_keys(Keys.RETURN)
            
            logging.info(f"Message sent to group '{group_name}': {message}")
            time.sleep(2)  # Wait for message to be sent
            return True
            
        except Exception as e:
            logging.error(f"Failed to send message: {e}")
            logging.error(f"Current URL: {self.driver.current_url if self.driver else 'No driver'}")
            
            # Try to get page source for debugging
            try:
                if self.driver:
                    logging.error(f"Page title: {self.driver.title}")
            except:
                pass
            
            return False
    
    def close(self):
        """Close the WebDriver"""
        if self.driver:
            self.driver.quit()
            logging.info("WebDriver closed")

def main():
    """Main function"""
    if len(sys.argv) < 3:
        print("Usage: python whatsapp_selenium.py <group_name> <message> [--gui]")
        print("Example: python whatsapp_selenium.py 'My Group' 'Hello everyone!'")
        return
    
    group_name = sys.argv[1]
    message = sys.argv[2]
    headless = '--gui' not in sys.argv
    
    wa = WhatsAppSelenium(headless=headless)
    
    try:
        if wa.setup_driver():
            if wa.login_whatsapp():
                wa.send_group_message(group_name, message)
            else:
                logging.error("Failed to login to WhatsApp")
        else:
            logging.error("Failed to setup WebDriver")
    finally:
        wa.close()

if __name__ == "__main__":
    main()