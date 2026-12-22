from Business.Validator.base_handler import BaseHandler
from Common.CustomException.register_exceptions import InvalidUsernameException


class ValidUserNameHandler(BaseHandler):

    def validate(self, request):
        has_letter = any(char.isalpha() for char in request.username)
        has_digits = any(char.isdigit() for char in request.username)
        length_ok = 5 <= len(request.username) <= 15
        if has_digits and has_letter and length_ok:
            return super().validate(request)

        raise InvalidUsernameException()