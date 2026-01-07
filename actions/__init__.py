"""
Browser actions module
"""
from .base_action import BaseAction
from .navigation_action import NavigationAction
from .search_action import SearchAction
from .screenshot_action import ScreenshotAction

__all__ = [
    'BaseAction',
    'NavigationAction',
    'SearchAction',
    'ScreenshotAction'
]
