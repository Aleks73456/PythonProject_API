from src.main.api.classes.api_manager import ApiManager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_credit_repay_request import CreateRepayRequest
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_credit_response import CreateCreditResponse
from src.main.api.models.create_deposit_request import CreateDepositRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_request_with_credit_role import CreateUserRequestWithCreditRole
from src.main.api.models.transfer_request import TransferRequest


def deposit_1000(api_manager: ApiManager, create_user_request:CreateUserRequest):

    account = api_manager.user_steps.create_account(create_user_request)

    create_deposit_request = CreateDepositRequest(accountId=account.id, amount=1000)

    expected_balance = account.balance + 1000

    return create_deposit_request, expected_balance

def deposit_999(api_manager:ApiManager, create_user_request:CreateUserRequest):

    account = api_manager.user_steps.create_account(create_user_request)

    create_deposit_request = CreateDepositRequest(accountId=account.id, amount=999)

    return create_deposit_request,account



def credit_5000(api_manager:ApiManager, create_user_request: CreateUserRequest | CreateUserRequestWithCreditRole):

    account = api_manager.user_steps.create_account(create_user_request)

    term_months = RandomModelGenerator._generate_from_regex(r'^([1-9]|1[0-2])$',int)
    create_credit_request = CreateCreditRequest(accountId=account.id,amount=5000,termMonths=term_months)

    return account, create_credit_request

def transfer_500(api_manager:ApiManager, create_user_request:CreateUserRequest, two_funded_accounts:tuple[CreateAccountResponse, CreateAccountResponse]):

    account_1, account_2 = two_funded_accounts

    account_1_before = api_manager.transactions_steps.transactions_user(account_1.id, create_user_request)
    account_2_before = api_manager.transactions_steps.transactions_user(account_2.id, create_user_request)

    transfer_request = TransferRequest(fromAccountId=account_1.id,toAccountId=account_2.id,amount=500)

    expected_balance_1 = account_1_before.balance - transfer_request.amount
    expected_balance_2 = account_2_before.balance + transfer_request.amount

    response = api_manager.transfer_steps.transfer(transfer_request, create_user_request)

    return transfer_request, response, account_1, account_2,expected_balance_1,expected_balance_2


def transfer_499(api_manager:ApiManager, create_user_request:CreateUserRequest,two_funded_accounts:tuple[CreateAccountResponse, CreateAccountResponse]):

    account_1, account_2 = two_funded_accounts

    account_1_before = api_manager.transactions_steps.transactions_user(account_1.id, create_user_request)
    account_2_before = api_manager.transactions_steps.transactions_user(account_2.id, create_user_request)

    transfer_request = TransferRequest(fromAccountId=account_1.id, toAccountId=account_2.id, amount=499)

    expected_balance_1 = account_1_before.balance
    expected_balance_2 = account_2_before.balance

    response = api_manager.transfer_steps.bad_transfer(transfer_request, create_user_request)

    return transfer_request, response, account_1, account_2,expected_balance_1,expected_balance_2

def repay(api_manager:ApiManager, create_user_request_with_role_credit:CreateUserRequestWithCreditRole,created_credit:tuple[CreateAccountResponse, CreateCreditResponse]):

    account, credit = created_credit

    create_repay_request = CreateRepayRequest(creditId=credit.creditId, accountId=account.id, amount=5000)
    response = api_manager.repay_steps.create_repay(create_repay_request, create_user_request_with_role_credit)

    return create_repay_request, response,account, credit


