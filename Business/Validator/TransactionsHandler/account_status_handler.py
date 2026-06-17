from Common.DTO.response import Response
from Business.Validator.base_handler import BaseHandler
from Common.enums.bank_account_status import BackAccountStatus


class AccountStatusHandler(BaseHandler):
    def validate(self, request):
        if request.account_status.value != BackAccountStatus.ACTIVE.value:
            return Response(False,'Can not create transaction for a deactive account',None)
        return super().validate(request)
