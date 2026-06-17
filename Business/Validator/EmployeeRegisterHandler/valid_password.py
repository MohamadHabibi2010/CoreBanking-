from Business.Validator.base_handler import BaseHandler
from Common.DTO.response import Response



class ValidPasswordHandler(BaseHandler):

    def validate(self, request):
        if 8 > len(request.password) > 16:
            return Response(False,'"your password must be at least 8 characters and at most 16 characters"',None)
        return super().validate(request)
