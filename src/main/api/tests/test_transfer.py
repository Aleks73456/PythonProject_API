from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.helpers.utils import transfer_500, transfer_499
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction



class TestTransfer:

    def test_transfer(self,api_manager:ApiManager, create_user_request:CreateUserRequest,db_session:Session,two_funded_accounts:tuple[CreateAccountResponse, CreateAccountResponse]):

        transfer_request, response,account_1, account_2,expected_balance_1,expected_balance_2 = transfer_500(api_manager, create_user_request,two_funded_accounts)

        assert response.fromAccountIdBalance == expected_balance_1

        account_from_db = Account.get_account_by_id(db_session, account_1.id)

        assert account_from_db is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
        assert account_from_db.balance == response.fromAccountIdBalance, "У отправителя не изменился баланс"

        account_from_db_2 = Account.get_account_by_id(db_session, account_2.id)

        assert account_from_db_2 is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
        assert account_from_db_2.balance == expected_balance_2, "У получателя неверный баланс"

        transaction_from_db = Transaction.get_transaction_by_id(db_session, account_1.id)

        assert transaction_from_db.amount == transfer_request.amount, "Неверная сумма в истории транзакций"



    def test_transfer_fail(self,api_manager:ApiManager, create_user_request:CreateUserRequest,db_session:Session,two_funded_accounts:tuple[CreateAccountResponse, CreateAccountResponse]):

        transfer_request, response,account_1, account_2,expected_balance_1,expected_balance_2 = transfer_499(api_manager, create_user_request,two_funded_accounts)

        assert  "Amount must be between 500 and 10000" in response.text


        account_from_db = Account.get_account_by_id(db_session, account_1.id)

        assert account_from_db is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
        assert account_from_db.balance == expected_balance_1, "У отправителя изменился баланс, ошибка"

        account_from_db_2 = Account.get_account_by_id(db_session, account_2.id)

        assert account_from_db_2 is not None, "Поле баланса для созданного аккаунта отсутсвует в бд"
        assert account_from_db_2.balance == expected_balance_2, "У получателя изменился баланс, ошибка"



