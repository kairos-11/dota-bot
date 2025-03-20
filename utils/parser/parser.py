import time

import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent

from models.base import Hero, Match


class Parser:
    # _instance = None

    # def __new__(cls, *args, **kwargs):
    #    if not cls._instance:
    #        cls._instance = super().__new__(cls)

    def __init__(self, config, logger, database):
        self.config = config
        self.logger = logger
        self.database = database

    def parse_dotabuff(self, match_id_from, match_id_to):
        dotabuff_url = "http://www.dotabuff.com/matches/"  # +match_id
        # headers = {
        #     "User-Agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
        # }
        ua = UserAgent()
        headers = {"User-Agent": ua.random}
        i = match_id_from
        retry_delay = self.config.parser_sleep_after_429
        max_delay = 120
        while i < match_id_to:
            attempt = 0
            while True:
                time.sleep(retry_delay)
                url = dotabuff_url + str(i)
                req = requests.get(url, headers=headers)

                if req.status_code == 404:
                    break
                if req.status_code != 200:
                    self.logger.error(
                        f"Could not get result for match_id={i} with status={req.status_code}"
                    )
                    attempt += 1
                    retry_delay = min(
                        self.config.parser_sleep_after_429 * (1.5**attempt), max_delay
                    )
                    print(retry_delay)
                    continue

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
                    i,
                    game_mode,
                    match_result,
                    radiant_kills,
                    dire_kills,
                    duration,
                    radiant_heroes,
                    dire_heroes,
                )
                self.logger.success(f"Match {i} was parsed")
                self.database.save_match(match)

                retry_delay = self.config.parser_sleep_after_429
                break
            i += 1
