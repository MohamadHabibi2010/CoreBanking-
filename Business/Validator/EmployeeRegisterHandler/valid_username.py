from Business.Validator.base_handler import BaseHandler
from Common.DTO.response import Response



class ValidUserNameHandler(BaseHandler):

    def validate(self, request):
        has_letter = any(char.isalpha() for char in request.username)
        has_digits = any(char.isdigit() for char in request.username)
        length_ok = 5 <= len(request.username) <= 15
        if has_digits and has_letter and length_ok:
            return super().validate(request)
        return Response(False,'Your username must be at least 3 characters and at most 16 characters and contain letters and digits',None)
