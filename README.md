# Support AI Bot 🤖

Pet-проект: Telegram-бот для автоматизации техподдержки с интеграцией базы знаний и нейросетей.

## 🚀 Функционал
- Поиск ответов в базе знаний (TF-IDF + косинусное сходство).
- Fallback на ИИ (OpenAI / Groq) при отсутствии ответа в базе.
- Сбор обратной связи (кнопки 👍/👎).
- Веб-админка на FastAPI для управления базой знаний.
- Поддержка работы через прокси для Telegram.
- Полная контейнеризация (Docker Compose).
- CI/CD через GitHub Actions.

## 🛠 Стек технологий
- **Язык**: Python 3.11
- **Telegram Bot**: aiogram 3.x
- **Веб-фреймворк**: FastAPI, Uvicorn
- **База данных**: SQLite, SQLAlchemy (ORM)
- **AI**: OpenAI API (совместимо с Groq, OpenRouter)
- **Тестирование**: Pytest
- **Инфраструктура**: Docker, Docker Compose, GitHub Actions

## 📦 Запуск проекта

### 1. Подготовка окружения
Скопируйте шаблон конфигурации:
```bash
cp .env.example .env