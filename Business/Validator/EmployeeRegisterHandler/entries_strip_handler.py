from Business.Validator.base_handler import BaseHandler
from Common.DTO.response import Response


class EntriesStripHandler(BaseHandler):

    def validate(self, request):
        if any(entry.strip() == "" for entry in request.entries):
            return Response(False,'Please fill in all the fields carefully',None)
        return super().validate(request)
