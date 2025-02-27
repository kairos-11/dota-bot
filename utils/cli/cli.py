from models.base import Hero, History, Match


class CLI:
    def __init__(self, cfg, lgr, db, prs):
        self.history = History()
        self.__cfg = cfg
        self.__lgr = lgr
        self.__db = db
        self.__prs = prs

    def input_match(self):
        match = Match()
        match.id = int(input("Введите id матча: "))
        match.mode = input("Введите режим матча: ")
        match.result = input("Введите результат матча (Radiant/Dire Victory): ")
        match.radiant_kills = input("Введите количество убийств стороны света: ")
        match.dire_kills = input("Введите количество убийств стороны тьмы: ")
        match.duration = input("Введите продолжительность матча: ")
        radiant_heroes_names = input(
            "Введите героев, игравших за сторону света (через пробел): "
        ).split()
        match.radiant_heroes = []
        for radiant_hero_name in radiant_heroes_names:
            match.radiant_heroes.append(Hero(id=None, name=radiant_hero_name))
        dire_heroes_names = input(
            "Введите героев, игравших за сторону тьмы (через пробел): "
        ).split()
        match.dire_heroes = []
        for dire_hero_name in dire_heroes_names:
            match.dire_heroes.append(Hero(id=None, name=dire_hero_name))
        return match

    def help(self):
        print("\nМеню:")
        print("1. Добавить матч")
        print("2. Изменить матч")
        print("3. Удалить матч")
        print("4. Просмотреть матчи")
        print("5. Просмотреть меню")
        print("6. Выход")

    def run(self):
        self.help()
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
                        print(match)
                case "5":
                    self.help()
                case "6":
                    print("Выход из программы.")
                    break
                case _:
                    print("Неизвестное действие.\n")
                    self.help()
