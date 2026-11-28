import logging
import datetime as dt
import os
from pathlib import Path

class Logger:

    def __init__(self, name: str):
        LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
        LOG_DIR.mkdir(parents=True, exist_ok=True)
        self.logger = logging.getLogger(name)

        if self.logger.handlers:
            return  # Logger already configured
        
        self.logger.setLevel(logging.DEBUG)

        # Create a console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.DEBUG)

        # Create a formatter and set it for the handler
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        console_handler.setFormatter(formatter)

        date_format = "%Y-%m-%d %H%M%S"
        date = dt.datetime.today().strftime(date_format)

        # Ensure the logs directory exists
        LOG_DIR = Path("logs")
        LOG_DIR.mkdir(exist_ok=True)
        file_handler = logging.FileHandler(f"logs/events_{date}.log", encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)

        # Add the handler to the logger
        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)

    def get_logger(self):
        return self.logger

    def debug(self, message: str):
        self.logger.debug(message)

    def info(self, message: str):
        self.logger.info(message)

    def warning(self, message: str):
        self.logger.warning(message)

    def error(self, message: str):
        self.logger.error(message)

    def critical(self, message: str):
        self.logger.critical(message)

    def exception(self, message: str):
        self.logger.exception(message)  # Error + stack trace