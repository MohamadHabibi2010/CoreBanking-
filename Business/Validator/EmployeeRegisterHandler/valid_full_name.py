from Business.Validator.base_handler import BaseHandler
from Common.DTO.response import Response



class ValidFullNameHandler(BaseHandler):

    def validate(self, request):
        if not all(char.isalpha() or char == " " for char in request.full_name):
            return Response(False,'Full Name must contain only letters',None)
        return super().validate(request)
