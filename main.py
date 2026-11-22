from io import BytesIO
import requests
from vk_api import VkApi, VkUpload
from vk_api.longpoll import VkLongPoll, VkEventType
from vk_api.keyboard import VkKeyboard, VkKeyboardColor

import config
from kinopoisk_API import KinopoiskApi

vk_session = VkApi(token=config.VK_API_KEY)
vk = vk_session.get_api()
longpoll = VkLongPoll(vk_session)
upload = VkUpload(vk_session)
kinopoisk = KinopoiskApi()


def get_main_keyboard():
    keyboard = VkKeyboard(one_time=False)

    # Первый ряд кнопок
    keyboard.add_button(label='/hello', color=VkKeyboardColor.POSITIVE)
    keyboard.add_button(label='/help', color=VkKeyboardColor.PRIMARY)

    keyboard.add_line()  # Перенос на новую строку

    # Второй ряд кнопок
    keyboard.add_button(label='/random', color=VkKeyboardColor.SECONDARY)

    return keyboard.get_keyboard()


def upload_poster(url, user_id):
    if not url or not str(url).startswith("http"):
        print("Нет ссылки на постер:", url)
        return None
    try:
        resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        resp.raise_for_status()
        img = BytesIO(resp.content)
        img.name = "poster.jpg"
        photo = upload.photo_messages(photos=img, peer_id=user_id)[0]
        return f"photo{photo['owner_id']}_{photo['id']}"
    except Exception as e:
        print("Ошибка загрузки постера:", e)
        return None


for event in longpoll.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me:
        user_id = event.user_id
        user_message: str = event.text
        attachment = None

        if user_message.startswith("/hello"):
            message = "Приветствую!!!"
        elif user_message.startswith("/help"):
            message = "Чем могу вам помочь?\nНапишите /search название_фильма, чтобы найти кино."
        elif user_message == "/random":
            message, poster_url = kinopoisk.random_film()
            attachment = upload_poster(poster_url, user_id)
        elif user_message.startswith("/search"):
            film_name = user_message[8:]
            message, poster_url = kinopoisk.search_film(film_name)
            attachment = upload_poster(poster_url, user_id)
        elif user_message == "/random":
            message, poster_url = kinopoisk.random_film()
            attachment = upload_poster(poster_url)
        elif user_message.startswith("/search"):
            film_name = user_message[8:]
            message, poster_url = kinopoisk.search_film(film_name)
            attachment = upload_poster(poster_url)
        else:
            message = "Я не знаю такую команду! Выберите команду на клавиатуре ниже."

        vk.messages.send(
            user_id=user_id,
            message=message,
            attachment=attachment,
            random_id=0,
            keyboard=get_main_keyboard()
        )