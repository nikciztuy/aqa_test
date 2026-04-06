import json as json_lib
import logging
from typing import Any, Dict, Mapping, Optional, Union

import allure
import requests
from requests import Response, Session
from config import settings


class ApiClient:
    def __init__(
        self,
        session: Optional[Session] = None,
        headers: Optional[Mapping[str, str]] = None,
        timeout: Optional[Union[int, float]] = None,
    ) -> None:
        self.session = session or requests.Session()
        self.default_headers = dict(headers or {})
        self._base_url = settings.base_url.rstrip('/')
        self._url = self._base_url
        self.timeout = timeout
        self.logger = logging.getLogger(self.__class__.__name__)

    @property
    def url(self) -> str:
        return self._url

    @url.setter
    def url(self, value: str):
        normalized_value = value.rstrip("/")
        if not normalized_value.startswith(self._base_url):
            raise ValueError('URL must be based on the configured base URL')
        self._url = normalized_value

    def request(
        self,
        method: str,
        url: str,
        params: Optional[Mapping[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        headers: Optional[Mapping[str, str]] = None,
        timeout: Optional[Union[int, float]] = None,
    ) -> Response:
        request_json = json
        request_headers = {**self.default_headers, **dict(headers or {})}
        request_timeout = timeout if timeout is not None else self.timeout

        self.logger.info(
            'Request: method=%s url=%s params=%s json=%s headers=%s timeout=%s',
            method,
            url,
            params,
            request_json,
            request_headers,
            request_timeout,
        )

        with allure.step(f'{method} {url}'):
            with allure.step('request'):
                allure.attach(
                    json_lib.dumps(request_headers, indent=2, ensure_ascii=False, default=str),
                    'headers',
                    allure.attachment_type.JSON,
                )
                allure.attach(
                    json_lib.dumps(params, indent=2, ensure_ascii=False, default=str),
                    'params',
                    allure.attachment_type.JSON,
                )
                allure.attach(
                    json_lib.dumps(request_json, indent=2, ensure_ascii=False, default=str),
                    'body',
                    allure.attachment_type.JSON,
                )

            response = self.session.request(
                method=method,
                url=url,
                params=params,
                json=request_json,
                headers=request_headers,
                timeout=request_timeout,
            )

            self.logger.info(
                'Response: status=%s url=%s body=%s',
                response.status_code,
                response.url,
                response.text,
            )

            with allure.step('response'):
                allure.attach(str(response.status_code), 'status_code', allure.attachment_type.TEXT)
                allure.attach(
                    json_lib.dumps(dict(response.headers), indent=2, ensure_ascii=False, default=str),
                    'headers',
                    allure.attachment_type.JSON,
                )
                allure.attach(response.text, 'body', allure.attachment_type.JSON)

            return response
