from core.db import SessionLocal, init_db
from core.models import KnowledgeBaseEntry

# Этот скрипт добавляет базовые вопросы, если база знаний пуста, чтобы бот мог сразу на них отвечать.

def seed_database():
    init_db()
    
    with SessionLocal() as session:
        if session.query(KnowledgeBaseEntry).count() > 0:
            return

        entries = [
            KnowledgeBaseEntry(
                question="Как сбросить пароль?",
                answer="Перейдите в настройки профиля, выберите 'Безопасность' и нажмите 'Сменить пароль'."
            ),
            KnowledgeBaseEntry(
                question="Как перезагрузить роутер?",
                answer="Отключите роутер от питания на 10 секунд, затем включите обратно."
            ),
            KnowledgeBaseEntry(
                question="Где найти чек об оплате?",
                answer="Чек можно скачать в личном кабинете в разделе 'История операций'."
            ),
            KnowledgeBaseEntry(
                question="Как связаться с поддержкой?",
                answer="Напишите нам в чат или позвоните по номеру +7-XXX-XXX-XX-XX."
            )
        ]
        session.add_all(entries)
        session.commit()

if __name__ == "__main__":
    seed_database()