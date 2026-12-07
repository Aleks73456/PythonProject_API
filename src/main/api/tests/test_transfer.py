from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction



class TestTransfer:


    def test_transfer(self,api_manager:ApiManager, create_user_request:CreateUserRequest,db_session:Session,two_funded_accounts:tuple[CreateAccountResponse, CreateAccountResponse]):

        account_1, account_2 = two_funded_accounts

        transfer_request = TransferRequest(fromAccountId=account_1.id,toAccountId=account_2.id,amount=500)
        response = api_manager.transfer_steps.transfer(transfer_request, create_user_request)

        assert response.fromAccountIdBalance == 2500

        response_transactions = api_manager.transactions_steps.transactions_user(account_2.id,create_user_request)

        assert response_transactions.balance == 1500

        account_from_db = Account.get_account_by_id(db_session, account_1.id)

        assert account_from_db is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
        assert account_from_db.balance == response.fromAccountIdBalance, "У отправителя не изменился баланс"

        account_from_db_2 = Account.get_account_by_id(db_session, account_2.id)

        assert account_from_db_2 is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
        assert account_from_db_2.balance == response_transactions.balance, "У получателя не изменился баланс"

        transaction_from_db = Transaction.get_transaction_by_id(db_session, account_1.id)

        assert transaction_from_db.amount == transfer_request.amount, "Неверная сумма в истории транзакций"





    def test_transfer_fail(self,api_manager:ApiManager, create_user_request:CreateUserRequest,db_session:Session,two_funded_accounts:tuple[CreateAccountResponse, CreateAccountResponse]):

        account_1, account_2 = two_funded_accounts

        transfer_request = TransferRequest(fromAccountId=account_1.id, toAccountId=account_2.id, amount=499)
        response = api_manager.transfer_steps.bad_transfer(transfer_request,create_user_request)

        assert  "Amount must be between 500 and 10000" in response.text

        response_transactions = api_manager.transactions_steps.transactions_user(account_2.id,create_user_request)

        assert response_transactions.balance == 1000

        response_transactions_2 = api_manager.transactions_steps.transactions_user(account_1.id,create_user_request)

        assert response_transactions_2.balance == 3000

        account_from_db = Account.get_account_by_id(db_session, account_1.id)

        assert account_from_db is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
        assert account_from_db.balance == response_transactions_2.balance, "У отправителя изменился баланс, ошибка"

        account_from_db_2 = Account.get_account_by_id(db_session, account_2.id)

        assert account_from_db_2 is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
        assert account_from_db_2.balance == response_transactions.balance, "У получателя изменился баланс, ошибка"



