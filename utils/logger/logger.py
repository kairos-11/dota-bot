from datetime import date

from loguru import logger


class Logger:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, config):
        self.dir = config.log_dir
        self.level = config.log_level
        today_date = date.today()
        logger.add(
            self.dir + f"{today_date}.log",
            format="{time} | {level} | {message}",
            rotation="00:00",
            enqueue=True,
            level=f"{self.level}",
        )

    def trace(self, msg):
        logger.trace(msg)

    def debug(self, msg):
        logger.debug(msg)

    def info(self, msg):
        logger.info(msg)

    def success(self, msg):
        logger.success(msg)

    def warning(self, msg):
        logger.warning(msg)

    def error(self, msg):
        logger.error(msg)

    def critical(self, msg):
        logger.critical(msg)


def log(func):
    def wrapper(*args, **kwargs):
        print("Logged func:", func.__name__)
        return func(*args, **kwargs)

    return wrapper
