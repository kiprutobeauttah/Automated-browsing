"""
Main entry point for the browsing bot application
"""
import time
from bot import BrowsingBot
from config import BrowserConfig, AppConfig
from exceptions import BrowsingBotException


def example_usage():
    """Demonstrate bot usage"""
    
    # Configure browser and app settings
    browser_config = BrowserConfig(
        headless=False,
        window_size="1920,1080"
    )
    
    app_config = AppConfig(
        screenshot_dir="screenshots",
        log_level="INFO"
    )
    
    # Use context manager for automatic cleanup
    try:
        with BrowsingBot(browser_config, app_config) as bot:
            # Example 1: Search Google
            print("\n=== Example 1: Google Search ===")
            bot.search("Python Selenium automation")
            print(f"Page title: {bot.get_page_title()}")
            bot.take_screenshot("google_search.png")
            
            time.sleep(2)
            
            # Example 2: Navigate to a website
            print("\n=== Example 2: Navigate to Website ===")
            bot.navigate_to("https://www.python.org")
            print(f"Current URL: {bot.get_current_url()}")
            print(f"Page title: {bot.get_page_title()}")
            bot.take_screenshot("python_org.png")
            
            time.sleep(2)
            
            print("\n=== All examples completed successfully ===")
            
    except BrowsingBotException as e:
        print(f"Bot error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    example_usage()
