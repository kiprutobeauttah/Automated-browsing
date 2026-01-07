"""
Browser management and driver initialization
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from typing import Optional

from config import BrowserConfig
from logger import setup_logger
from exceptions import BrowserInitializationError


class BrowserManager:
    """Manages browser driver lifecycle and configuration"""
    
    def __init__(self, config: BrowserConfig):
        """
        Initialize browser manager
        
        Args:
            config: Browser configuration settings
        """
        self.config = config
        self.logger = setup_logger(self.__class__.__name__)
        self._driver: Optional[webdriver.Chrome] = None
        self._wait: Optional[WebDriverWait] = None
    
    def initialize(self) -> webdriver.Chrome:
        """
        Initialize and configure Chrome driver
        
        Returns:
            Configured Chrome WebDriver instance
            
        Raises:
            BrowserInitializationError: If driver initialization fails
        """
        try:
            self.logger.info("Initializing Chrome driver...")
            options = self._get_chrome_options()
            service = Service(ChromeDriverManager().install())
            
            self._driver = webdriver.Chrome(service=service, options=options)
            self._driver.implicitly_wait(self.config.implicit_wait)
            self._driver.set_page_load_timeout(self.config.page_load_timeout)
            
            self._wait = WebDriverWait(self._driver, self.config.implicit_wait)
            
            self.logger.info("Chrome driver initialized successfully")
            return self._driver
            
        except Exception as e:
            self.logger.error(f"Failed to initialize browser: {str(e)}")
            raise BrowserInitializationError(f"Browser initialization failed: {str(e)}")
    
    def _get_chrome_options(self) -> webdriver.ChromeOptions:
        """
        Configure Chrome options
        
        Returns:
            Configured ChromeOptions instance
        """
        options = webdriver.ChromeOptions()
        
        if self.config.headless:
            options.add_argument('--headless')
            self.logger.debug("Headless mode enabled")
        
        if self.config.no_sandbox:
            options.add_argument('--no-sandbox')
        
        if self.config.disable_dev_shm:
            options.add_argument('--disable-dev-shm-usage')
        
        options.add_argument(f'--window-size={self.config.window_size}')
        
        return options
    
    @property
    def driver(self) -> webdriver.Chrome:
        """Get the driver instance"""
        if self._driver is None:
            raise BrowserInitializationError("Driver not initialized. Call initialize() first.")
        return self._driver
    
    @property
    def wait(self) -> WebDriverWait:
        """Get the WebDriverWait instance"""
        if self._wait is None:
            raise BrowserInitializationError("Wait not initialized. Call initialize() first.")
        return self._wait
    
    def close(self):
        """Close the browser and cleanup resources"""
        if self._driver:
            try:
                self.logger.info("Closing browser...")
                self._driver.quit()
                self.logger.info("Browser closed successfully")
            except Exception as e:
                self.logger.error(f"Error closing browser: {str(e)}")
            finally:
                self._driver = None
                self._wait = None
