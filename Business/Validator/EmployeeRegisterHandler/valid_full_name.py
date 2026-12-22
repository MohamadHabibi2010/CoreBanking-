from Business.Validator.base_handler import BaseHandler
from Common.CustomException.register_exceptions import FullNameLengthException,InvalidFullNameException


class ValidFullNameHandler(BaseHandler):

    def validate(self, request):
        if not all(char.isalpha() or char == " " for char in request.full_name):
            raise InvalidFullNameException()
        if len(request.full_name) < 6 or len(request.full_name) > 30:
            raise FullNameLengthException()
        return super().validate(request)
