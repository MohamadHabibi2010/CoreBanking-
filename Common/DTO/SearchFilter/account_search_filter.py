from dataclasses import dataclass

@dataclass
class AccountSearchFilter:
    owner_fullname: str | None = None
    account_number: int |None = None
    account_type_id : int | None = None
    account_status : int | None = None
