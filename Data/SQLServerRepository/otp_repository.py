import pyodbc


class OtpRepository:
    def __init__(self,db_name,db_server):
        self.database = db_name
        self.server = db_server

    def connect(self):
        connection_string = (
            "Driver={SQL Server};"
            f"Server={self.server};"
            f"Database={self.database};"
            "Trusted_Connection=yes;"
        )
        return pyodbc.connect(connection_string)

    def insert_code(self,email,code,date) -> None:
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                    INSERT INTO dbo.UserOTP(
                               Code,
                               DateSent,
                               Email)
                         VALUES(?,?,?)''', (code,date,email))
            conn.commit()


    def get_code_by_email(self,email):
        with self.connect() as conn:
            c = conn.cursor()
            c.execute('''
                      SELECT TOP 1 
                      Code,DateSent
                      FROM [dbo].[UserOTP]
                      Where Email = ? 
                      order by DateSent DESC 
                    ''', (email,))
            row = c.fetchone()
            if row:
                return row[0],row[1]
            else:
                return None,None
