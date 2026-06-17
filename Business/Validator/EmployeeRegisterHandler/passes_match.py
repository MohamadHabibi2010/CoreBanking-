from Business.Validator.base_handler import BaseHandler
from Common.DTO.response import Response



class PassesMatchHandler(BaseHandler):

    def validate(self, request):
        if  not request.password == request.confirm_password:
            return Response(False,"password doesn't match",None)
        return super().validate(request)
