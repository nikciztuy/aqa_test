"""Модуль содержит запросы к Постам"""
from typing import Optional

import allure
from requests import Response, Session

from api.api_client import ApiClient
from config import settings


class PostsApi(ApiClient):
    def __init__(
        self,
        session: Optional[Session] = None,
    ) -> None:
        super().__init__(
            session=session,
            headers={'Content-Type': 'application/json'},
            timeout=settings.timeout,
        )

        self.url = f'{self.url}/posts'

    @allure.step('Получить все посты')
    def get_posts(self) -> Response:
        return self.request(method='GET', url=self.url)

    @allure.step('Получить пост по айди')
    def get_post_by_id(self, post_id: int) -> Response:
        return self.request(
            method='GET',
            url=f'{self.url}/{post_id}',
        )

    @allure.step('Получить пост по айди пользователя')
    def get_posts_by_user_id(self, user_id: int) -> Response:
        return self.request(
            method='GET',
            url=self.url,
            params={'userId': user_id},
        )
