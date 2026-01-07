"""
Base action class for browser actions
"""
from abc import ABC, abstractmethod
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

from logger import setup_logger


class BaseAction(ABC):
    """Abstract base class for browser actions"""
    
    def __init__(self, driver: webdriver.Chrome, wait: WebDriverWait):
        """
        Initialize base action
        
        Args:
            driver: Chrome WebDriver instance
            wait: WebDriverWait instance
        """
        self.driver = driver
        self.wait = wait
        self.logger = setup_logger(self.__class__.__name__)
    
    @abstractmethod
    def execute(self, *args, **kwargs):
        """Execute the action"""
        pass
