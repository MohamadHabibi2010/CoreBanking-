import os
import sqlite3
from Common.Entities.employee import Employee


project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(project_root,'CoreBanking.db')

class DatabaseAccess:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def connect(self):
        return sqlite3.connect(self.db_path)


    def get_pass_by_username(self, username):
        with self.connect() as conn:
            cur = conn.cursor()
            cur.execute("SELECT Password FROM dbo.Employee WHERE username = ?", (username,))
            conn.commit()
            return cur.fetchone()[0]

    def user_name_exists(self, username):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("SELECT COUNT(*) FROM dbo.Employee WHERE username = ?", (username,))
            return cur.fetchone()[0] > 0

    def insert(self,f_name,l_name,username,password,check_btn,role,status):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute('''INSERT INTO Employee (
                         FirstName,
                         LastName,
                         UserName,
                         Password,
                         StatusID,
                         RememberMe,
                         Role
                         )
                     VALUES (?,?,?,?,?,?,?);
                        ''',(f_name,l_name,username,password,status,check_btn,role))
            connection.commit()


    def last_username(self):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute('''SELECT UserName FROM Employee where RememberMe = 1''')
            username=  cursor.fetchone()
            if username:
                return username[0]
            return ""

    def get_role_by_user_name(self, user_name):
        with self.connect() as conn:
            c = conn.cursor()
            c.execute("SELECT Role FROM Employee WHERE UserName = ?", (user_name,))
            return c.fetchone()[0]

    def get_status_by_user_name(self, user_name):
        with self.connect() as conn:
            c = conn.cursor()
            c.execute("SELECT StatusID FROM Employee WHERE UserName = ?", (user_name,))
            return str(c.fetchone()[0])

