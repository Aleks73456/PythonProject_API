from dataclasses import dataclass
from enum import Enum
from typing import Type, Optional

from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_credit_repay_request import CreateRepayRequest
from src.main.api.models.create_credit_repay_response import CreateRepayResponse
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_credit_response import CreateCreditResponse
from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.create_deposit_response import CreateDepositResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_request_with_credit_role import CreateUserRequestWithCreditRole
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.get_credit_history_response import AccountCreditsResponse
from src.main.api.models.get_transactions_response import AccountTransactionsResponse
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.models.transfer_response import TransferResponse


@dataclass
class EndpointConfiguration:

    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]


class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        request_model=CreateUserRequest,
        url = "admin/create",
        response_model = CreateUserResponse
    )

    ADMIN_CREATE_USER_WITH_CREDIT_ROLE = EndpointConfiguration(
        request_model=CreateUserRequestWithCreditRole,
        url = "admin/create",
        response_model = CreateUserResponse
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        request_model=None,
        url="admin/users",
        response_model=None
    )

    LOGIN_USER = EndpointConfiguration(
        request_model=LoginUserRequest,
        url="auth/token/login",
        response_model=LoginUserResponse
    )


    CREATE_ACCOUNT = EndpointConfiguration(
        request_model=None,
        url="account/create",
        response_model=CreateAccountResponse
    )


    CREATE_DEPOSIT = EndpointConfiguration(
        request_model=CreateDepositRequest,
        url="account/deposit",
        response_model=CreateDepositResponse
    )


    GET_TRANSACTIONS = EndpointConfiguration(
        request_model=None,
        url="account/transactions",
        response_model= AccountTransactionsResponse
    )



    Transfer = EndpointConfiguration(
        request_model=TransferRequest,
        url="account/transfer",
        response_model= TransferResponse
    )

    CREATE_CREDIT = EndpointConfiguration(
        request_model=CreateCreditRequest,
        url="credit/request",
        response_model=CreateCreditResponse
    )


    GET_CREDIT_HISTORY = EndpointConfiguration(
        request_model=None,
        url="credit/history",
        response_model= AccountCreditsResponse
    )

    CREATE_REPAY = EndpointConfiguration(
        request_model=CreateRepayRequest,
        url="credit/repay",
        response_model= CreateRepayResponse
    )




