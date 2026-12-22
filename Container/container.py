from Business.login_business import LoginBusiness
from Business.register_business import RegisterBusiness
from Business.account_business import AccountBusiness
from Business.transaction_business import TransactionBusiness
from Business.employee_business import EmployeeBusiness
from Data.SQLServerRepository.employee_repository import EmployeeRepository
from Data.SQLServerRepository.customer_repository import CustomerDatabaseAccess
from Data.SQLServerRepository.account_repository import AccountDatabaseAccess
from Data.SQLServerRepository.otp_repository import OtpRepository
from Data.SQLServerRepository.transaction_repository import TransactionRepository
from  Business.otp_manager import OtpManager
from Business.Validator.common_validator_create_edit_account import CommonValidatorCreateEditAccount
from Business.Validator.common_register_edit_validation import CommonRegisterEditValidation
import os
from dotenv import load_dotenv

load_dotenv()

class Container:
    def __init__(self):
        sql_server = os.getenv("SQL_SERVER_DATABASE_SERVER")
        sql_server_name = os.getenv("SQL_SERVER_DATABASE_NAME")
        email_address = os.getenv("EMAIL_ADDRESS")
        email_password = os.getenv("EMAIL_PASSWORD")

        employee_repository = EmployeeRepository(sql_server_name, sql_server)
        account_repository = AccountDatabaseAccess(sql_server_name, sql_server)
        transaction_repository = TransactionRepository(sql_server_name, sql_server)
        customer_repository = CustomerDatabaseAccess(sql_server_name, sql_server)
        otp_repository = OtpRepository(sql_server_name, sql_server)

        common_validator_edit_register = CommonRegisterEditValidation()
        common_validator_edit_create_account = CommonValidatorCreateEditAccount()
        otp_manager = OtpManager(otp_repository,email_address,email_password)

        self.login_business = LoginBusiness(employee_repository)
        self.employee_business = EmployeeBusiness(employee_repository,otp_manager)
        self.transaction_business = TransactionBusiness(transaction_repository, account_repository)

        self.account_business = AccountBusiness(account_repository, customer_repository,
                                            self.transaction_business, otp_manager,
                                           common_validator_edit_create_account)

        self.register_business = RegisterBusiness(employee_repository, otp_manager,
                                               common_validator_edit_register)

        current_user = None