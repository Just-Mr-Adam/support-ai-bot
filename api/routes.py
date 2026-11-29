from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.db import get_session
from core.models import KnowledgeBaseEntry
from api.schemas import KBEntryCreate, KBEntryResponse

router = APIRouter(prefix="/api/kb", tags=["Knowledge Base"])

# GET /api/kb - получить все записи
@router.get("/", response_model=list[KBEntryResponse])
def get_all_entries(session: Session = Depends(get_session)):
    # Depends(get_session) автоматически откроет сессию БД и закроет её после запроса
    return session.query(KnowledgeBaseEntry).all()

# POST /api/kb - добавить новую запись
@router.post("/", response_model=KBEntryResponse)
def create_entry(entry: KBEntryCreate, session: Session = Depends(get_session)):
    new_entry = KnowledgeBaseEntry(
        question=entry.question,
        answer=entry.answer
    )
    session.add(new_entry)
    session.commit()
    session.refresh(new_entry) # Обновляем объект, чтобы получить сгенерированный ID
    return new_entry

# DELETE /api/kb/{entry_id} - удалить запись по ID
@router.delete("/{entry_id}")
def delete_entry(entry_id: int, session: Session = Depends(get_session)):
    entry = session.query(KnowledgeBaseEntry).filter(KnowledgeBaseEntry.id == entry_id).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Запись не найдена")
    
    session.delete(entry)
    session.commit()
    return {"message": "Запись успешно удалена"}