# Glossary API

REST API для управления глоссарием терминов на FastAPI.

**Автор:** W1ldFox  
**Задание:** ITMO, Технопрактика, Задание 3

## 📋 Описание

API глоссария поддерживает полный набор CRUD операций:

| Метод | Endpoint | Описание |
|-------|----------|----------|
| GET | `/terms` | Получение списка всех терминов |
| GET | `/terms/{term}` | Получение термина по ключевому слову |
| POST | `/terms` | Добавление нового термина |
| PUT | `/terms/{term}` | Обновление существующего термина |
| DELETE | `/terms/{term}` | Удаление термина |
| GET | `/terms/search/?q=` | Поиск по терминам |

## 🛠 Технологии

- **FastAPI** — веб-фреймворк
- **Pydantic** — валидация данных
- **SQLAlchemy** — ORM для работы с БД
- **SQLite** — база данных
- **Uvicorn** — ASGI сервер
- **Docker** — контейнеризация

## 🚀 Запуск

### Вариант 1: Локальный запуск

```bash
# Клонирование
git clone https://github.com/W1ldFox/glossary-api.git
cd glossary-api

# Виртуальное окружение
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или venv\Scripts\activate  # Windows

# Установка зависимостей
pip install -r requirements.txt

# Заполнение начальными данными (опционально)
python -m app.seed_data

# Запуск
uvicorn app.main:app --reload
```

API доступен по адресу: http://127.0.0.1:8000

### Вариант 2: Docker

```bash
# Сборка и запуск
docker-compose up --build

# Или через Docker напрямую
docker build -t glossary-api .
docker run -p 8000:8000 glossary-api
```

## 📖 Документация

После запуска доступна автоматическая документация:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc
- **OpenAPI JSON:** http://127.0.0.1:8000/openapi.json

## 📝 Примеры запросов

### Получить все термины

```bash
curl http://127.0.0.1:8000/terms
```

### Получить конкретный термин

```bash
curl http://127.0.0.1:8000/terms/API
```

### Добавить новый термин

```bash
curl -X POST http://127.0.0.1:8000/terms \
  -H "Content-Type: application/json" \
  -d '{"term": "Python", "definition": "Высокоуровневый язык программирования"}'
```

### Обновить термин

```bash
curl -X PUT http://127.0.0.1:8000/terms/Python \
  -H "Content-Type: application/json" \
  -d '{"definition": "Интерпретируемый язык программирования высокого уровня"}'
```

### Удалить термин

```bash
curl -X DELETE http://127.0.0.1:8000/terms/Python
```

### Поиск

```bash
curl "http://127.0.0.1:8000/terms/search/?q=программирование"
```

## 📁 Структура проекта

```
glossary-api/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI приложение, эндпоинты
│   ├── models.py        # SQLAlchemy модели
│   ├── schemas.py       # Pydantic схемы
│   ├── crud.py          # CRUD операции
│   ├── database.py      # Настройка БД
│   └── seed_data.py     # Начальные данные
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## 🔧 Особенности реализации

### Pydantic валидация

Все входные данные валидируются через Pydantic схемы:

```python
class TermCreate(BaseModel):
    term: str = Field(..., min_length=1, max_length=255)
    definition: str = Field(..., min_length=1)
```

### Автоматическая миграция

При запуске приложения таблицы создаются автоматически:

```python
models.Base.metadata.create_all(bind=engine)
```

### OpenAPI документация

FastAPI автоматически генерирует OpenAPI спецификацию. Для статической документации можно использовать:

```bash
# Сохранить OpenAPI спецификацию
curl http://127.0.0.1:8000/openapi.json > openapi.json

# Сгенерировать статическую документацию через Redocly
npx @redocly/cli build-docs openapi.json -o docs.html
```

## 📊 Тестирование через Swagger UI

1. Открыть http://127.0.0.1:8000/docs
2. Развернуть нужный эндпоинт
3. Нажать "Try it out"
4. Заполнить параметры
5. Нажать "Execute"

## 🐳 Docker команды

```bash
# Сборка образа
docker build -t glossary-api .

# Запуск контейнера
docker run -d -p 8000:8000 --name glossary glossary-api

# Просмотр логов
docker logs glossary

# Остановка
docker stop glossary

# Удаление
docker rm glossary
```

## 📌 Заключение

Реализован полнофункциональный REST API глоссария с:

- ✅ CRUD операциями для терминов
- ✅ Валидацией через Pydantic
- ✅ Автоматической документацией (Swagger/ReDoc)
- ✅ SQLite хранилищем
- ✅ Docker контейнеризацией
- ✅ Автоматической миграцией структуры БД

---

*ITMO, Технопрактика, 2025*
