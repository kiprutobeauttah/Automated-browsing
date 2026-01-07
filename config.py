"""
Configuration settings for the browsing bot
"""
import os
from dataclasses import dataclass


@dataclass
class BrowserConfig:
    """Browser configuration settings"""
    headless: bool = False
    no_sandbox: bool = True
    disable_dev_shm: bool = True
    window_size: str = "1920,1080"
    implicit_wait: int = 10
    page_load_timeout: int = 30


@dataclass
class AppConfig:
    """Application configuration settings"""
    screenshot_dir: str = "screenshots"
    log_level: str = "INFO"
    default_wait_time: int = 10
    
    def __post_init__(self):
        """Create necessary directories"""
        os.makedirs(self.screenshot_dir, exist_ok=True)
