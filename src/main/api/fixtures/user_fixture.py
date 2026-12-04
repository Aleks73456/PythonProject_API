import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_request_with_credit_role import CreateUserRequestWithCreditRole


@pytest.fixture
def create_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create(user_request)
    return user_request


@pytest.fixture
def create_user_request_with_role_credit(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequestWithCreditRole)
    api_manager.admin_steps.create(user_request)
    return user_request


