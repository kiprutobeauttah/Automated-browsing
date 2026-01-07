"""
Screenshot action implementation
"""
import os
from datetime import datetime
from .base_action import BaseAction
from exceptions import ScreenshotError


class ScreenshotAction(BaseAction):
    """Handle screenshot operations"""
    
    def __init__(self, driver, wait, screenshot_dir: str = "screenshots"):
        """
        Initialize screenshot action
        
        Args:
            driver: Chrome WebDriver instance
            wait: WebDriverWait instance
            screenshot_dir: Directory to save screenshots
        """
        super().__init__(driver, wait)
        self.screenshot_dir = screenshot_dir
        os.makedirs(self.screenshot_dir, exist_ok=True)
    
    def execute(self, filename: str = None) -> str:
        """
        Take a screenshot
        
        Args:
            filename: Screenshot filename (auto-generated if None)
            
        Returns:
            Path to saved screenshot
            
        Raises:
            ScreenshotError: If screenshot fails
        """
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screenshot_{timestamp}.png"
            
            filepath = os.path.join(self.screenshot_dir, filename)
            
            self.logger.info(f"Taking screenshot: {filepath}")
            self.driver.save_screenshot(filepath)
            self.logger.info(f"Screenshot saved: {filepath}")
            
            return filepath
            
        except Exception as e:
            self.logger.error(f"Screenshot failed: {str(e)}")
            raise ScreenshotError(f"Failed to take screenshot: {str(e)}")
