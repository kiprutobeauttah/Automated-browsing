"""
Navigation action implementation
"""
import time
from .base_action import BaseAction
from exceptions import NavigationError


class NavigationAction(BaseAction):
    """Handle page navigation"""
    
    def execute(self, url: str, wait_time: float = 1.0):
        """
        Navigate to a URL
        
        Args:
            url: Target URL
            wait_time: Time to wait after navigation
            
        Raises:
            NavigationError: If navigation fails
        """
        try:
            self.logger.info(f"Navigating to: {url}")
            self.driver.get(url)
            time.sleep(wait_time)
            self.logger.info(f"Successfully navigated to: {url}")
        except Exception as e:
            self.logger.error(f"Navigation failed: {str(e)}")
            raise NavigationError(f"Failed to navigate to {url}: {str(e)}")
    
    def get_current_url(self) -> str:
        """Get current page URL"""
        return self.driver.current_url
    
    def get_page_title(self) -> str:
        """Get current page title"""
        return self.driver.title
