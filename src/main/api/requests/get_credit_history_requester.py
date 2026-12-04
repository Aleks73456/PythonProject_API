from http import HTTPStatus

import requests
from requests import Response

from src.main.api.models.get_credit_history_response import AccountCreditsResponse
from src.main.api.requests.requester import Requester, PostRequester, GetRequester


class GetCreditHistoryRequester(GetRequester):
    def get(self) -> AccountCreditsResponse | Response:
        url = f'{self.base_url}/credit/history'
        response = requests.get(headers = self.headers,
                                 url = url)
        self.response_spec(response)
        if response.status_code in [HTTPStatus.OK, HTTPStatus.CREATED]:
            return AccountCreditsResponse(**response.json())
        return response