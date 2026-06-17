import os
from dotenv import load_dotenv
from Data.SQLServerRepository.customer_repository import CustomerDatabaseAccess
load_dotenv()


def get_customer_repository():
    sql_server = os.getenv("SQL_SERVER_DATABASE_SEVER")
    sql_server_name = os.getenv("SQL_SEVER_DATABASE_NAME")
    customer_repository = CustomerDatabaseAccess(sql_server_name,sql_server)
    return customer_repository