from models.ability_draft import AbilityDraftMatch
from models.base import Hero, History
from utils.logger.logger import log
from utils.observer.subject import Subject


class CLI(Subject):
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, cfg, lgr, db, prs, obs):
        self.history = History
        self.cfg = cfg
        self.lgr = lgr
        self.db = db
        self.prs = prs
        self._observers = []
        self.add_observer(obs)

    def input_match(self, id=None):
        if id is None:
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
        return self.history.create_match(
            id,
            mode,
            result,
            radiant_kills,
            dire_kills,
            duration,
            radiant_heroes,
            dire_heroes,
        )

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

    @log
    def run(self):
        self.help()
        while True:
            choice = input("Выберите действие: ")
            match choice:
                case "1":
                    match = self.input_match()
                    print(f"Матч {match.id} добавлен")
                    self.notify("Added! notify")
                case "2":
                    id = int(input("Введите id матча: "))
                    result = self.history.delete(id)
                    if not result:
                        print(f"Матч c id={match.id} не обнаружен")
                        continue
                    match = self.input_match(id)
                    print(f"Матч {id} изменён")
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
                    self.db.transform_csv()
                    print(
                        f"Файл {self.cfg.data_processed_dir + 'processed.csv'} обновлен"
                    )
                case "8":
                    self.prs.parse(8179637447, 8179637500)
                case "9":
                    print("Выход из программы.")
                    break
                case _:
                    print("Неизвестное действие.\n")
                    self.help()
