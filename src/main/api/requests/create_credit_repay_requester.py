from requests import Response
import requests
from http import HTTPStatus

from src.main.api.models.create_credit_repay_request import CreateRepayRequest
from src.main.api.models.create_credit_repay_response import CreateRepayResponse
from src.main.api.requests.requester import PostRequester


class CreateRepayRequester(PostRequester):
    def post(self, create_credit_repay_request : CreateRepayRequest) -> CreateRepayResponse | Response:
        url = f'{self.base_url}/credit/repay'
        response = requests.post(url=url,
                                 json=create_credit_repay_request.model_dump(),
                                 headers=self.headers)
        self.response_spec(response)
        if response.status_code in [HTTPStatus.OK, HTTPStatus.CREATED]:
           return CreateRepayResponse(**response.json())
        return response