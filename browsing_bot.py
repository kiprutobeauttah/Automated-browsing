"""
DEPRECATED: This file is kept for backward compatibility.
Please use the new modular architecture:
- main.py: Entry point
- bot.py: Main bot class
- browser_manager.py: Browser lifecycle management
- actions/: Action implementations
- config.py: Configuration settings
- exceptions.py: Custom exceptions
- logger.py: Logging setup

Example:
    from bot import BrowsingBot
    from config import BrowserConfig, AppConfig
    
    with BrowsingBot() as bot:
        bot.search("Python Selenium")
        bot.take_screenshot()
"""

# For backward compatibility, import from new architecture
from bot import BrowsingBot as _BrowsingBot
from config import BrowserConfig


class BrowsingBot:
    """Legacy wrapper for backward compatibility"""
    
    def __init__(self, headless=False):
        """Initialize with legacy interface"""
        config = BrowserConfig(headless=headless)
        self._bot = _BrowsingBot(browser_config=config)
        self._bot.start()
    
    def navigate_to(self, url):
        """Navigate to URL"""
        self._bot.navigate_to(url)
    
    def search_google(self, query):
        """Search Google"""
        self._bot.search(query, "google")
    
    def get_page_title(self):
        """Get page title"""
        return self._bot.get_page_title()
    
    def take_screenshot(self, filename="screenshot.png"):
        """Take screenshot"""
        self._bot.take_screenshot(filename)
    
    def close(self):
        """Close browser"""
        self._bot.stop()


def main():
    """Legacy main function"""
    print("Note: Using legacy interface. Consider migrating to new architecture.")
    print("See main.py for examples.\n")
    
    bot = BrowsingBot(headless=False)
    
    try:
        print("Searching Google...")
        bot.search_google("Python Selenium automation")
        print(f"Page title: {bot.get_page_title()}")
        bot.take_screenshot("google_search.png")
    finally:
        bot.close()
        print("Browser closed")


if __name__ == "__main__":
    main()
