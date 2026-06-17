from dataclasses import dataclass
from datetime import datetime
from Common.enums.account_type import AccountType
from Common.enums.transaction_type import TransactionType
from Common.enums.bank_account_status import BackAccountStatus

@dataclass
class CreateTransactionRequest:
    account_number: int
    account_status : BackAccountStatus
    balance: float
    account_type : AccountType
    amount:float
    transaction_type:TransactionType
    transaction_insert_date: datetime
    destination_account_number: int
    last_day_transaction_sum:float
    max_limit_for_day : int

