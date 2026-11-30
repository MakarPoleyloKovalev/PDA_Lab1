from sqlalchemy import String, Float, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), unique=True)
    price: Mapped[float] = mapped_column(Float)
    rating: Mapped[int] = mapped_column(Integer, default=0) # 1-5 звёзд, если спарсишь