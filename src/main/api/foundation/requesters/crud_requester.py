from typing import Optional
from src.main.api.confings.confing import Confing
import requests
from requests import Response
import allure

from src.main.api.foundation.http_requester import HttpRequester
from src.main.api.models.base_model import BaseModel


class CrudRequester(HttpRequester):
    def post(self,model: Optional[BaseModel]) -> Response:
        body = model.model_dump() if model is not None else ''

        with allure.step(f'POST {Confing.fetch("backendURL")}/{self.endpoint.value.url}'):
            allure.attach(str(body), 'Request body', allure.attachment_type.JSON)
        response = requests.post(
            url=f"{Confing.fetch("backendURL")}/{self.endpoint.value.url}",
            headers= self.request_spec,
            json=body
        )

        allure.attach(
            response.text,
            'Response body',
            allure.attachment_type.JSON
        )

        self.response_spec(response)
        return response


    def delete(self, user_id: int) -> Response:
        response = requests.delete(
            url=f"{Confing.fetch("backendURL")}/{self.endpoint.value.url}/{user_id}",
            headers=self.request_spec
        )
        self.response_spec(response)
        return response



    def get(self,id: int | None = None)-> Response:
        with allure.step(f'GET {Confing.fetch("backendURL")}/{self.endpoint.value.url}'):
            pass
        response = requests.get(
            url=f"{Confing.fetch('backendURL')}/{self.endpoint.value.url}{f'/{id}' if id is not None else ''}",
            headers=self.request_spec
        )

        allure.attach(
            response.text,
            'Response body',
            allure.attachment_type.JSON
        )

        self.response_spec(response)
        return response