"""
Custom exceptions for the browsing bot
"""


class BrowsingBotException(Exception):
    """Base exception for browsing bot"""
    pass


class BrowserInitializationError(BrowsingBotException):
    """Raised when browser fails to initialize"""
    pass


class NavigationError(BrowsingBotException):
    """Raised when navigation fails"""
    pass


class ElementNotFoundError(BrowsingBotException):
    """Raised when element cannot be found"""
    pass


class ScreenshotError(BrowsingBotException):
    """Raised when screenshot fails"""
    pass
