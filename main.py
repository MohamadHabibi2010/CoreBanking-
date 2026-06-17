from Presentation.viewmanager import ViewManager
from Presentation.window import MainWindow

from Business.login_business import LoginBusiness
from Business.register_business import RegisterLogic
from Business.edit_business import EditBusiness
from Business.account_business import AccountBusiness
from Business.transaction_business import TransactionBusiness
from Business.employee_business import EmployeeBusiness


from Data.SQLServerRepository.employee_repository import EmployeeRepository
from Data.SQLServerRepository.customer_repository import CustomerDatabaseAccess
from Data.SQLServerRepository.account_repository import AccountDatabaseAccess
from Data.SQLServerRepository.transaction_repository import TransactionRepository

from dotenv import load_dotenv
import os
from  Business.otp_manager import OtpManager

from Business.Validator.common_validator_create_edit_account import CommonValidatorCreateEditAccount
from Business.Validator.common_register_edit_validation import CommonRegisterEditValidation


load_dotenv()

window = MainWindow("Core Banking")

SQL_server= os.getenv("SQL_SERVER_DATABASE_SEVER")
SQL_server_name= os.getenv("SQL_SEVER_DATABASE_NAME")
email_address = os.getenv("EMAIL_ADDRESS")
email_password = os.getenv("EMAIL_PASSWORD")

employee_repository = EmployeeRepository(SQL_server_name,SQL_server)
account_repository = AccountDatabaseAccess(SQL_server_name,SQL_server)
transaction_repository  = TransactionRepository(SQL_server_name,SQL_server)
customer_repository = CustomerDatabaseAccess(SQL_server_name,SQL_server)

common_validator_edit_register =  CommonRegisterEditValidation()
common_validator_edit_create_account = CommonValidatorCreateEditAccount()

otp_manager = OtpManager(employee_repository)

login_business = LoginBusiness(employee_repository)
employee_business = EmployeeBusiness(employee_repository)
transaction_business = TransactionBusiness(transaction_repository,account_repository)
account_business = AccountBusiness(account_repository,customer_repository,transaction_business,otp_manager,common_validator_edit_create_account)
register_business = RegisterLogic(employee_repository,otp_manager, common_validator_edit_register)
edit_business = EditBusiness(employee_repository,otp_manager,common_validator_edit_register)


manager =ViewManager(window,register_business,login_business,transaction_business,account_business,edit_business,employee_business)
manager.login_frame()
window.show()
