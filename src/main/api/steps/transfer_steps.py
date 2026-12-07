from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class TransferSteps(BaseSteps):

    def transfer(self, transfer_request: TransferRequest,create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username,
                password=create_user_request.password),
            Endpoint.Transfer,
            ResponseSpecs.request_ok()
        ).post(transfer_request)
        return response



    def bad_transfer(self, transfer_request: TransferRequest,create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username,
                password=create_user_request.password),
            Endpoint.Transfer,
            ResponseSpecs.request_bad()
        ).post(transfer_request)
        return response