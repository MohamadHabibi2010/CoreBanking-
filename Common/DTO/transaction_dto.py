from pydantic import BaseModel
from typing import Optional


class TransactionDTO(BaseModel):
    amount : float
    transaction_type : int
    account_number : str
    account_id : int
    transaction_insert_date : Optional[str] = None
    destination_account_number : Optional[int] = None
