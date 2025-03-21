from config import Config
from models.ability_draft import AbilityDraftMatch
from models.base import Hero, History, Match
from utils.database.database import Database
from utils.logger.logger import Logger
from utils.parser.parser import Parser


class CLI:
    def __init__(self, cfg, lgr, db, prs):
        self.history = History()
        self.cfg = cfg
        self.lgr = lgr
        self.db = db
        self.prs = prs

    def input_match(self):
        while True:
            try:
                id = int(input("Введите id матча: "))
            except ValueError:
                continue
            else:
                break
        mode = input("Введите режим матча: ")
        result = input("Введите результат матча (Radiant/Dire Victory): ")
        radiant_kills = input("Введите количество убийств стороны света: ")
        dire_kills = input("Введите количество убийств стороны тьмы: ")
        duration = input("Введите продолжительность матча: ")
        radiant_heroes_names = input(
            "Введите героев, игравших за сторону света (через пробел): "
        ).split()
        radiant_heroes = []
        for radiant_hero_name in radiant_heroes_names:
            radiant_heroes.append(Hero(id=None, name=radiant_hero_name))
        dire_heroes_names = input(
            "Введите героев, игравших за сторону тьмы (через пробел): "
        ).split()
        dire_heroes = []
        for dire_hero_name in dire_heroes_names:
            dire_heroes.append(Hero(id=None, name=dire_hero_name))
        match = Match(
            id,
            mode,
            result,
            radiant_kills,
            dire_kills,
            duration,
            radiant_heroes,
            dire_heroes,
        )
        return match

    def help(self):
        print("Меню:")
        print("1. Добавить матч")
        print("2. Изменить матч")
        print("3. Удалить матч")
        print("4. Просмотреть матчи")
        print("5. Просмотреть меню")
        print("6. Сохранить введённые данные")
        print("7. Сформировать processed.csv")
        print("8. Запустить парсер матчей")
        print("9. Выход")

    def run(self):
        self.help()
        cfg = Config()
        lgr = Logger(cfg)
        db = Database(cfg, lgr)
        while True:
            choice = input("Выберите действие: ")
            match choice:
                case "1":
                    match = self.input_match()
                    self.history.add(match)
                    print(f"Матч {match.id} добавлен")
                case "2":
                    match = self.input_match()
                    result = self.history.update(match.id, match)
                    if not result:
                        print(f"Матч c id={match.id} не обнаружен")
                    else:
                        print(f"Матч с id={match.id} изменён")
                case "3":
                    id = int(input("Введите id матча для удаления: "))
                    result = self.history.delete(id)
                    if not result:
                        print(f"Матч c id={id} не обнаружен")
                    else:
                        print(f"Матч с id={id} удалён")
                case "4":
                    matches = self.history.get_all()
                    for match in matches:
                        if isinstance(match, AbilityDraftMatch):
                            print(f"AbilityDraft Match:\n{match}")
                        else:
                            print(match)

                case "5":
                    self.help()
                case "6":
                    matches = self.history.get_all()
                    for match in matches:
                        self.db.save_match(match)
                    print("Сохранение окончено")
                case "7":
                    db.transform_csv()
                    print(f"Файл {cfg.data_processed_dir + 'processed.csv'} обновлен")
                case "8":
                    prs = Parser(cfg, lgr, db)
                    prs.parse_dotabuff(8179637447, 8179637500)
                case "9":
                    print("Выход из программы.")
                    break
                case _:
                    print("Неизвестное действие.\n")
                    self.help()
