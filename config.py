import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    def __init__(self):
        TELEGRAM_BOT_API_TOKEN = os.getenv("TELEGRAM_BOT_API_TOKEN")
        if not TELEGRAM_BOT_API_TOKEN:
            raise ValueError(
                "Telegram bot api token is not set in '.env' file. Did you rename '.env.example' to '.env'?"
            )
        LOG_LEVEL = os.getenv("LOG_LEVEL", "WARNING")
        LOG_DIR = os.getenv("LOG_DIR", "/logs/")
        DATA_RAW_DIR = os.getenv("DATA_RAW_DIR", "/data/raw/")
        DATA_PROCESSED_DIR = os.getenv(
            "DATA_PROCESSED_DIR",
            "/data/processed/",
        )
        PARSER_SLEEP_AFTER_429 = os.getenv("PARSER_SLEEP_AFTER_429", "3")
        absolute_path = os.path.dirname(os.path.abspath(__file__))
        try:
            PARSER_SLEEP_AFTER_429 = int(PARSER_SLEEP_AFTER_429)
        except ValueError:
            raise ValueError("Time to sleep after 429 error is not set correctly.")
        self.telegram_bot_api_token = TELEGRAM_BOT_API_TOKEN
        self.log_level = LOG_LEVEL
        self.log_dir = absolute_path + LOG_DIR
        self.data_raw_dir = absolute_path + DATA_RAW_DIR
        self.data_processed_dir = absolute_path + DATA_PROCESSED_DIR
        self.parser_sleep_after_429 = PARSER_SLEEP_AFTER_429
