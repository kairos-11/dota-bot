import asyncio

from bot.bot import TelegramBot
from config import Config
from utils.database.database import Database
from utils.logger.logger import Logger


async def main():
    cfg = Config()
    lgr = Logger(cfg)
    db = Database(cfg, lgr)
    bot = TelegramBot(cfg, lgr, db)
    # prs = Parser(cfg, lgr, db)
    # cli = CLI(cfg, lgr, db, prs)
    # cli.run()
    await bot.run()
    # prs.parse_dotabuff(8179637447, 8179637500)
    # db.transform_csv()


if __name__ == "__main__":
    asyncio.run(main())
