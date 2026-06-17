from Common.enums.transaction_type import TransactionType

class Transaction:
    def __init__(self,id_,amount,transaction_type_id,transaction_insert_date,destination_account_number):
        self.id = id_
        self.amount = amount
        self.transaction_type = TransactionType(transaction_type_id)
        self.transaction_insert_date = str(transaction_insert_date).split('.')[0]
        self.destination_account_number = destination_account_number