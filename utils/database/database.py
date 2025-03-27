import csv

from models.heroes_dict import heroes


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

    def transform_csv(self):
        processed_filename = self.config.data_processed_dir + "processed.csv"
        raw_filename = self.config.data_raw_dir + "raw.csv"

        try:
            with open(raw_filename, mode="r", newline="", encoding="utf-8") as infile:
                reader = csv.DictReader(infile)
                rows = list(reader)

            filtered_rows = []
            for row in rows:
                if row["mode"].strip().lower() != "all pick":
                    continue

                radiant_heroes = row["radiant_heroes"].split(", ")
                dire_heroes = row["dire_heroes"].split(", ")
                row["result"] = (
                    1 if row["result"].strip().lower() == "radiant victory" else 0
                )
                row["radiant_heroes"] = ", ".join(
                    str(heroes[hero]) for hero in radiant_heroes if hero in heroes
                )
                row.pop("mode")
                row["dire_heroes"] = ", ".join(
                    str(heroes[hero]) for hero in dire_heroes if hero in heroes
                )

                filtered_rows.append(row)

            with open(
                processed_filename, mode="w", newline="", encoding="utf-8"
            ) as outfile:
                fieldnames = rows[0].keys()
                writer = csv.DictWriter(outfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(filtered_rows)

        except FileNotFoundError:
            self.logger.error(f"File {raw_filename} not found")
        except KeyError as e:
            self.logger.error(f"Hero {e} not found in the heroes dict")
            pass

    def find_match_by_id(self, match_id):
        raw_filename = self.config.data_raw_dir + "raw.csv"

        try:
            with open(raw_filename, mode="r", newline="", encoding="utf-8") as infile:
                reader = csv.DictReader(infile)
                for row in reader:
                    if int(row["id"]) == match_id:
                        return row
            self.logger.warning(f"Match with ID {match_id} not found")
        except FileNotFoundError:
            self.logger.error(f"File {raw_filename} not found")
        except Exception as e:
            self.logger.error(f"Error while finding match: {e}")
        return None
