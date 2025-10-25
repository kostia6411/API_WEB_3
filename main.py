import requests
import os
from dotenv import load_dotenv


def get_games(api_key):
    url_game = "https://api.rawg.io/api/games"
    payload = {
        "key": api_key,
        "genres": "strategy",
        "metacritic": "1, 100",
        "page_size": 10,
        "tags": "multiplayer"
    }
    response = requests.get(url_game, params=payload)
    response.raise_for_status()

    all_games = response.json()["results"]


    for game in all_games:
        name = game["name"]
        released = game["released"]
        slug = game["slug"]
        url_game = f"https://rawg.io/games/{slug}"
        print(f"\nНазвание игры: {name}")
        print(f"Дата выхода: {released}")
        print(f"Ссылка на игру: {url_game}")

        url_screenshots = f"https://api.rawg.io/api/games/{slug}/screenshots"
        response = requests.get(url_screenshots, params=payload)
        response.raise_for_status()  
        screenshots = response.json()["results"]
        print("Скриншоты игры: ")
        for screenshot in screenshots:
            print(screenshot["image"])

        url_stores = f"https://api.rawg.io/api/games/{slug}/stores"
        response = requests.get(url_stores, params=payload)
        response.raise_for_status()  
        stores = response.json()["results"]
        print("Где купить: ")
        for store in stores:
            print(store["url"])


def main():
    load_dotenv()
    api_key = os.getenv('API_KEY')
    get_games(api_key)

if __name__ == '__main__':
    main()