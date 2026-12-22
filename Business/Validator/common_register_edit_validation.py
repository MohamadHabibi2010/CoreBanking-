from Business.Validator.EmployeeRegisterHandler.valid_username import ValidUserNameHandler
from Business.Validator.EmployeeRegisterHandler.valid_full_name import ValidFullNameHandler
from Business.Validator.EmployeeRegisterHandler.create_register_request import CreateRegisterRequest
from Business.Validator.EmployeeRegisterHandler.valid_email import ValidEmailHandler
from Business.Validator.base_handler import BaseHandler
from Common.CustomException.register_exceptions import EmptyFieldsException



class CommonRegisterEditValidation:
    @classmethod
    def validate(cls,f_name,l_name,username,email):
        full_name = f"{f_name} {l_name}"
        entries = [full_name,username,email]
        request = CreateRegisterRequest(full_name,username,email)
        full_name_handler = ValidFullNameHandler()
        username_handler = ValidUserNameHandler()
        email_handler = ValidEmailHandler()
        base_handler = BaseHandler()

        base_handler.set_next(full_name_handler)
        full_name_handler.set_next(username_handler)
        username_handler.set_next(email_handler)

        if any(e.strip() == "" for e in entries):
            raise EmptyFieldsException()

        result =  full_name_handler.validate(request)
        return result
