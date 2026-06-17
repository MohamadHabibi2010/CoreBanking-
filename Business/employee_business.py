from Common.DTO.response import Response
from Common.enums.SearchEnums.employee_search_type import EmployeeSearchType
from Common.enums.status_enum import Status

class EmployeeBusiness:
    def __init__(self,employee_repository):
        self.employee_repository = employee_repository

    def get_employee_list(self):
        try:
            employee_list= self.employee_repository.get_employee_list()
            return Response(True,"",employee_list)
        except:
            return Response(False,"Internal error. Couldn't load data",None)


    def accept_register(self,employee_id):
        employee = self.employee_repository.get_employee(EmployeeSearchType.BY_ID,employee_id)
        if employee.status == Status.ACTIVE:
            return Response(False,"Employee is already registered !",None)
        elif employee.status == Status.DEACTIVE:
            return Response(False,"Can not register a deactive account ! ",None)
        else:
            self.employee_repository.update_status(employee_id,str(Status.ACTIVE.value))
            return Response(True,"Operation successful",None)

    def delete_account(self,employee_id):
        employee = self.employee_repository.get_employee(EmployeeSearchType.BY_ID, employee_id)
        if employee.status == Status.DEACTIVE:
            return Response(False, "Employee account is already deactivated !", None)
        else:
            self.employee_repository.update_status(employee_id, str(Status.DEACTIVE.value))
            return Response(True, "Account deleted successfully", None)

    def change_role(self,id_,role):
        employee = self.employee_repository.get_employee(EmployeeSearchType.BY_ID, id_)
        if employee.status == Status.DEACTIVE:
            return Response(False, "Employee account is deactivated !", None)
        if employee.status == Status.PENDING:
            return Response(False, "Employee account is pending ! Accept register first.", None)
        else:
            self.employee_repository.update_role(id_,role)
            return Response(True,"Role updated successfully",None)