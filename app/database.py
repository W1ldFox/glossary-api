"""
Настройка подключения к базе данных
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Путь к файлу БД (можно переопределить через переменную окружения)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./glossary.db")

# Для SQLite нужен параметр check_same_thread
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

# Создаём движок
engine = create_engine(DATABASE_URL, connect_args=connect_args)

# Создаём фабрику сессий
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базовый класс для моделей
Base = declarative_base()


def get_db():
    """
    Dependency для получения сессии БД.
    Автоматически закрывает сессию после использования.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
