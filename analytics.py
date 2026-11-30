import pandas as pd
from sqlalchemy import create_engine, text, func, select
from sqlalchemy.orm import Session
from models import Book

SQLITE_URI = "sqlite:///lab_books.db"

def run_analytics():
    engine = create_engine(SQLITE_URI)

    # 1. Топ-5 самых дорогих книг (SQLAlchemy)
    with Session(engine) as session:
        q1 = select(Book.title, Book.price).order_by(Book.price.desc()).limit(5)
        print("Топ-5 дорогих книг (SQLAlchemy):")
        for row in session.execute(q1).all():
            print(f"  {row.title}: £{row.price}")

    # 2. Средняя цена книги (Pandas)
    df = pd.read_sql(select(Book), engine)
    print(f"\nСредняя цена книги: £{df['price'].mean():.2f}")

    # 3. Количество книг дешевле 20 фунтов (SQLAlchemy)
    with Session(engine) as session:
        q3 = select(func.count(Book.id)).where(Book.price < 20)
        count = session.execute(q3).scalar()
        print(f"\nКниг дешевле £20: {count}")

    # 4. Топ-5 самых дешёвых книг (Pandas)
    cheap = df.nsmallest(5, 'price')[['title', 'price']]
    print("\nТоп-5 дешёвых книг (Pandas):")
    print(cheap.to_string(index=False))

    # 5. Гистограмма цен по диапазонам (Pandas)
    bins = [0, 10, 20, 30, 40, 100]
    labels = ['0-10', '10-20', '20-30', '30-40', '40+']
    df['price_range'] = pd.cut(df['price'], bins=bins, labels=labels)
    print("\nРаспределение цен:")
    print(df['price_range'].value_counts().sort_index())