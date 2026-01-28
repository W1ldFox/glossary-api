"""
Скрипт для заполнения глоссария начальными данными
Запуск: python -m app.seed_data
"""

from app.database import SessionLocal, engine
from app import models

# Создаём таблицы
models.Base.metadata.create_all(bind=engine)

# Начальные данные
INITIAL_TERMS = [
    {
        "term": "API",
        "definition": "Application Programming Interface — интерфейс программирования приложений. Набор правил и протоколов для взаимодействия между программными компонентами."
    },
    {
        "term": "REST",
        "definition": "Representational State Transfer — архитектурный стиль для распределённых систем. Использует стандартные HTTP методы (GET, POST, PUT, DELETE) для работы с ресурсами."
    },
    {
        "term": "FastAPI",
        "definition": "Современный веб-фреймворк для Python, позволяющий создавать API с автоматической документацией, валидацией данных и высокой производительностью."
    },
    {
        "term": "Swagger",
        "definition": "Набор инструментов для проектирования, создания, документирования и использования RESTful API. Включает спецификацию OpenAPI и интерактивную документацию Swagger UI."
    },
    {
        "term": "Pydantic",
        "definition": "Библиотека Python для валидации данных с использованием аннотаций типов. Обеспечивает парсинг и сериализацию данных."
    },
    {
        "term": "SQLAlchemy",
        "definition": "ORM (Object-Relational Mapping) для Python. Позволяет работать с базами данных через объектно-ориентированный интерфейс."
    },
    {
        "term": "Docker",
        "definition": "Платформа для контейнеризации приложений. Позволяет упаковывать приложения с их зависимостями в изолированные контейнеры."
    },
    {
        "term": "CRUD",
        "definition": "Create, Read, Update, Delete — четыре базовые операции для работы с данными в информационных системах."
    },
    {
        "term": "HTTP",
        "definition": "HyperText Transfer Protocol — протокол передачи гипертекста. Основной протокол для передачи данных в Интернете."
    },
    {
        "term": "JSON",
        "definition": "JavaScript Object Notation — текстовый формат обмена данными. Легко читается человеком и обрабатывается машиной."
    },
]


def seed_database():
    """Заполнить базу данных начальными терминами."""
    db = SessionLocal()
    
    try:
        # Проверяем, есть ли уже данные
        existing_count = db.query(models.Term).count()
        if existing_count > 0:
            print(f"База данных уже содержит {existing_count} термин(ов). Пропускаем заполнение.")
            return
        
        # Добавляем термины
        for term_data in INITIAL_TERMS:
            term = models.Term(**term_data)
            db.add(term)
        
        db.commit()
        print(f"Добавлено {len(INITIAL_TERMS)} терминов в глоссарий.")
        
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
