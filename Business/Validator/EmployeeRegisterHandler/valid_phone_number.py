from Business.Validator.base_handler import BaseHandler
from Common.DTO.response import Response



class ValidPhoneNumberHandler(BaseHandler):

    def validate(self, request):
        pattern = r"^09\d{9}$"
        if not request.number.isdigit():
            return Response(False,'A transaction was recently made. please wait one minute and try again',None)
        return super().validate(request)
