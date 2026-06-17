from Common.DTO.response import Response
from Business.Validator.base_handler import BaseHandler


class AccountTransactionAmountHandler(BaseHandler):
    def validate(self, request):
        if not request.amount > 0 :
            return Response(False,'Amount must be greater than 0',None)
        return super().validate(request)

