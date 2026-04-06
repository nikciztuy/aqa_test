import allure
import pytest
from typing import List

from api.posts_api import PostsApi
from helpers.api_assertions import assert_status_code
from models.post import PostResponseDto


@allure.epic('JSONPlaceholder')
@allure.feature('Posts')
class TestPosts:

    @allure.story('Карточка поста')
    @allure.title('Получить пост по id')
    @pytest.mark.parametrize('get_post_by_id', [1, 11], indirect=True)
    def test_get_post_by_id(self, get_post_by_id: PostResponseDto):
        response = PostsApi().get_post_by_id(post_id=get_post_by_id.id)

        assert_status_code(response=response)

        actual_post = PostResponseDto.model_validate(response.json())

        assert actual_post == get_post_by_id, (
            f'Посты отличаются!\nОжидаемый пост:{get_post_by_id}\nФактический пост:{actual_post}'
        )

    @allure.story('Список постов пользователя')
    @allure.title('Получить посты по id пользователя')
    @pytest.mark.parametrize('get_posts_by_user_id', [1, 2], indirect=True)
    def test_get_posts_by_user_id(self, get_posts_by_user_id: List[PostResponseDto]):
        expected_user_id = get_posts_by_user_id[0].userId

        response = PostsApi().get_posts_by_user_id(user_id=expected_user_id)

        assert_status_code(response=response)

        actual_posts = [PostResponseDto.model_validate(item) for item in response.json()]

        for actual_post, expected_post in zip(actual_posts, get_posts_by_user_id):
            assert actual_post == expected_post, (
                f'Посты отличаются!\nОжидаемый пост:{expected_post}\nФактический пост:{actual_post}'
            )
