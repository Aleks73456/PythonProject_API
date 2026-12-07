from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class DepositSteps(BaseSteps):

    def create_deposit(self, create_deposit_request: CreateDepositRequest, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username,
                password=create_user_request.password),
            Endpoint.CREATE_DEPOSIT,
            ResponseSpecs.request_ok()
        ).post(create_deposit_request)
        return response


    def bad_deposit(self, create_deposit_request: CreateDepositRequest, create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username,
                password=create_user_request.password),
            Endpoint.CREATE_DEPOSIT,
            ResponseSpecs.request_bad()
        ).post(create_deposit_request)
        return response
