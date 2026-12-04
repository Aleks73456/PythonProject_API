from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_credit_repay_request import CreateRepayRequest
from src.main.api.models.create_user_request_with_credit_role import CreateUserRequestWithCreditRole
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class RepaySteps(BaseSteps):

    def create_repay(self, create_credit_repay_request: CreateRepayRequest,create_user_request_with_credit_role:CreateUserRequestWithCreditRole):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request_with_credit_role.username,
                password = create_user_request_with_credit_role.password),
            Endpoint.CREATE_REPAY,
            ResponseSpecs.request_ok()
        ).post(create_credit_repay_request)
        return response

    def create_repay_bad(self, create_credit_repay_request: CreateRepayRequest,create_user_request_with_credit_role:CreateUserRequestWithCreditRole):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request_with_credit_role.username,
                password = create_user_request_with_credit_role.password),
            Endpoint.CREATE_REPAY,
            ResponseSpecs.request_unprocessable_entity()
        ).post(create_credit_repay_request)
        return response