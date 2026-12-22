from Common.DTO.response import Response
from Common.Utilities.hash_password import PasswordHasher
from Common.CustomException.login_exceptions import InvalidUsernamePassword , InvalidCaptcha,AccountStatusPending,AccountStatusDeactivate
from Common.enums.employee_status import Status



class LoginBusiness:
    def __init__(self,employee_repository):
        self.employee_repository = employee_repository

    def validate_login(self,username,password,captcha_entry,captcha_value):
        # if not str(captcha_value) == str(captcha_entry):
        #     raise InvalidCaptcha()

        employee = self.employee_repository.get_employee_by_username(username)

        if not employee or not PasswordHasher.verify_password(password,employee.password):
            raise InvalidUsernamePassword()

        match employee.account_status:
            case Status.Pending :
                raise AccountStatusPending()

            case Status.Inactive:
                raise AccountStatusDeactivate()

        return Response(True,"",employee)