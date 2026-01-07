# Selenium Browsing Bot

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Selenium](https://img.shields.io/badge/selenium-4.16.0-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Code Style](https://img.shields.io/badge/code%20style-black-000000.svg)
![Maintenance](https://img.shields.io/badge/maintained-yes-green.svg)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)

A professional web automation framework built with Selenium WebDriver, featuring a modular architecture with separation of concerns, comprehensive error handling, and logging.

## Architecture

```
.
├── main.py                 # Entry point with usage examples
├── bot.py                  # Main bot orchestrator
├── browser_manager.py      # Browser lifecycle management
├── config.py              # Configuration settings
├── logger.py              # Logging setup
├── exceptions.py          # Custom exceptions
├── actions/               # Action implementations
│   ├── __init__.py
│   ├── base_action.py     # Abstract base class
│   ├── navigation_action.py
│   ├── search_action.py
│   └── screenshot_action.py
├── browsing_bot.py        # Legacy compatibility wrapper
└── requirements.txt       # Dependencies
```

## Features

- **Modular Architecture**: Separation of concerns with dedicated modules
- **Action Pattern**: Extensible action-based design
- **Configuration Management**: Centralized settings via dataclasses
- **Error Handling**: Custom exceptions for different failure scenarios
- **Logging**: Comprehensive logging throughout the application
- **Context Manager**: Automatic resource cleanup
- **Type Hints**: Full type annotations for better IDE support

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Basic Example

```python
from bot import BrowsingBot
from config import BrowserConfig, AppConfig

# Configure settings
browser_config = BrowserConfig(headless=False)
app_config = AppConfig(screenshot_dir="screenshots")

# Use context manager for automatic cleanup
with BrowsingBot(browser_config, app_config) as bot:
    bot.search("Python Selenium automation")
    bot.take_screenshot("search_result.png")
    print(f"Page title: {bot.get_page_title()}")
```

### Advanced Configuration

```python
from bot import BrowsingBot
from config import BrowserConfig, AppConfig

browser_config = BrowserConfig(
    headless=True,
    window_size="1920,1080",
    implicit_wait=15,
    page_load_timeout=30
)

app_config = AppConfig(
    screenshot_dir="screenshots",
    log_level="DEBUG"
)

with BrowsingBot(browser_config, app_config) as bot:
    bot.navigate_to("https://example.com")
    bot.take_screenshot()
```

### Running Examples

```bash
python main.py
```

## Configuration Options

### BrowserConfig

- `headless`: Run browser in headless mode (default: False)
- `no_sandbox`: Disable sandbox (default: True)
- `disable_dev_shm`: Disable /dev/shm usage (default: True)
- `window_size`: Browser window size (default: "1920,1080")
- `implicit_wait`: Implicit wait timeout in seconds (default: 10)
- `page_load_timeout`: Page load timeout in seconds (default: 30)

### AppConfig

- `screenshot_dir`: Directory for screenshots (default: "screenshots")
- `log_level`: Logging level (default: "INFO")
- `default_wait_time`: Default wait time in seconds (default: 10)

## Extending the Bot

### Creating Custom Actions

```python
from actions.base_action import BaseAction

class CustomAction(BaseAction):
    def execute(self, *args, **kwargs):
        self.logger.info("Executing custom action")
        # Your implementation here
```

### Adding New Actions to Bot

```python
# In bot.py
from actions import CustomAction

class BrowsingBot:
    def start(self):
        # ... existing code ...
        self._custom = CustomAction(driver, wait)
    
    def custom_action(self, *args, **kwargs):
        return self._custom.execute(*args, **kwargs)
```

## Error Handling

The framework provides custom exceptions:

- `BrowsingBotException`: Base exception
- `BrowserInitializationError`: Browser startup failures
- `NavigationError`: Navigation failures
- `ElementNotFoundError`: Element location failures
- `ScreenshotError`: Screenshot failures

```python
from exceptions import BrowsingBotException

try:
    with BrowsingBot() as bot:
        bot.search("test query")
except BrowsingBotException as e:
    print(f"Bot error: {e}")
```

## Logging

Logs are output to console with timestamps and log levels. Configure via `AppConfig`:

```python
app_config = AppConfig(log_level="DEBUG")  # DEBUG, INFO, WARNING, ERROR, CRITICAL
```

## Legacy Compatibility

The original `browsing_bot.py` is maintained for backward compatibility but wraps the new architecture. Consider migrating to the new API for better features and maintainability.

## License

MIT
