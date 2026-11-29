from pydantic import BaseModel

# Базовая схема с общими полями
class KBEntryBase(BaseModel):
    question: str
    answer: str

# Схема для создания
class KBEntryCreate(KBEntryBase):
    pass

# Схема для ответа
class KBEntryResponse(KBEntryBase):
    id: int

    class Config:
        from_attributes = True