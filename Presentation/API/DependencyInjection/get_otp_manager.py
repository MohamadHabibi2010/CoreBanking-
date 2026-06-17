from Data.SQLServerRepository.employee_repository import EmployeeRepository
from Business.otp_manager import OtpManager
from dotenv import load_dotenv
import os
load_dotenv()

def get_otp_manager():
    sql_server = os.getenv("SQL_SERVER_DATABASE_SEVER")
    sql_server_name = os.getenv("SQL_SEVER_DATABASE_NAME")
    employee_repository = EmployeeRepository(sql_server_name,sql_server)
    otp_manager = OtpManager(employee_repository)
    return otp_manager