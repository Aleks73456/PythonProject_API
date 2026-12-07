import pytest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.helpers.utils import deposit_1000, deposit_999
from sqlalchemy.orm import Session
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestAccountDeposit:

   def test_deposit(self,api_manager: ApiManager, create_user_request:CreateUserRequest,db_session:Session):

        create_deposit_request, expected_balance = deposit_1000(api_manager,create_user_request)

        response = api_manager.deposit_steps.create_deposit(create_deposit_request, create_user_request)

        assert response.balance == expected_balance

        account_from_db = Account.get_account_by_id(db_session, response.id)

        assert account_from_db is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
        assert account_from_db.balance == response.balance, "Баланс не пополнился"


   def test_deposit_fail(self,api_manager:ApiManager, create_user_request:CreateUserRequest,db_session:Session):

       create_deposit_request,account= deposit_999(api_manager,create_user_request)

       response = api_manager.deposit_steps.bad_deposit(create_deposit_request,create_user_request)

       assert "Amount must be between 1000 and 9000" in response.text

       response_transactions = api_manager.transactions_steps.transactions_user(account.id, create_user_request)

       assert response_transactions.balance == account.balance

       account_from_db = Account.get_account_by_id(db_session, account.id)

       assert account_from_db is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
       assert account_from_db.balance == account.balance, "Баланс остался прежним"


