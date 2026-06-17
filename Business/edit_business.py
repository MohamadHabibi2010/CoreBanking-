from Common.Utilities.utilities import hash_password
from Common.DTO.response import Response

class EditBusiness:
    def __init__(self,employee_repository,otp_manager,common_validator):

        self.employee_repository = employee_repository
        self.otp_manager = otp_manager
        self.common_validator = common_validator

    def validate(self,f_name,l_name,username,email,password,confirm_password,number,user_id):
        result = self.common_validator.validate(f_name,l_name,username,email,number,password,confirm_password)
        if not result.success:
            return result

        else:
            password = hash_password(password)
            employee = self.employee_repository.update(f_name, l_name, username, email, password, number, user_id)
            return Response(True, "Information edited successfully", employee)
