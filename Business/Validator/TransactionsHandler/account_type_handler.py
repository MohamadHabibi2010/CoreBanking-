from Business.Validator.base_handler import BaseHandler
from Common.enums.account_type import AccountType
from Common.enums.transaction_type import TransactionType
from Common.DTO.response import Response


class AccountTypeHandler(BaseHandler):
    def validate(self, request):
        if request.account_type == AccountType.Debit.name and request.transaction_type == TransactionType.Withdraw.value:
            return Response(False,'Invalid transaction type for Account',None)
        return super().validate(request)