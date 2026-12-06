import csv
from datetime import datetime, date
from pathlib import Path


def is_valid_date(birth_date: str) -> bool:
    try:
        parsed_date = datetime.strptime(birth_date, "%d.%m.%Y")

        if parsed_date.strftime("%d.%m.%Y") != birth_date:
            return False

        return True

    except ValueError:
        return False



def get_zodiac(birth_date: str) -> str:
    if not is_valid_date(birth_date):
        raise ValueError("Некорректная дата рождения")

    parsed_date = datetime.strptime(birth_date, "%d.%m.%Y")
    current_date = (parsed_date.month, parsed_date.day)

    path = Path(__file__).with_name("zodiac_data.csv")

    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            sign = row[0]

            start_day = int(row[1])
            start_month = int(row[2])
            end_day = int(row[3])
            end_month = int(row[4])

            start_date = (start_month, start_day)
            end_date = (end_month, end_day)

            if start_date <= end_date:
                if start_date <= current_date <= end_date:
                    return sign
            else:
                if current_date >= start_date or current_date <= end_date:
                    return sign

    raise ValueError("Не удалось определить знак зодиака")
