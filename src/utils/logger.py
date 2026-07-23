import logging
import os
from src.utils.config import LOG_PATH


def setup_logger():

    # Create logs folder if it does not exist
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

    # Create logger
    logger = logging.getLogger("Spotify_ETL")
    logger.setLevel(logging.INFO)

    # Avoid duplicate handlers
    if logger.handlers:
        return logger


    # Log format
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )


    # File handler
    file_handler = logging.FileHandler(
        LOG_PATH,
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)


    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)


    # Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)


    return logger