"""
Main browsing bot implementation
"""
from typing import Optional

from browser_manager import BrowserManager
from config import BrowserConfig, AppConfig
from actions import NavigationAction, SearchAction, ScreenshotAction
from logger import setup_logger


class BrowsingBot:
    """
    Main browsing bot class that orchestrates browser actions
    """
    
    def __init__(
        self,
        browser_config: Optional[BrowserConfig] = None,
        app_config: Optional[AppConfig] = None
    ):
        """
        Initialize the browsing bot
        
        Args:
            browser_config: Browser configuration settings
            app_config: Application configuration settings
        """
        self.browser_config = browser_config or BrowserConfig()
        self.app_config = app_config or AppConfig()
        self.logger = setup_logger(self.__class__.__name__, self.app_config.log_level)
        
        self.browser_manager = BrowserManager(self.browser_config)
        self._navigation: Optional[NavigationAction] = None
        self._search: Optional[SearchAction] = None
        self._screenshot: Optional[ScreenshotAction] = None
    
    def start(self):
        """Initialize browser and actions"""
        self.logger.info("Starting browsing bot...")
        driver = self.browser_manager.initialize()
        wait = self.browser_manager.wait
        
        self._navigation = NavigationAction(driver, wait)
        self._search = SearchAction(driver, wait)
        self._screenshot = ScreenshotAction(
            driver, wait, self.app_config.screenshot_dir
        )
        
        self.logger.info("Browsing bot started successfully")
    
    def navigate_to(self, url: str, wait_time: float = 1.0):
        """
        Navigate to a URL
        
        Args:
            url: Target URL
            wait_time: Time to wait after navigation
        """
        self._navigation.execute(url, wait_time)
    
    def search(self, query: str, search_engine: str = "google"):
        """
        Perform a search
        
        Args:
            query: Search query
            search_engine: Search engine to use
        """
        self._search.execute(query, search_engine)
    
    def take_screenshot(self, filename: str = None) -> str:
        """
        Take a screenshot
        
        Args:
            filename: Screenshot filename (auto-generated if None)
            
        Returns:
            Path to saved screenshot
        """
        return self._screenshot.execute(filename)
    
    def get_page_title(self) -> str:
        """Get current page title"""
        return self._navigation.get_page_title()
    
    def get_current_url(self) -> str:
        """Get current page URL"""
        return self._navigation.get_current_url()
    
    def stop(self):
        """Stop the bot and close browser"""
        self.logger.info("Stopping browsing bot...")
        self.browser_manager.close()
        self.logger.info("Browsing bot stopped")
    
    def __enter__(self):
        """Context manager entry"""
        self.start()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.stop()
