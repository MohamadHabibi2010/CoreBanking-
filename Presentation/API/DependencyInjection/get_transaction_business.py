from Data.SQLServerRepository.account_repository import AccountDatabaseAccess
from Data.SQLServerRepository.transaction_repository import TransactionRepository
from Business.transaction_business import TransactionBusiness
from dotenv import load_dotenv
import os
load_dotenv()

def get_transaction_business():
    sql_server = os.getenv("SQL_SERVER_DATABASE_SEVER")
    sql_server_name = os.getenv("SQL_SEVER_DATABASE_NAME")

    transaction_repository = TransactionRepository(sql_server_name, sql_server)
    account_repository = AccountDatabaseAccess(sql_server_name,sql_server)
    transaction_business = TransactionBusiness(transaction_repository, account_repository)

    return transaction_business