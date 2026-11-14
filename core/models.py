from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from core.db import Base


class KnowledgeBaseEntry(Base):
    """Запись в базе знаний: готовый вопрос-ответ."""
    __tablename__ = "kb_entries"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    question: Mapped[str] = mapped_column(String(500), nullable=False)
    answer: Mapped[str] = mapped_column(Text, nullable=False)
    tags: Mapped[str] = mapped_column(String(500), default="")
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )


class Question(Base):
    """История вопросов пользователей."""
    __tablename__ = "questions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, nullable=False)
    username: Mapped[str] = mapped_column(String(100), default="")
    question_text: Mapped[str] = mapped_column(Text, nullable=False)
    answer_text: Mapped[str] = mapped_column(Text, default="")

    # откуда пришёл ответ: "kb" (из базы знаний) или "ai"
    source: Mapped[str] = mapped_column(String(10), default="ai")

    # если ответ из базы знаний — ссылка на запись
    kb_entry_id: Mapped[int | None] = mapped_column(
        ForeignKey("kb_entries.id"), nullable=True
    )
    kb_entry = relationship(KnowledgeBaseEntry)

    # оценка пользователя: 1 = полезно, -1 = бесполезно, 0 = без оценки
    feedback: Mapped[int] = mapped_column(Integer, default=0)

    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )