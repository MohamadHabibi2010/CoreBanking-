from Business.Validator.base_handler import BaseHandler
from email_validator import validate_email,EmailNotValidError
from Common.DTO.response import Response


class ValidEmailHandler(BaseHandler):
    def validate(self,request):
        try:
            email = validate_email(request.email,check_deliverability=False)
        except EmailNotValidError as e:
            return Response(False, f"{e}",None)

        else:
            return super().validate(request)