FROM python:3.11-slim

# Метаданные
LABEL maintainer="W1ldFox"
LABEL description="Glossary API - REST API для глоссария терминов"

# Рабочая директория
WORKDIR /app

# Переменные окружения
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Копируем зависимости
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Копируем приложение
COPY ./app ./app

# Создаём директорию для БД
RUN mkdir -p /app/data

# Переменная для пути к БД
ENV DATABASE_URL=sqlite:///./data/glossary.db

# Порт
EXPOSE 8000

# Команда запуска
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
