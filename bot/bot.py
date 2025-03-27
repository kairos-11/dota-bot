from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand

from bot.handlers import routers
from bot.middlewares.db_middleware import DatabaseMiddleware
from utils.database.database import Database


class TelegramBot:
    def __init__(self, config, logger, db: Database):
        self.bot = Bot(token=config.telegram_bot_api_token)
        self.logger = logger
        self.db = db
        self.dp = Dispatcher()

        self.dp.update.middleware(DatabaseMiddleware(db))

        for rtr in routers:
            self.dp.include_router(rtr)

    async def setup_bot_commands(self):
        bot_commands = [
            BotCommand(command="/start", description="start"),
            BotCommand(command="/match", description="pick heroes"),
            BotCommand(command="/find", description="find match by id"),
        ]
        await self.bot.set_my_commands(bot_commands)

    async def run(self):
        self.dp.startup.register(self.setup_bot_commands)
        await self.dp.start_polling(self.bot)
