from Business.Validator.EmployeeRegisterHandler.valid_password import ValidPasswordHandler
from Business.Validator.EmployeeRegisterHandler.valid_username import ValidUserNameHandler
from Business.Validator.EmployeeRegisterHandler.valid_full_name import ValidFullNameHandler
from Business.Validator.EmployeeRegisterHandler.entries_strip_handler import EntriesStripHandler
from Business.Validator.EmployeeRegisterHandler.valid_phone_number import ValidPhoneNumberHandler
from Business.Validator.EmployeeRegisterHandler.create_register_request import CreateRegisterRequest
from Business.Validator.EmployeeRegisterHandler.passes_match import PassesMatchHandler
from Business.Validator.EmployeeRegisterHandler.valid_email import ValidEmailHandler
from Business.Validator.base_handler import BaseHandler


class CommonRegisterEditValidation:

    def validate(self,f_name,l_name,username,email,number,password,confirm_pass):

        full_name = f"{f_name} {l_name}"
        entries = [full_name,username,email,number,password,confirm_pass]
        request = CreateRegisterRequest(full_name,username,password,confirm_pass,number,email,entries)
        strip_handler = EntriesStripHandler()
        full_name_handler = ValidFullNameHandler()
        pass_match_handler = PassesMatchHandler()
        username_handler = ValidUserNameHandler()
        password_handler = ValidPasswordHandler()
        number_handler = ValidPhoneNumberHandler()
        email_handler = ValidEmailHandler()
        base_handler = BaseHandler()

        base_handler.set_next(strip_handler)
        strip_handler.set_next(full_name_handler)
        full_name_handler.set_next(username_handler)
        username_handler.set_next(password_handler)
        password_handler.set_next(pass_match_handler)
        pass_match_handler.set_next(number_handler)
        number_handler.set_next(email_handler)

        result =  strip_handler.validate(request)
        return result
