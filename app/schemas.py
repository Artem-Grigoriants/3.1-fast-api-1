from pydantic import BaseModel, Field
from datetime import datetime

# 1. Схема для создания (POST)
class AdvertisementCreate(BaseModel):
    title: str
    description: str
    price: float = Field(..., ge=0, description="Цена не может быть отрицательной")
    author: str

# 2. Схема для обновления (PATCH)
#ЕСЛИ цену передали, она должна проходить проверку ge=0.
class AdvertisementUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    # default=None делает поле необязательным
    price: float | None = Field(default=None, ge=0, description="Цена не может быть отрицательной")
    author: str | None = None

# 3. Схема для ответа (GET)
# Наследуемся от Create
# Добавляем id и дату.
class AdvertisementResponse(AdvertisementCreate):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True


# from datetime import datetime
# from pydantic import BaseModel, Field
#
# #Схема для обновления
# class AdvertisementUpdate(BaseModel):
#     title: str | None = None
#     description: str | None = None
#     price: float | None = None
#     author: str | None = None
#
# #Схема для создания(POST запрос)
# class AdvertisementCreate(AdvertisementUpdate):
#     pass
#
#
# #Схема для ответа(GET запрос)
# class AdvertisementResponse(AdvertisementUpdate):
#     id: int
#     created_at: datetime
#
#     class Config:
#         orm_mode = True