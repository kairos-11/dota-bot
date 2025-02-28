import csv


class Database:
    def __init__(self, config, logger):
        self.config = config
        self.logger = logger

    def save_match(self, match):
        filename = self.config.data_raw_dir + "raw.csv"
        match_data = {
            "id": match.id,
            "mode": match.mode,
            "result": match.result,
            "radiant_kills": match.radiant_kills,
            "dire_kills": match.dire_kills,
            "duration": match.duration,
            "radiant_heroes": ", ".join(
                hero.name for hero in match.radiant_heroes
            ),  # heroes = ["n1", "n2"]
            "dire_heroes": ", ".join(
                hero.name for hero in match.dire_heroes
            ),  # heroes = ["n1", "n2"]
        }

        fieldnames = [
            "id",
            "mode",
            "result",
            "radiant_kills",
            "dire_kills",
            "duration",
            "radiant_heroes",
            "dire_heroes",
        ]

        file_exists = False
        try:
            with open(filename, "r"):
                file_exists = True
        except FileNotFoundError:
            self.logger.info(f"File {filename} not found. Creating one")
            pass

        with open(filename, mode="a", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            writer.writerow(match_data)
        self.logger.success(f"Match {match.id} was saved")
