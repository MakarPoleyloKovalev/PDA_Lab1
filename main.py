from scraper import scrape_books
from database import Database


def main():
    print("Начинаем сбор книг...")
    data = scrape_books(50)  # 50 страниц = 1000 книг
    print(f"Собрано: {len(data)}")

    db = Database()
    result = db.save_books(data)
    print(f"Добавлено: {result['added']}, Пропущено: {result['skipped']}")


if __name__ == "__main__":
    main()