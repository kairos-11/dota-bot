import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent

from models.base import Hero, Match


class DotaBuffStrategy:
    @staticmethod
    def parse(match_id):
        print("1")
        dotabuff_url = "http://www.dotabuff.com/matches/"  # +match_id
        # headers = {
        #     "User-Agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
        # }
        ua = UserAgent()
        headers = {"User-Agent": ua.random}
        url = dotabuff_url + str(match_id)
        req = requests.get(url, headers=headers)
        if req.status_code != 200:
            return None
        soup = BeautifulSoup(req.text, "html.parser")
        match_result = soup.find("div", class_="match-result").text.strip()
        radiant_kills = soup.find("span", class_="the-radiant").text.strip()
        duration = soup.find("span", class_="duration").text.strip()
        dire_kills = soup.find("span", class_="the-dire").text.strip()
        hero_picks = soup.find_all("div", class_="pick")
        header_div = soup.find(
            "div",
            class_="header-content-secondary",
        )
        dd_tags = header_div.find_all("dd")
        if len(dd_tags) >= 2:
            game_mode = dd_tags[1].text.strip()
        else:
            print("Could not find second <dd>")
        radiant_heroes = []
        dire_heroes = []
        for j, pick in enumerate(hero_picks):
            hero_link = pick.find("a")["href"]
            hero_name = hero_link.split("/")[-1]
            if j < 5:
                radiant_heroes.append(Hero(0, hero_name))
            elif j < 10:
                dire_heroes.append(Hero(0, hero_name))
        match = Match(
            match_id,
            game_mode,
            match_result,
            radiant_kills,
            dire_kills,
            duration,
            radiant_heroes,
            dire_heroes,
        )
        return match


class OpenDotaStrategy:
    def parse(self, match_id):
        return None


class Parser:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, config, logger, database):
        self.config = config
        self.logger = logger
        self.database = database

    def parse(self, match_id_from, match_id_to, strategy=DotaBuffStrategy):
        for i in range(match_id_from, match_id_to):
            match = strategy.parse(match_id_from + i)
            if not match:
                continue
            self.logger.success(f"Match {i} was parsed")
            self.database.save_match(match)
