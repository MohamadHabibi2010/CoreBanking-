from Business.transaction_business import TransactionBusiness
from Data.SQLServerRepository.account_repository import AccountDatabaseAccess
from Data.SQLServerRepository.transaction_repository import TransactionRepository
from Business.account_business import AccountBusiness
from Presentation.API.DependencyInjection.get_otp_manager import get_otp_manager
from Business.Validator.common_validator_create_edit_account import CommonValidatorCreateEditAccount
from Data.SQLServerRepository.account_repository import AccountDatabaseAccess
from Data.SQLServerRepository.customer_repository import CustomerDatabaseAccess
from dotenv import load_dotenv
import os
load_dotenv()

def get_account_business():
    sql_server = os.getenv("SQL_SERVER_DATABASE_SEVER")
    sql_server_name = os.getenv("SQL_SEVER_DATABASE_NAME")
    common_validator = CommonValidatorCreateEditAccount()
    otp_manager = get_otp_manager()
    customer_repository = CustomerDatabaseAccess(sql_server_name,sql_server,)
    transaction_repository = TransactionRepository(sql_server_name, sql_server)
    account_repository = AccountDatabaseAccess(sql_server_name, sql_server)
    transaction_business = TransactionBusiness(transaction_repository, account_repository)

    account_business = AccountBusiness(account_repository,customer_repository,transaction_business,otp_manager,common_validator)
    return account_business