"""
Pydantic схемы для валидации данных
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class TermBase(BaseModel):
    """Базовая схема термина."""
    term: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="Ключевое слово термина",
        examples=["API"]
    )
    definition: str = Field(
        ...,
        min_length=1,
        description="Определение термина",
        examples=["Application Programming Interface - интерфейс программирования приложений"]
    )


class TermCreate(TermBase):
    """Схема для создания термина."""
    pass


class TermUpdate(BaseModel):
    """Схема для обновления термина."""
    term: Optional[str] = Field(
        None,
        min_length=1,
        max_length=255,
        description="Новое ключевое слово (опционально)"
    )
    definition: Optional[str] = Field(
        None,
        min_length=1,
        description="Новое определение (опционально)"
    )


class Term(TermBase):
    """Схема термина с полной информацией (для ответов)."""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True  # Для работы с SQLAlchemy моделями
