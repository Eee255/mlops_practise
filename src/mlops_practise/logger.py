import logging  # Python's built-in logging library. We do not need to install it using uv.
from pathlib import Path # Used to handle file and directory paths across Windows and Linux.
from logging.handlers import RotatingFileHandler # Prevents log files from growing indefinitely, which is important in production applications.

# Create the log directory
LOG_DIR = Path('logs')
LOG_DIR.mkdir(parents=True, exist_ok=True)

'''
Creates a logs folder relative to the current working directory.
- parents=True — Creates missing parent directories if necessary.
- exist_ok=True — Prevents an error if the directory already exists.

'''

LOG_FILE = LOG_DIR / "application.log" # Defines the location where our application logs will be stored.

# Define the logging format
LOG_FORMAT = (
    "%(asctime)s | %(levelname)s | "
    "%(name)s | %(lineno)d | %(message)s"
)

'''
Attribute	Information captured
asctime	     Date and time
levelname	 INFO, WARNING, ERROR, etc.
name	     Module or logger name
lineno	     Line number
message	     Actual log message

'''

# Configure logging

logging.basicConfig(
    level=logging.INFO,
    format=LOG_FORMAT, # Sets the minimum logging level to INFO and applies our format.
    handlers=[
        RotatingFileHandler(
            LOG_FILE,
            maxBytes=5 * 1024 * 1024,
            backupCount=3,
            encoding="utf-8"
        ), # Each log file can grow to approximately 5 MB before being rotated. It retains up to three backup files.
        logging.StreamHandler() # Displays logs in the terminal as well as saving them to the log file.
    ]
)


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)

'''
This reusable function allows each component of our ML pipeline to have its own named logger.

For example, in the future, our data ingestion module will use:
logger = get_logger(__name__)


This helps us identify which component generated a particular log message.

'''

'''
if __name__ == "__main__":
    logger = get_logger(__name__)

    logger.info("Application started successfully")
    logger.warning("This is a warning message")
    logger.error("This is an error message")

'''