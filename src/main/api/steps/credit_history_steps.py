from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_request_with_credit_role import CreateUserRequestWithCreditRole
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class CreditHistorySteps(BaseSteps):
    def credit_history_user(self,create_user_request_with_credit_role:CreateUserRequestWithCreditRole):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request_with_credit_role.username,
                password = create_user_request_with_credit_role.password),
            Endpoint.GET_CREDIT_HISTORY,
            ResponseSpecs.request_ok()
        ).get()
        return response


    def credit_history_user_bad(self,create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username,
                password=create_user_request.password),
            Endpoint.GET_CREDIT_HISTORY,
            ResponseSpecs.request_forbidden()
        ).get()
        return response

    def get_credit_by_id(self, response, credit_id: int):
        return next(
            item for item in response.credits
            if item.creditId == credit_id
        )