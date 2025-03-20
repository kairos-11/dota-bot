from config import Config
from utils.cli.cli import CLI
from utils.database.database import Database
from utils.logger.logger import Logger
from utils.parser.parser import Parser


def main():
    cfg = Config()
    lgr = Logger(cfg)
    db = Database(cfg, lgr)
    prs = Parser(cfg, lgr, db)
    cli = CLI(cfg, lgr, db, prs)
    cli.run()
    # prs.parse_dotabuff(8179637447, 8179637500)
    # db.transform_csv()


if __name__ == "__main__":
    main()
