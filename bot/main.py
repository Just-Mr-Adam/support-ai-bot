import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession

from core.config import settings
from core.db import init_db
from bot.handlers import router

async def main():
    init_db()
    print("БД инициализирована")

    session = None
    if settings.telegram_proxy_url:
        session = AiohttpSession(proxy=settings.telegram_proxy_url)

    bot = Bot(token=settings.bot_token, session=session)
    
    dp = Dispatcher()
    dp.include_router(router)

    print("Бот запущен")

    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")