from src.main.api.classes.api_manager import ApiManager
from src.main.api.helpers.utils import repay
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_credit_repay_request import CreateRepayRequest
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from sqlalchemy.orm import Session
from src.main.api.models.create_credit_response import CreateCreditResponse
from src.main.api.models.create_user_request_with_credit_role import CreateUserRequestWithCreditRole


class TestRepay:

   def test_repay(self,api_manager:ApiManager, create_user_request_with_role_credit:CreateUserRequestWithCreditRole,db_session: Session,created_credit:tuple[CreateAccountResponse, CreateCreditResponse]):

       create_repay_request, response,account, credit = repay(api_manager, create_user_request_with_role_credit,created_credit)

       assert response.amountDeposited == create_repay_request.amount

       response_history_credit = api_manager.credit_history_steps.credit_history_user(create_user_request_with_role_credit)

       credit_from_history = api_manager.credit_history_steps.get_credit_by_id(response_history_credit, credit.creditId)

       assert credit_from_history.creditId == credit.creditId
       assert credit_from_history.balance == 0

       credit_from_db = Credit.get_credit_by_id(db_session, account.id)

       assert credit_from_db.balance == 0, "Кредит не погашен"
       assert credit_from_db is not None, "Поле кредита для созданного аккаунта отсутсвует в бд"


   def test_repay_failed(self,api_manager:ApiManager, create_user_request_with_role_credit:CreateUserRequestWithCreditRole,db_session: Session, repaid_credit:tuple[CreateAccountResponse, CreateCreditResponse, CreateRepayRequest]):

       account, credit, create_repay_request = repaid_credit

       response = api_manager.repay_steps.create_repay_bad(create_repay_request,create_user_request_with_role_credit)

       assert "Insufficient funds. Current balance: 0.00, required: 5000.00" in response.text

       response_history_credit = api_manager.credit_history_steps.credit_history_user(create_user_request_with_role_credit)

       credit_from_history = api_manager.credit_history_steps.get_credit_by_id(response_history_credit, credit.creditId)

       assert credit_from_history .creditId == credit.creditId
       assert credit_from_history.balance == 0

       credit_from_db = Credit.get_credit_by_id(db_session, account.id)

       assert credit_from_db.balance == credit_from_history.balance, "Произошло поыторное списание, ошибка"
       assert credit_from_db is not None, "Поле кредита для созданного аккаунта отсутсвует в бд"






