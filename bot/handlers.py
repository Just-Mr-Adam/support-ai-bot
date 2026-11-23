from aiogram import Router, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

from core.db import SessionLocal
from core.models import Question
from core.search import find_in_kb
from core.ai import generate_ai_answer

router = Router()

# Обработчик команды /start
@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Задай вопрос, и я постараюсь на него ответить.")

# Обработчик текстовых сообщений
@router.message(F.text)
async def handle_question(message: types.Message):
    user_id = message.from_user.id
    username = message.from_user.username or ""
    text = message.text

    with SessionLocal() as session:
        # Пытаемся найти ответ в локальной базе
        kb_result = find_in_kb(session, text)
        
        if kb_result:
            answer = kb_result.answer
            source = "kb"
            kb_entry_id = kb_result.id # Ссылка на запись в KB
        else:
            answer = await generate_ai_answer(text)
            source = "ai"
            kb_entry_id = None # Нет ссылки, так как ответил ИИ

        # Сохранение истории в БД
        new_question = Question(
            user_id=user_id,
            username=username,
            question_text=text,
            answer_text=answer,
            source=source,
            kb_entry_id=kb_entry_id
        )
        session.add(new_question)
        session.commit()
        
        question_id = new_question.id

    # Кнопки оценки
    builder = InlineKeyboardBuilder()
    builder.button(text="👍 Полезно", callback_data=f"feedback:{question_id}:1")
    builder.button(text="👎 Бесполезно", callback_data=f"feedback:{question_id}:-1")
    builder.adjust(2) # Ставим кнопки в один ряд

    prefix = "🤖 *AI-ответ:*\n\n" if source == "ai" else "📚 *Из базы знаний:*\n\n"
    
    await message.answer(
        text=f"{prefix}{answer}",
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )

# Обработчик нажатий на кнопки (фидбек)
@router.callback_query(F.data.startswith("feedback:"))
async def process_feedback(callback: types.CallbackQuery):
    _, question_id, rating = callback.data.split(":")
    
    with SessionLocal() as session:
        question = session.query(Question).filter(Question.id == int(question_id)).first()
        if question:
            question.feedback = int(rating)
            session.commit()
            await callback.answer("Спасибо за вашу оценку!")
        else:
            await callback.answer("Вопрос не найден в базе.")