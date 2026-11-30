import requests
from bs4 import BeautifulSoup
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


def scrape_books(total_pages: int = 50) -> list[dict]:
    all_books = []
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

    for page in range(1, total_pages + 1):
        print(f"Парсинг страницы {page}...")
        url = BASE_URL.format(page)
        try:
            response = requests.get(url, headers=headers, timeout=15)
            if response.status_code != 200:
                print(f"  Страница {page} не найдена (конец?).")
                break

            soup = BeautifulSoup(response.text, 'html.parser')
            books = soup.find_all('article', class_='product_pod')

            if not books:
                break

            for book in books:
                title = book.find('h3').find('a')['title']
                price_text = book.find('p', class_='price_color').get_text(strip=True)
                # Убираем символ валюты, оставляем число
                price = float(price_text.replace('£', '').replace('Â', '').strip())

                # Название категории (жанра) лежит в хлебных крошках на странице книги,
                # но для простоты можно взять рейтинг или оставить тег пустым.
                # Если нужны категории, придётся заходить в карточку каждой книги.
                # Пока для скорости сохраним только название и цену.
                all_books.append({
                    "title": title,
                    "price": price,
                    "author": "Unknown",  # На этом сайте нет авторов в карточке
                    "born_date": None,
                    "tags": []  # Нет тегов в листинге
                })

            print(f"  Собрано: {len(books)} (всего: {len(all_books)})")
            time.sleep(0.5)  # Вежливая пауза

        except requests.RequestException as e:
            print(f"  Ошибка: {e}")
            time.sleep(2)

    return all_books