from Common.enums.account_type import AccountType
from Common.enums.bank_account_status import BackAccountStatus

class Account:
    def __init__(self,id_,account_number,account_type_id,opening_date,balance,is_active,owner_fname,owner_lname):
        self.id = id_
        self.account_number = account_number
        self.account_type = AccountType(account_type_id )
        self.opening_date = str(opening_date).split(' ')[0]
        self.balance = balance
        self.is_active = BackAccountStatus(is_active)
        self.owner = f"{owner_fname} {owner_lname}"
