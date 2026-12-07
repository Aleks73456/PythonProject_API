
import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_deposit_request import CreateDepositRequest
from sqlalchemy.orm import Session
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_request_with_credit_role import CreateUserRequestWithCreditRole


@pytest.mark.api
class TestAccountDeposit:

   def test_deposit(self,api_manager: ApiManager, create_user_request:CreateUserRequest,db_session:Session):

        account = api_manager.user_steps.create_account(create_user_request)
        create_deposit_request = CreateDepositRequest(accountId = account.id, amount = 1000)
        response = api_manager.deposit_steps.create_deposit(create_deposit_request, create_user_request)

        assert response.balance == account.balance + 1000

        account_from_db = Account.get_account_by_id(db_session, response.id)

        assert account_from_db is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
        assert account_from_db.balance == response.balance, "Баланс не пополнился"


   def test_deposit_fail(self,api_manager:ApiManager, create_user_request:CreateUserRequest,db_session:Session):

       account = api_manager.user_steps.create_account(create_user_request)
       create_deposit_request = CreateDepositRequest(accountId=account.id, amount=999)
       response = api_manager.deposit_steps.bad_deposit(create_deposit_request,create_user_request)

       assert "Amount must be between 1000 and 9000" in response.text

       response_transactions = api_manager.transactions_steps.transactions_user(account.id, create_user_request)

       assert response_transactions.balance == account.balance

       account_from_db = Account.get_account_by_id(db_session, account.id)

       assert account_from_db is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
       assert account_from_db.balance == account.balance, "Баланс остался прежним"


