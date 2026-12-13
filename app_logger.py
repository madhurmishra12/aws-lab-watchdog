
import logging
from logging.handlers import RotatingFileHandler


LOG_FILE = "watchdog.log"

logger = logging.getLogger("AWSLabWatchdog")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=1_000_000,
        backupCount=3,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)


def log_scan(message):
    logger.info(message)


def log_error(message):
    logger.error(message)


if __name__ == "__main__":
    log_scan("AWS Lab Watchdog logging system initialized.")
    print("Logging system ready.")
