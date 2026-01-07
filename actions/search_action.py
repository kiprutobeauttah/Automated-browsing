"""
Search action implementation
"""
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from .base_action import BaseAction
from exceptions import ElementNotFoundError


class SearchAction(BaseAction):
    """Handle search operations"""
    
    def execute(self, query: str, search_engine: str = "google"):
        """
        Perform a search
        
        Args:
            query: Search query
            search_engine: Search engine to use (default: google)
            
        Raises:
            ElementNotFoundError: If search box not found
        """
        if search_engine.lower() == "google":
            self._search_google(query)
        else:
            raise ValueError(f"Unsupported search engine: {search_engine}")
    
    def _search_google(self, query: str):
        """
        Perform Google search
        
        Args:
            query: Search query
        """
        try:
            self.logger.info(f"Searching Google for: {query}")
            self.driver.get("https://www.google.com")
            
            search_box = self.wait.until(
                EC.presence_of_element_located((By.NAME, "q"))
            )
            
            search_box.clear()
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            
            time.sleep(2)
            self.logger.info(f"Search completed for: {query}")
            
        except Exception as e:
            self.logger.error(f"Search failed: {str(e)}")
            raise ElementNotFoundError(f"Failed to perform search: {str(e)}")
