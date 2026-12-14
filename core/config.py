from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    database_url: str = "sqlite:///./data/support.db"
    admin_api_key: str = "changeme"

    bot_token: str = ""
    telegram_proxy_url: str = ""

    openai_api_key: str = ""
    ai_base_url: str = "" 
    ai_model_name: str = "gpt-3.5-turbo"
    ai_system_prompt: str = "Ты — вежливый ассистент техподдержки. Отвечай кратко, по делу и только на вопросы, связанные с услугами компании."


settings = Settings()