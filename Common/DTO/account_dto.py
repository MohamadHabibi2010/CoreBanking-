from dataclasses import dataclass

@dataclass
class AccountDTO:
    account_number: str
    account_type: int
    account_initial_balance: float