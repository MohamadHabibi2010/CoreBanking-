from Business.Validator.base_handler import BaseHandler
from email_validator import validate_email,EmailNotValidError
from Common.DTO.response import Response
from Common.CustomException.register_exceptions import InvalidEmailAddressException

class ValidEmailHandler(BaseHandler):
    def validate(self,request):
        try:
            email = validate_email(request.email,check_deliverability=False)
        except EmailNotValidError as e:
            raise InvalidEmailAddressException(message=str(e))

        else:
            return super().validate(request)