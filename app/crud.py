"""
CRUD операции для работы с терминами
"""

from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional

from . import models, schemas


def get_terms(db: Session, skip: int = 0, limit: int = 100) -> List[models.Term]:
    """Получить список всех терминов с пагинацией."""
    return db.query(models.Term).order_by(models.Term.term).offset(skip).limit(limit).all()


def get_term_by_name(db: Session, term_name: str) -> Optional[models.Term]:
    """Получить термин по названию (регистронезависимый поиск)."""
    return db.query(models.Term).filter(
        models.Term.term.ilike(term_name)
    ).first()


def get_term_by_id(db: Session, term_id: int) -> Optional[models.Term]:
    """Получить термин по ID."""
    return db.query(models.Term).filter(models.Term.id == term_id).first()


def create_term(db: Session, term: schemas.TermCreate) -> models.Term:
    """Создать новый термин."""
    db_term = models.Term(
        term=term.term,
        definition=term.definition
    )
    db.add(db_term)
    db.commit()
    db.refresh(db_term)
    return db_term


def update_term(db: Session, db_term: models.Term, term_update: schemas.TermUpdate) -> models.Term:
    """Обновить существующий термин."""
    update_data = term_update.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        if value is not None:
            setattr(db_term, field, value)
    
    db.commit()
    db.refresh(db_term)
    return db_term


def delete_term(db: Session, db_term: models.Term) -> None:
    """Удалить термин."""
    db.delete(db_term)
    db.commit()


def search_terms(db: Session, query: str) -> List[models.Term]:
    """Поиск терминов по названию или определению."""
    search_pattern = f"%{query}%"
    return db.query(models.Term).filter(
        or_(
            models.Term.term.ilike(search_pattern),
            models.Term.definition.ilike(search_pattern)
        )
    ).order_by(models.Term.term).all()


def get_terms_count(db: Session) -> int:
    """Получить общее количество терминов."""
    return db.query(models.Term).count()
