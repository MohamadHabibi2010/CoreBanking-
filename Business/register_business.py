from Common.Utilities.utilities import hash_password,default_role,default_status,date
from Common.DTO.response import Response


class RegisterLogic:
    def __init__(self,db,otp_manager,common_validator):
        self.employee_repository = db
        self.otp_manager = otp_manager
        self.common_validator = common_validator

    def code_match_check(self, user_code, email):
        return self.otp_manager.code_match_check(user_code, email)

    def send_code(self,email):
        self.otp_manager.send_code_to_email(email)
        return Response(True, "Code sent successfully", None)


    def validate_register_values(self,employee,captcha,captcha_value):
        result = self.common_validator.validate(employee.first_name,employee.last_name,
                                        employee.username,employee.email,
                                        employee.number,employee.password,
                                        employee.confirm_password)
        if not result.success:
            return result

        if str(captcha_value) !=  str(captcha):
            return Response(False, "Captcha doesnt match", None)

        if self.employee_repository.user_name_exists(employee.username):
            return Response(False, "username already exists", None)

        if self.employee_repository.email_exists(employee.email):
            return Response(False, "email already exists", None)

        if self.employee_repository.number_exists(employee.number):
            return Response(False, "number already exist", None)

        else:
            return Response(True, "",employee)


    def insert_to_db(self,f_name,l_name,username,email,password,number):

            password = hash_password(password)
            date_joined = date()
            role = default_role()
            status = default_status()
            self.employee_repository.insert(f_name, l_name, username, email, password, role, status,date_joined, number)
            return Response(True, "Account Created. Wait for approval from admin", None)

