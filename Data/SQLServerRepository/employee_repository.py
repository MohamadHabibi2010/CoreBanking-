import pyodbc
from Common.repository.IEmployeeRepository import IEmployeeRepository
from Common.Entities.employee import Employee
from Common.enums.SearchEnums.employee_search_type import EmployeeSearchType


class EmployeeRepository(IEmployeeRepository):
    def __init__(self,db_name,sever):
        self.server = sever
        self.database = db_name

    def connect(self):
        connection_string = (
            "Driver={SQL Server};"
            f"Server={self.server};"
            f"Database={self.database};"
            f"Trusted_Connection=yes;"
        )
        return pyodbc.connect(connection_string)

    def get_pass_by_username(self, username):
        with self.connect() as conn:
            cur = conn.cursor()
            cur.execute("SELECT Password FROM Employee WHERE username = ?", (username,))
            return cur.fetchone()[0]

    def user_name_exists(self, username):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("SELECT COUNT(*) FROM Employee WHERE username = ?", (username,))
            return cur.fetchone()[0] > 0

    def email_exists(self, email):
        with self.connect() as con:
            cur = con.cursor()
            cur.execute("SELECT COUNT(*) FROM Employee WHERE Email = ?", (email,))
            return cur.fetchone()[0] > 0

    def number_exists(self, number):
        with self.connect() as con:
            cur = con.cursor()
            cur .execute("SELECT COUNT(*) FROM Employee WHERE PhoneNumber = ?", (number,))
            return cur.fetchone()[0] > 0

    def update_remember_me(self, username, check_btn):
        with self.connect() as conn:
            if check_btn == 1:
                cur = conn.cursor()
                cur.execute('''UPDATE Employee SET RememberMe = 0''')
                conn.commit()

                cur.execute('''UPDATE Employee SET RememberMe = 1 WHERE username = ?''', (username,))
                conn.commit()
    def update_status(self,account_id,status):
        with self.connect() as conn:
            cur = conn.cursor()
            cur.execute("""
            Update Employee set StatusID = ? where ID = ?""",(status,account_id))
            conn.commit()

    def insert(self, f_name, l_name, username,email, password, role, status,date_joined,number):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute('''INSERT INTO Employee (
                         FirstName,
                         LastName,
                         UserName,
                         Password,
                         Email,
                         Role,
                         StatusID,
                         DateJoined,
                         PhoneNumber 
                         )
                     VALUES (?,?,?,?,?,?,?,?,?);
                        ''', (f_name, l_name, username,password,email, role, status,str(date_joined),number))
            connection.commit()

    def get_employee(self,search_type,search_value=None):
        if search_type == EmployeeSearchType.BY_USER_PASS:
                query = ('''SELECT ID, FirstName,LastName,UserName,Email,Password,StatusID,RememberMe,Role,DateJoined,PhoneNumber
                    FROM Employee WHERE UserName = ? AND Password = ?''')
                params = (search_value[0], search_value[1])
        elif search_type == EmployeeSearchType.BY_ID:
            query =("""SELECT ID, FirstName,LastName,UserName,Email,Password,StatusID,RememberMe,Role,DateJoined,PhoneNumber
                    FROM Employee WHERE ID =?""")
            params = (search_value,)

        else:
            raise

        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, params)

            row = cursor.fetchone()
            if row:
                employee = Employee(*row)
                return employee
            return None

    def get_employee_list(self):
        employee_list = []
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT ID, FirstName,LastName,
                UserName,Email,Password,StatusID,
                RememberMe,Role,DateJoined,PhoneNumber
                FROM Employee ''')
            data = cursor.fetchall()
            for row in data:
                account = Employee(*row)
                employee_list.append(account)
        return employee_list

    def last_username(self):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute('''SELECT UserName FROM Employee where RememberMe = 1''')
            username = cursor.fetchone()
            if username:
                return username[0]
            return ""

    def insert_code(self,email,code,date):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                    INSERT INTO Code(
                               Code,
                               DateSent,
                               Email)
                         VALUES(?,?,?)''', (code,date,email))
            conn.commit()


    def get_code_by_email(self,email):
        with self.connect() as conn:
            c = conn.cursor()
            c.execute('''
                    SELECT TOP 1 Code,DateSent
                      FROM [dbo].[Code]
                      Where Email = ? 
                      order by DateSent DESC
                    ''', (email,))
            row = c.fetchone()
            if row:
                return row[0],row[1]
            else:
                return None,None

    def update(self,f_name,l_name,username,email,password,number,user_id):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''UPDATE Employee
                              SET 
                              FirstName = ? ,
                              LastName = ? ,
                              UserName = ? ,
                              Password = ?,
                              Email = ?,
                              PhoneNumber = ?
                              WHERE ID = ?
                              ''',(f_name,l_name,username,password,email,number,user_id))
            conn.commit()
        return self.get_employee(EmployeeSearchType.BY_USER_PASS,[username, password])

    def update_role(self,employee_id,new_role):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''UPDATE Employee
            SET Role = ? WHERE ID = ?''', (new_role, employee_id))
            conn.commit()
