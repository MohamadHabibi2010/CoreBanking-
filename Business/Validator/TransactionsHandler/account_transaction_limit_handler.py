from Common.DTO.response import Response
from Business.Validator.base_handler import BaseHandler


class AccountTransactionLimitHandler(BaseHandler):
    def validate(self, request):
        if float(request.last_day_transaction_sum) + float(request.amount) > float(request.max_limit_for_day):
            return Response(False,'Daily limit of 10,000 reached. please try again tomorrow',None)
        return super().validate(request)
