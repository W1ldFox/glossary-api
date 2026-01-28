"""
Glossary API - REST API для глоссария терминов
Автор: W1ldFox
"""

from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import List, Optional

from . import models, schemas, crud
from .database import engine, get_db

# Создаём таблицы при старте (автоматическая миграция)
models.Base.metadata.create_all(bind=engine)

# Инициализация FastAPI
app = FastAPI(
    title="Glossary API",
    description="""
## API для управления глоссарием терминов

Поддерживаемые операции:
- **GET /terms** - получение списка всех терминов
- **GET /terms/{term}** - получение информации о конкретном термине
- **POST /terms** - добавление нового термина
- **PUT /terms/{term}** - обновление существующего термина
- **DELETE /terms/{term}** - удаление термина

Автор: W1ldFox | ITMO
    """,
    version="1.0.0",
    contact={
        "name": "W1ldFox",
        "url": "https://github.com/W1ldFox",
    },
    license_info={
        "name": "MIT",
    },
)


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
async def root():
    """Главная страница с ссылками на документацию."""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Glossary API</title>
        <style>
            body { font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; }
            h1 { color: #333; }
            a { color: #007bff; text-decoration: none; }
            a:hover { text-decoration: underline; }
            .links { margin-top: 20px; }
            .links a { display: block; margin: 10px 0; padding: 10px; background: #f5f5f5; border-radius: 5px; }
        </style>
    </head>
    <body>
        <h1>🔤 Glossary API</h1>
        <p>REST API для управления глоссарием терминов.</p>
        <div class="links">
            <a href="/docs">📖 Swagger UI (интерактивная документация)</a>
            <a href="/redoc">📚 ReDoc (альтернативная документация)</a>
            <a href="/openapi.json">📄 OpenAPI JSON спецификация</a>
            <a href="/terms">📋 Список всех терминов</a>
        </div>
    </body>
    </html>
    """


# ==================== CRUD ENDPOINTS ====================

@app.get("/terms", response_model=List[schemas.Term], tags=["Термины"])
def get_all_terms(
    skip: int = Query(0, ge=0, description="Пропустить N записей"),
    limit: int = Query(100, ge=1, le=1000, description="Максимум записей"),
    db: Session = Depends(get_db)
):
    """
    Получение списка всех терминов.
    
    - **skip**: количество записей для пропуска (пагинация)
    - **limit**: максимальное количество записей в ответе
    """
    terms = crud.get_terms(db, skip=skip, limit=limit)
    return terms


@app.get("/terms/{term}", response_model=schemas.Term, tags=["Термины"])
def get_term(term: str, db: Session = Depends(get_db)):
    """
    Получение информации о конкретном термине по ключевому слову.
    
    - **term**: ключевое слово термина (регистронезависимый поиск)
    """
    db_term = crud.get_term_by_name(db, term_name=term)
    if db_term is None:
        raise HTTPException(
            status_code=404,
            detail=f"Термин '{term}' не найден"
        )
    return db_term


@app.post("/terms", response_model=schemas.Term, status_code=201, tags=["Термины"])
def create_term(term: schemas.TermCreate, db: Session = Depends(get_db)):
    """
    Добавление нового термина с описанием.
    
    - **term**: ключевое слово термина
    - **definition**: определение/описание термина
    """
    # Проверяем, не существует ли уже такой термин
    db_term = crud.get_term_by_name(db, term_name=term.term)
    if db_term:
        raise HTTPException(
            status_code=400,
            detail=f"Термин '{term.term}' уже существует"
        )
    return crud.create_term(db=db, term=term)


@app.put("/terms/{term}", response_model=schemas.Term, tags=["Термины"])
def update_term(term: str, term_update: schemas.TermUpdate, db: Session = Depends(get_db)):
    """
    Обновление существующего термина.
    
    - **term**: ключевое слово термина для обновления
    - **definition**: новое определение (опционально)
    - **new_term**: новое ключевое слово (опционально)
    """
    db_term = crud.get_term_by_name(db, term_name=term)
    if db_term is None:
        raise HTTPException(
            status_code=404,
            detail=f"Термин '{term}' не найден"
        )
    
    # Если меняем название термина, проверяем уникальность
    if term_update.term and term_update.term.lower() != term.lower():
        existing = crud.get_term_by_name(db, term_name=term_update.term)
        if existing:
            raise HTTPException(
                status_code=400,
                detail=f"Термин '{term_update.term}' уже существует"
            )
    
    return crud.update_term(db=db, db_term=db_term, term_update=term_update)


@app.delete("/terms/{term}", status_code=204, tags=["Термины"])
def delete_term(term: str, db: Session = Depends(get_db)):
    """
    Удаление термина из глоссария.
    
    - **term**: ключевое слово термина для удаления
    """
    db_term = crud.get_term_by_name(db, term_name=term)
    if db_term is None:
        raise HTTPException(
            status_code=404,
            detail=f"Термин '{term}' не найден"
        )
    crud.delete_term(db=db, db_term=db_term)
    return None


# ==================== ДОПОЛНИТЕЛЬНЫЕ ENDPOINTS ====================

@app.get("/terms/search/", response_model=List[schemas.Term], tags=["Поиск"])
def search_terms(
    q: str = Query(..., min_length=1, description="Поисковый запрос"),
    db: Session = Depends(get_db)
):
    """
    Поиск терминов по ключевому слову или описанию.
    
    - **q**: строка для поиска (ищет в названии и определении)
    """
    terms = crud.search_terms(db, query=q)
    return terms


@app.get("/health", tags=["Система"])
def health_check():
    """Проверка работоспособности API."""
    return {"status": "ok", "message": "API работает"}


@app.get("/stats", tags=["Система"])
def get_stats(db: Session = Depends(get_db)):
    """Статистика глоссария."""
    count = crud.get_terms_count(db)
    return {"total_terms": count}
