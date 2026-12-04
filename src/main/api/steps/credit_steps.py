from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_request_with_credit_role import CreateUserRequestWithCreditRole
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class CreditSteps(BaseSteps):

    def create_credit(self, create_credit_request: CreateCreditRequest,create_user_request_with_credit_role:CreateUserRequestWithCreditRole):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request_with_credit_role.username,
                password = create_user_request_with_credit_role.password),
            Endpoint.CREATE_CREDIT,
            ResponseSpecs.request_created()
        ).post(create_credit_request)
        return response


    def credit_bad(self,create_credit_request: CreateCreditRequest,create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username,
                password=create_user_request.password),
            Endpoint.CREATE_CREDIT,
            ResponseSpecs.request_forbidden()
        ).post(create_credit_request)
        return response