from Common.CustomException.login_exceptions import InvalidCaptcha, InvalidUsernamePassword
from Common.DTO.SearchFilter.employee_search_filter import EmployeeSearchFilter
from Common.DTO.response import Response
from Business.Validator.common_register_edit_validation import CommonRegisterEditValidation
from Common.Utilities.hash_password import PasswordHasher


class EmployeeBusiness:
    def __init__(self,employee_repository,otp_manager):
        self.employee_repository = employee_repository
        self.otp_manager = otp_manager

    def get_employee_list(self,search_filter:EmployeeSearchFilter):
        employee_list= self.employee_repository.get_employee_list(search_filter)
        return Response(True,"",{"employee_list":employee_list})


    def send_code(self, email):
        self.otp_manager.send_verification_code(email)

    def check_code(self,code,email):
        return self.otp_manager.check_verification_code(code,email)

    def update_user(self,full_name,username,email,role_id,status_id,user_id):
        f_name , l_name = full_name.split(" ") [0] , full_name.split(" ") [1]
        CommonRegisterEditValidation.validate(f_name,l_name,username,email)

        updated_info = self.employee_repository.update(f_name,l_name,username,email,role_id,status_id,user_id)
        return Response(True,"Account Updated Successfully",updated_info)

    def change_password(self,current_password,new_password,confirm_password,username):

        employee = self.employee_repository.get_employee_by_username(username)
        if not employee or not PasswordHasher.verify_password(current_password,employee.password):
            return Response(False,"Invalid current Password",None)

        if new_password != confirm_password:
            return Response(False,"Confirm password doesnt match ",None)

        if not 8 < len(new_password) < 16:
            return Response(False,"Password must be between 8 and 16 characters",None)

        hashed_password = PasswordHasher.hash_password(new_password)
        self.employee_repository.update_password(hashed_password,0,employee.employee_id)
        return Response(True,"Password Updated Successfully",None)

    def reset_password(self,username,true_captcha,user_captcha):
        if true_captcha != user_captcha:
            raise InvalidCaptcha()

        employee = self.employee_repository.get_employee_by_username(username)
        if not employee:
                raise InvalidUsernamePassword()

        password = PasswordHasher.generate_random_password()
        self.otp_manager.send_password_reset_notification(employee.email,password)
        hashed_password = PasswordHasher.hash_password(password)
        self.employee_repository.update_password(hashed_password,1,employee.employee_id)
        return Response(True,"Password Reset Successfully",None)
