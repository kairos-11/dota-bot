from models.base import Hero, Match


class Ability:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def __str__(self):
        return self.name


class AbilityDraftHero(Hero):
    def __init__(self, id, name, abilities):
        super().__init__(id, name)
        self.__abilities = abilities

    def __str__(self):
        abilities = " ".join(f"{ability}" for ability in self.abilities)
        return f"{self.name} with abilities: {abilities}"


class AbilityDraftMatch(Match):
    def __init__(
        self,
        id: int,
        result,
        radiant_kills,
        dire_kills,
        duration,
        radiant_heroes,
        dire_heroes,
    ):
        super().__init__(
            id,
            "Ability Draft",
            result,
            radiant_kills,
            dire_kills,
            duration,
            radiant_heroes,
            dire_heroes,
        )
