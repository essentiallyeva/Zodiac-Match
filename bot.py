
import os
import telebot

from zodiac import is_valid_date, get_zodiac
from compatibility import get_compatibility, get_description


bot = telebot.TeleBot(os.environ["BOT_TOKEN"])


@bot.message_handler(commands=["start"])
def start(message: telebot.types.Message) -> None:
    bot.clear_step_handler_by_chat_id(message.chat.id)

    msg = bot.send_message(
        message.chat.id,
        "Привет! Я Zodiac Match.\n"
        "Введи свою дату рождения в формате ДД.ММ.ГГГГ."
    )

    bot.register_next_step_handler(msg, first_date)


def first_date(message: telebot.types.Message) -> None:
    if message.text == "/start":
        start(message)
        return

    if message.text is None or not is_valid_date(message.text):
        msg = bot.send_message(
            message.chat.id,
            "Некорректная дата. Введи дату в формате ДД.ММ.ГГГГ."
        )
        bot.register_next_step_handler(msg, first_date)
        return

    try:
        sign1 = get_zodiac(message.text)
    except (OSError, ValueError):
        bot.send_message(
            message.chat.id,
            "Не удалось определить знак. Попробуй позже: /start"
        )
        return

    bot.send_message(
        message.chat.id,
        f"Твой знак зодиака — {sign1}."
    )

    msg = bot.send_message(
        message.chat.id,
        "Теперь введи дату рождения партнёра в формате ДД.ММ.ГГГГ."
    )

    bot.register_next_step_handler(msg, second_date, sign1)


def second_date(
    message: telebot.types.Message,
    sign1: str
) -> None:
    if message.text == "/start":
        start(message)
        return

    if message.text is None or not is_valid_date(message.text):
        msg = bot.send_message(
            message.chat.id,
            "Некорректная дата. Введи дату партнёра ещё раз."
        )
        bot.register_next_step_handler(msg, second_date, sign1)
        return

    try:
        sign2 = get_zodiac(message.text)
    except (OSError, ValueError):
        bot.send_message(
            message.chat.id,
            "Не удалось определить знак. Попробуй позже: /start"
        )
        return

    bot.send_message(
        message.chat.id,
        f"Знак зодиака партнёра — {sign2}."
    )
    show_result(message.chat.id, sign1, sign2)


def show_result(
    chat_id: int,
    sign1: str,
    sign2: str
) -> None:
    try:
        score = get_compatibility(sign1, sign2)
        description = get_description(sign1, sign2)
    except (OSError, ValueError):
        bot.send_message(
            chat_id,
            "Не удалось рассчитать совместимость. Попробуй позже: /start"
        )
        return

    bot.send_message(
        chat_id,
        f"Твой знак: {sign1}\n"
        f"Знак партнёра: {sign2}\n\n"
        f"Совместимость: {score}%\n\n"
        f"{description}\n\n"
        "Результат носит развлекательный характер.\n"
        "Чтобы начать заново, введи /start."
    )


def main() -> None:
    try:
        bot.get_me()
        bot.infinity_polling()
    except Exception as error:
        print("Ошибка подключения к Telegram:", type(error).__name__)


if __name__ == "__main__":
    main()
