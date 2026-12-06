import csv
from pathlib import Path

def get_compatibility_data(sign1: str, sign2: str) -> tuple:
    path = Path(__file__).with_name("compatibility_data.csv")

    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if (row[0] == sign1 and row[1] == sign2) or \
               (row[0] == sign2 and row[1] == sign1):

                score = int(row[2])
                level = row[3]
                description = row[4]

                return score, level, description

    raise ValueError("Совместимость для этой пары не найдена")


def get_compatibility(sign1: str, sign2: str) -> int:
    score, level, description = get_compatibility_data(sign1, sign2)
    return score


def get_level(sign1: str, sign2: str) -> str:
    score, level, description = get_compatibility_data(sign1, sign2)
    return level


def get_description(sign1: str, sign2: str) -> str:
    score, level, description = get_compatibility_data(sign1, sign2)
    return description
