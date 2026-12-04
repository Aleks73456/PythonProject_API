from typing import List, Any

from src.main.api.steps.admin_steps import AdminSteps
from src.main.api.steps.credit_history_steps import CreditHistorySteps
from src.main.api.steps.credit_steps import CreditSteps
from src.main.api.steps.deposit_steps import DepositSteps
from src.main.api.steps.repay_steps import RepaySteps
from src.main.api.steps.transactions_steps import TransactionsSteps
from src.main.api.steps.transfer_steps import TransferSteps
from src.main.api.steps.user_steps import UserSteps


class ApiManager:
    def __init__(self, created_obj: List[Any]):
        self.admin_steps = AdminSteps(created_obj)
        self.user_steps = UserSteps(created_obj)
        self.deposit_steps = DepositSteps(created_obj)
        self.transactions_steps = TransactionsSteps(created_obj)
        self.transfer_steps = TransferSteps(created_obj)
        self.credit_steps = CreditSteps(created_obj)
        self.credit_history_steps = CreditHistorySteps(created_obj)
        self.repay_steps = RepaySteps(created_obj)

