"""Модуль содержит хелперы"""
import allure
from requests import Response


@allure.step('Проверить статус код ответа')
def assert_status_code(response: Response, expected_status_code: int = 200):
    assert response.status_code == expected_status_code, (
        f'Ожидался статус-код {expected_status_code}, '
        f'но пришел {response.status_code}. '
        f'Тело ответа: {response.text}'
    )
