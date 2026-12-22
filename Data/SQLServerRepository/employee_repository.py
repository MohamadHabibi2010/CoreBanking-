import pyodbc
from Common.DTO.SearchFilter.employee_search_filter import EmployeeSearchFilter
from Common.Entities.employee import Employee


class EmployeeRepository:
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

    def insert(self, f_name, l_name, username,email, password, role_id, status_id,gender):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute('''INSERT INTO dbo.Employee (
                                            FirstName,
                                            LastName,
                                            UserName,
                                            [Password],
                                            Email,
                                            RoleID,
                                            StatusID,
                                            Gender
                                ) Values(?,?,?,?,?,?,?,?) ''',
            (f_name, l_name, username,password,email, role_id, status_id,gender))
            connection.commit()

    def get_employee_by_username(self,username) -> Employee | None:
        query = '''Select 
                    e.ID,
                    e.FirstName,
                    e.LastName,
                    e.UserName,
                    e.Email,
                    e.[Password],
                    e.StatusID,
                    e.RoleID,
                    e.DateJoined,
                    e.Gender,
                    IsFirstLogin
                
                    From dbo.Employee AS e
                    WHERE e.UserName = ?'''

        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute(query,(username,))

            row = cursor.fetchone()
            if row:
                employee = Employee.set_values(row)
                return employee
            return None


    def get_employee_list(self,search_filter:EmployeeSearchFilter) -> list[Employee] | None:
        employee_list = []
        query = ('''                
                Select 
                    e.ID,
                    e.FirstName,
                    e.LastName,
                    e.UserName,
                    e.Email,
                    e.[Password],
                    e.StatusID,
                    e.RoleID,
                    e.DateJoined,
                    e.Gender,
                    IsFirstLogin
                
                    From dbo.Employee AS e
                    WHERE 1=1
                    ''')

        params = []

        if search_filter.employee_id:
            query += " AND e.ID = ?"
            params.append(search_filter.employee_id)

        if search_filter.username:
            query += " AND e.UserName = ?"
            params.append(search_filter.username)

        if search_filter.role_id:
            query += " AND e.RoleID=?"
            params.append(search_filter.role_id)

        if search_filter.account_status_id:
            query += " AND e.StatusID=?"
            params.append(search_filter.account_status_id)

        query += ' ORDER BY e.ID DESC'

        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute(query,params)

            data = cursor.fetchall()
            for row in data:
                employee_list.append(Employee.set_values(row))
        return employee_list



    def update(self,f_name,l_name,username,email,role_id,status_id,user_id) -> Employee:
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''UPDATE dbo.Employee
                              SET 
                              FirstName = ?,
                              LastName = ?,
                              UserName = ?,
                              Email = ?,
                              RoleID = ?,
                              StatusID = ?
                              WHERE ID = ?
                              ''',(f_name,l_name,username,email,role_id,status_id,user_id))
            conn.commit()


        return  self.get_employee_by_username(username)
