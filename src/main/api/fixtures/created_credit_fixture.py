import pytest


from src.main.api.models.create_credit_request import CreateCreditRequest


@pytest.fixture
def created_credit(api_manager, create_user_request_with_role_credit):
    account = api_manager.user_steps.create_account(create_user_request_with_role_credit)

    create_credit_request = CreateCreditRequest(accountId=account.id,amount=5000,termMonths=12)

    credit = api_manager.credit_steps.create_credit(create_credit_request,create_user_request_with_role_credit)

    return account, credit