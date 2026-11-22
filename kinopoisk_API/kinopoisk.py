# Todo doc and ANOTATION, достать постер / isibjnstance read
import requests



class KinopoiskApi:

    BASE_URL = "https://kinopoisk.dev/v1.5/movie"
    HEADERS = {"X-API-KEY": "FKV6CYW-22G42TA-Q7B1MNV-658FP78"}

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

        url = poster.get("url") if isinstance(poster, dict) else None

        return {
            "name": name,
            "year": year,
            "disc": disc,
            "url": url,
        }

    def text_info(self, data: dict):
        return (
            f"Имя: {data['name']}\n"
            f"Год: {data['year']}\n"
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
