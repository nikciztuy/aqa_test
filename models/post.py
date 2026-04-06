"""Модуль содержит модель данных поста"""
from pydantic import BaseModel, StrictInt, StrictStr, Field


class PostResponseDto(BaseModel):
    """Модель данных поста"""
    id: StrictInt = Field(description='Идентификатор поста')
    userId: StrictInt = Field(description='Идентификатор пользователя')
    title: StrictStr = Field(description='Заголовок поста')
    body: StrictStr = Field(description='Содержание поста')
