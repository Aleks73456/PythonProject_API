from http import HTTPStatus

import requests
from requests import Response

from src.main.api.models.get_transactions_response import AccountTransactionsResponse
from src.main.api.requests.requester import Requester, PostRequester, GetRequester


class GetTransactionRequester(GetRequester):
    def get(self, account_id: int) -> AccountTransactionsResponse | Response:
        url = f'{self.base_url}/account/transactions/{account_id}'
        response = requests.get(headers = self.headers,
                                 url = url)
        self.response_spec(response)
        if response.status_code in [HTTPStatus.OK, HTTPStatus.CREATED]:
            return AccountTransactionsResponse(**response.json())
        return response