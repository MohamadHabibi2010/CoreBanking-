from Common.DTO.response import Response
import string
import secrets
from Common.Utilities.hash_password import PasswordHasher
from Common.CustomException.login_exceptions import InvalidCaptcha
from Common.CustomException.register_exceptions import EmailAlreadyExistsException,UsernameAlreadyExistsException
from Common.enums.employee_status import Status


class RegisterBusiness:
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
        if str(captcha_value) !=  str(captcha):
            raise InvalidCaptcha()

        self.common_validator.validate(employee.first_name,employee.last_name,
                                        employee.username,employee.email)

        if self.employee_repository.user_name_exists(employee.username):
            raise UsernameAlreadyExistsException()

        if self.employee_repository.email_exists(employee.email):
            raise EmailAlreadyExistsException()

        else:
            password = self._generate_random_password()
            employee.password = PasswordHasher.hash_password(password)
            self.otp_manager.send_password_to_email(employee.email,password)
            self.insert_to_db(employee.first_name,employee.last_name,
                              employee.username,employee.email,
                              employee.password,employee.role_id,
                              Status.Pending.value,employee.gender)

            return Response(True, "Account Created Successfully!",employee)


    def insert_to_db(self,f_name,l_name,username,email,password,role_id,status_id,gender):
        self.employee_repository.insert(f_name, l_name, username,email, password, role_id, status_id,gender)
        return Response(True, "Account Created. Wait for approval from admin", None)

    @staticmethod
    def _generate_random_password(length=10):
        chars = string.ascii_letters + string.digits + "_"
        password = ''.join(secrets.choice(chars) for c in range(length))
        return password
