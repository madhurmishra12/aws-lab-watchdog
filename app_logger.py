import logging

logging.basicConfig(
    filename="watchdog.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger("AWSLabWatchdog")


def log_scan(message):
    logger.info(message)


def log_error(message):
    logger.error(message)


if __name__ == "__main__":
    log_scan("AWS Lab Watchdog logging system initialized.")
    print("Logging system ready.")
