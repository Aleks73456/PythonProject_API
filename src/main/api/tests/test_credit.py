from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_request_with_credit_role import CreateUserRequestWithCreditRole


class TestCredit:




    def test_credit(self,api_manager:ApiManager, create_user_request_with_role_credit:CreateUserRequestWithCreditRole,db_session: Session):

        account = api_manager.user_steps.create_account(create_user_request_with_role_credit)
        create_credit_request = CreateCreditRequest(accountId = account.id, amount = 5000, termMonths = 12)
        response = api_manager.credit_steps.create_credit(create_credit_request,create_user_request_with_role_credit)

        assert response.amount == 5000
        assert response.id  == account.id

        credit_from_db = Credit.get_credit_by_id(db_session, response.id)

        assert credit_from_db.amount == response.amount, 'Неверная сумма кредита'
        assert credit_from_db.account_id == response.id, "Кредит выдан на неправильный счет"
        assert credit_from_db is not None, "Поле кердита для созданного аккаунта отсутсвует в бд"





    def test_credit_fail(self,api_manager:ApiManager, create_user_request:CreateUserRequest,db_session: Session):


        account = api_manager.user_steps.create_account(create_user_request)
        create_credit_request = CreateCreditRequest(accountId=account.id, amount=5000, termMonths=12)
        response = api_manager.credit_steps.credit_bad(create_credit_request,create_user_request)


        assert "ROLE_CREDIT access required" in response.text

        response_history_credit = api_manager.credit_history_steps.credit_history_user_bad(create_user_request)

        assert "ROLE_CREDIT access required" in response_history_credit.text

        credit_from_db = Credit.get_credit_by_id(db_session, account.id)
        assert credit_from_db is None, "Поле кредита для созданного аккаунта отображается в бд"
