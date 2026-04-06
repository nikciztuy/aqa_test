"""модуль содержит фикстуры для работы с Постами"""
import allure
import pytest
from typing import List

from api.posts_api import PostsApi
from helpers.api_assertions import assert_status_code
from models.post import PostResponseDto


@pytest.fixture(scope='session')
@allure.title('Фикстура. Получить все посты')
def get_all_posts() -> List[PostResponseDto]:
    response = PostsApi().get_posts()

    assert_status_code(response=response)

    posts = [PostResponseDto.model_validate(item) for item in response.json()]

    assert posts, 'Посты не найдены!'

    return posts


@allure.title('Фикстура. Получить пост по id')
@pytest.fixture
def get_post_by_id(get_all_posts: List[PostResponseDto], request) -> PostResponseDto:
    """Фикстура. Получить пост по id

    Args:
        get_all_posts: список всех постов
        request:       id поста
    """
    post_id = request.param
    post = next((item for item in get_all_posts if item.id == post_id), None)

    assert post is not None, f'Пост с id={post_id} не найден среди всех постов!'

    return post


@allure.title('Фикстура. Получить пост по id пользователя')
@pytest.fixture
def get_posts_by_user_id(get_all_posts: List[PostResponseDto], request) -> List[PostResponseDto]:
    """Фикстура. Получить пост по id пользователя

    Args:
        get_all_posts: список всех постов
        request:       id пользователя
    """
    user_id = request.param
    posts = [item for item in get_all_posts if item.userId == user_id]

    assert posts, f'Не найдено постов для пользователя с id={user_id}'

    return posts
