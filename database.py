from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from models import Base, Book

SQLITE_URI = "sqlite:///lab_books.db"

class Database:
    def __init__(self, uri=SQLITE_URI):
        self.engine = create_engine(uri)
        Base.metadata.create_all(self.engine)

    def save_books(self, scraped_books: list[dict]):
        added = 0
        skipped = 0
        with Session(self.engine) as session:
            with session.begin():
                for item in scraped_books:
                    existing = session.scalar(select(Book).where(Book.title == item['title']))
                    if existing:
                        skipped += 1
                        continue
                    book = Book(
                        title=item['title'],
                        price=item['price'],
                        rating=item.get('rating', 0)
                    )
                    session.add(book)
                    added += 1
        return {"added": added, "skipped": skipped}