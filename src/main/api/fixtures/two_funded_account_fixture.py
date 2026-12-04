import pytest

from src.main.api.models.create_deposit_request import CreateDepositRequest



@pytest.fixture
def two_funded_accounts(api_manager, create_user_request):
    account_1 = api_manager.user_steps.create_account(create_user_request)

    account_2 = api_manager.user_steps.create_account(create_user_request)

    create_deposit_request = CreateDepositRequest(accountId=account_1.id, amount=3000)
    create_deposit_request_2 = CreateDepositRequest(accountId=account_2.id, amount=1000)

    api_manager.deposit_steps.create_deposit(create_deposit_request, create_user_request)
    api_manager.deposit_steps.create_deposit(create_deposit_request_2, create_user_request)

    return account_1, account_2