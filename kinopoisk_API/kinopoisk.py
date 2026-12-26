import requests
import config


class KinopoiskApi:
    BASE_URL = "https://api.poiskkino.dev/v1.5/movie"
    HEADERS = {"X-API-KEY": config.KP_API_KEY}

    def random_film(self):
        url = "https://api.poiskkino.dev/v1.5/movie/random"
        response = requests.get(url=url, headers=self.HEADERS)
        film = self.info(data=response.json())
        message = self.text_info(data=film)
        return message, film["url"]

    def info(self, data):
        name = data.get("name", "Не найдено!")
        year = data.get("year", "Год не найден")
        disc = data.get("description", "Не найдено!")
        poster = data.get("poster")
        rating = data.get("rating")

        url = poster.get("url") if isinstance(poster, dict) else None
        kp_rating = rating.get("kp") if isinstance(rating, dict) else None
        imdb_rating = rating.get("imdb") if isinstance(rating, dict) else None

        kp_str = f"{kp_rating:.1f}" if kp_rating else "нет"
        imdb_str = f"{imdb_rating:.1f}" if imdb_rating else "нет"

        return {
            "name": name,
            "year": year,
            "kp_rating": kp_str,
            "imdb_rating": imdb_str,
            "disc": disc,
            "url": url,
        }

    def text_info(self, data: dict):
        return (
            f"Имя: {data['name']}\n"
            f"Год: {data['year']}\n"
            f"Кинопоиск: {data['kp_rating']} | IMDb: {data['imdb_rating']}\n"
            f"Описание: {data['disc']}"
        )

    def search_film(self, name):
        url = f"https://api.poiskkino.dev/v1.5/movie/search?page=1&limit=10&query={name}"
        response = requests.get(url=url, headers=self.HEADERS)
        film = self.info(response.json()["docs"][0])
        message = self.text_info(data=film)
        return message, film["url"]


if __name__ == "__main__":
    kinopoisk = KinopoiskApi()
    print(kinopoisk.search_film(name="Batman"))