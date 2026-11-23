from openai import AsyncOpenAI
from core.config import settings

async def generate_ai_answer(question: str) -> str:
    if not settings.openai_api_key:
        return "🤖 Извините, сервис ИИ временно недоступен."

    client = AsyncOpenAI(
        api_key=settings.openai_api_key,
        base_url=settings.ai_base_url if settings.ai_base_url else None
    )

    try:
        response = await client.chat.completions.create(
            model=settings.ai_model_name,
            messages=[
                {"role": "system", "content": "Ты — вежливый ассистент техподдержки. Отвечай кратко и по делу."},
                {"role": "user", "content": question}
            ],
            temperature=0.7,
            max_tokens=300
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Ошибка при запросе к ИИ: {e}")
        return "🤖 Извините, у меня проблемы с подключением к нейросети."