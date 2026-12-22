from Common.DTO.SearchFilter.employee_search_filter import EmployeeSearchFilter
from Common.DTO.response import Response
from Common.enums.SearchEnums.employee_search_type import EmployeeSearchType
from Common.enums.employee_status import Status
from Business.Validator.common_register_edit_validation import CommonRegisterEditValidation

class EmployeeBusiness:
    def __init__(self,employee_repository,otp_manager):
        self.employee_repository = employee_repository
        self.otp_manager = otp_manager

    def get_employee_list(self,search_filter:EmployeeSearchFilter):
        employee_list= self.employee_repository.get_employee_list(search_filter)
        return Response(True,"",{"employee_list":employee_list})


    def send_code(self, email):
        self.otp_manager.send_code_to_email(email)

    def check_code(self,code,email):
        return self.otp_manager.check_code_match(code,email)

    def update_user(self,full_name,username,email,role_id,status_id,user_id):
        f_name , l_name = full_name.split(" ") [0] , full_name.split(" ") [1]
        CommonRegisterEditValidation.validate(f_name,l_name,username,email)

        updated_info = self.employee_repository.update(f_name,l_name,username,email,role_id,status_id,user_id)
        return Response(True,"Account Updated Successfully",updated_info)