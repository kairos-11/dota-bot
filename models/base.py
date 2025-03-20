class Hero:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def __str__(self):
        return self.name


class Match:
    def __init__(
        self,
        id: int,
        mode,
        result,
        radiant_kills,
        dire_kills,
        duration,
        radiant_heroes,
        dire_heroes,
    ):
        self.id = id
        self._mode = mode
        self._result = result
        self._radiant_kills = radiant_kills
        self._dire_kills = dire_kills
        self._duration = duration
        self._radiant_heroes = radiant_heroes
        self._dire_heroes = dire_heroes

    def __str__(self):
        match_str = f"Match ID: {self.id}\nMode: {self.mode}\nResult: {self.result}\nScore - Radiant: {self.radiant_kills} | Dire: {self.dire_kills}\nDuration: {self.duration}\n"
        radiant_heroes_str = "\n".join(f"- {hero}" for hero in self.radiant_heroes)
        dire_heroes_str = "\n".join(f"- {hero}" for hero in self.dire_heroes)
        match_str += (
            f"Radiant Heroes:\n{radiant_heroes_str}\nDire Heroes:\n{dire_heroes_str}"
        )
        return match_str

    @property
    def mode(self) -> str:
        return self._mode

    @property
    def result(self) -> str:
        return self._result

    @property
    def radiant_kills(self) -> int:
        return self._radiant_kills

    @property
    def dire_kills(self) -> int:
        return self._dire_kills

    @property
    def duration(self) -> int:
        return self._duration

    @property
    def radiant_heroes(self) -> list:
        return self._radiant_heroes

    @property
    def dire_heroes(self) -> list:
        return self._dire_heroes


class History:
    def __init__(self):
        self.matches = []

    def add(self, match):
        self.matches.append(match)

    def update(self, match_id, new_match):
        for index, match in enumerate(self.matches):
            if match.id == match_id:
                new_match.id = match_id
                self.matches[index] = new_match
                return True
        return False

    def delete(self, match_id):
        for index, match in enumerate(self.matches):
            if match.id == match_id:
                self.matches.pop(index)
                return True
        return False

    def get_all(self):
        return self.matches


def test_match():
    match = Match(
        id=12345,
        mode="Captain's Draft",
        result="Radiant Victory",
        radiant_kills=35,
        dire_kills=25,
        duration="35:13",
        radiant_heroes=[
            Hero(1, "Anti-Mage"),
            Hero(34, "Crystal-Maiden"),
            Hero(52, "Ursa"),
        ],
        dire_heroes=[
            Hero(228, "Phantom-Assassin"),
            Hero(1337, "Pudge"),
            Hero(322, "Lion"),
        ],
    )
    print(match)


if __name__ == "__main__":
    test_match()
