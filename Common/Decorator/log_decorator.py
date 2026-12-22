import datetime
import pyodbc
from dotenv import load_dotenv
import os

load_dotenv()

SQL_server= os.getenv("SQL_SERVER_DATABASE_SERVER")
SQL_server_name= os.getenv("SQL_SERVER_DATABASE_NAME")

def log_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = datetime.datetime.now()
        result = func(*args, **kwargs)
        end_time = datetime.datetime.now()

        execution_time = end_time - start_time
        print(execution_time)
        insert_in_db(func,execution_time)
        return result

    return wrapper



def insert_in_db(func,execution_time):
    connection_string = (
        "Driver={SQL Server};"
        f"Server={SQL_server};"
        f"Database={SQL_server_name};"
        f"Trusted_Connection=yes;"
        )
    with pyodbc.connect(connection_string) as conn:
        cursor = conn.cursor()
        cursor.execute(""" INSERT INTO MethodsPerformance (
                    FunctionName,
                    ExecutionTime)
                    VALUES(?,?)""",(func.__name__,str(execution_time)))
        conn.commit()
