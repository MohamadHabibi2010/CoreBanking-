from Common.DTO.response import Response
from Common.enums.transaction_type import TransactionType
from Business.Validator.base_handler import BaseHandler

class AccountTransactionBalanceHandler(BaseHandler):
    def validate(self, request):
        if request.transaction_type == TransactionType.Withdraw.value:
            if not request.amount < request.balance:
                return Response(False, 'insufficient balance', None)
        return super().validate(request)
