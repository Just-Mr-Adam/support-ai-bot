from aiogram import Router, types
from aiogram.filters import Command

from core.db import SessionLocal
from core.models import Question

router = Router() # Создание роутера

# Обработчик команды /start
@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Я AI-ассистент техподдержки. Напиши свой вопрос, и я постораюсь на него ответить."
    )

# Обработчик всех остальных текстовых сообщений
@router.message()
async def handle_question(message: types.Message):
    user_id = message.from_user.id
    username = message.from_user.username or ""
    text = message.text

    # Открытие сессии с базой данных
    with SessionLocal() as session:
        new_question = Question(
            user_id=user_id,
            username=username,
            question_text=text,
            answer_text="Ответ-Заглушка",
            source="ai" 
        )
        session.add(new_question)
        session.commit() # Сохранение в БД

    await message.answer(
        f"Ответ на вопрос {text}"
    )