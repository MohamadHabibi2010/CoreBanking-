from Common.CustomException.data_base_exceptions import DataBaseOperationFailedException
from Common.DTO.SearchFilter.employee_search_filter import EmployeeSearchFilter
from Common.Entities.employee import Employee
from Data.SQLServerRepository.main_repositpry import MainRepository
from Common.Decorator.log_decorator import log_decorator


class EmployeeRepository(MainRepository):

    def user_name_exists(self, username):
        def operation(cursor):
            query = "SELECT COUNT(*) FROM Employee WHERE username = ?"
            cursor.execute(query, (username,))
            return cursor.fetchone()[0] > 0

        return self.execute(operation)


    def email_exists(self, email):
        def operation(cursor):
            cursor.execute("SELECT COUNT(*) FROM Employee WHERE Email = ?", (email,))
            return cursor.fetchone()[0] > 0

        return self.execute(operation)

    def number_exists(self, number):
        def operation(cursor):
            cursor.execute("SELECT COUNT(*) FROM Employee WHERE PhoneNumber = ?", (number,))
            return cursor.fetchone()[0] > 0

        return self.execute(operation)

    def insert(self, f_name, l_name, username,email, password, role_id, status_id,gender):
        def operation(cursor):
            query = """INSERT INTO dbo.Employee (
                                            FirstName,
                                            LastName,
                                            UserName,
                                            [Password],
                                            Email,
                                            RoleID,
                                            StatusID,
                                            Gender
                                ) Values(?,?,?,?,?,?,?,?) """

            cursor.execute(query,(f_name, l_name, username,password,email, role_id, status_id,gender))
            cursor.connection.commit()

        return self.execute(operation)


    def get_employee_by_username(self,username) -> Employee | None:
        def operation(cursor):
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

            cursor.execute(query,(username,))

            row = cursor.fetchone()
            if row:
                employee = Employee.set_values(row)
                return employee
            return None

        return self.execute(operation)


    def get_employee_list(self,search_filter:EmployeeSearchFilter) -> list[Employee] | None:
        def operation(cursor):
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
            cursor.execute(query,params)

            data = cursor.fetchall()
            for row in data:
                employee_list.append(Employee.set_values(row))
            return employee_list

        return self.execute(operation)

    @log_decorator
    def update(self,f_name,l_name,username,email,role_id,status_id,user_id) -> Employee:
        print("REPOSITPRY")
        def operation(cursor):
            query = '''UPDATE dbo.Employee
                              SET 
                              FirstName = ?,
                              LastName = ?,
                              UserName = ?,
                              Email = ?,
                              RoleID = ?,
                              StatusID = ?
                              WHERE ID = ?
                              '''
            cursor.execute(query,(f_name,l_name,username,email,role_id,status_id,user_id))
            cursor.connection.commit()
            return  self.get_employee_by_username(username)

        return self.execute(operation)


    def update_password(self,new_password,login_status,employee_id) -> None:
        def operation(cursor):
            query = '''UPDATE dbo.Employee
                        SET 
                        Password=?,
                        IsFirstLogin=?
                        WHERE ID =? '''
            cursor.execute(query,(new_password,login_status,employee_id))
            cursor.connection.commit()

            if cursor.rowcount != 1:
                raise DataBaseOperationFailedException()

        return self.execute(operation)