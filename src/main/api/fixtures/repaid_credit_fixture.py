import pytest


from src.main.api.models.create_credit_repay_request import CreateRepayRequest



@pytest.fixture
def repaid_credit(api_manager, create_user_request_with_role_credit,created_credit):
    account, credit = created_credit

    create_repay_request = CreateRepayRequest(creditId=credit.creditId,accountId=account.id,amount=5000)

    response = api_manager.repay_steps.create_repay(create_repay_request,create_user_request_with_role_credit)

    assert response.amountDeposited == 5000

    return account, credit, create_repay_request

