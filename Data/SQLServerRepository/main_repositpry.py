import pyodbc


class MainRepository:
    def __init__(self,db_name,server):
        self.server = server
        self.database = db_name


    def connect(self) -> pyodbc.Connection:
        connection_string = (
            "Driver={SQL Server};"
            f"Server={self.server};"
            f"Database={self.database};"
            f"Trusted_Connection=yes;"
        )
        return pyodbc.connect(connection_string)

    def execute(self,operation):
        # try:
            with self.connect() as connection:
                cursor = connection.cursor()
                return operation(cursor)

        # except pyodbc.OperationalError:
        #     raise DataBaseOperationException()
        #
        # except pyodbc.Error:
        #     raise DataBaseUnavailableException
