from Common.Utilities.utilities import hash_password
from Common.DTO.response import Response
from Common.enums.SearchEnums.employee_search_type import EmployeeSearchType

class LoginBusiness:
    def __init__(self,db):
        self.employee_repository = db

    def get_last_login(self):
        user_name = self.employee_repository.last_username()

        return Response(True,"",user_name)
    def login_value_checker(self,username,password,captcha_entry,captcha_value,check_btn):
        entries =[username,password]

        if any(entry.strip() == "" for entry in entries):
            return Response(False,"please fill in all the fields",None)

        login_password =  hash_password(password)

        if not self.employee_repository.user_name_exists(username):
            return  Response(False, "username not found", None)

        real_pass = self.employee_repository.get_pass_by_username(username)
        if real_pass != login_password:
            return  Response(False, "Wrong Password", None)

        # if not str(captcha_value) == str(captcha_entry):
        #     return  Response(False, "Captcha doesnt match", None)

        else:
            employee = self.employee_repository.get_employee(EmployeeSearchType.BY_USER_PASS,[username,login_password])
            if employee and employee.is_pending :
                return  Response(False, "Your account status is pending.you must call the admin", None)

            else:

                self.employee_repository.update_remember_me(username,check_btn)
                return Response(True,"",employee)