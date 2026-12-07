import pytest
from src.main.api.helpers.utils import credit_5000



@pytest.fixture
def created_credit(api_manager, create_user_request_with_role_credit):

    account, create_credit_request = credit_5000(api_manager,create_user_request_with_role_credit)
    credit = api_manager.credit_steps.create_credit(create_credit_request,create_user_request_with_role_credit)

    return account, credit