from Common.DTO.response import Response
from Common.repository.IHandler import IHandler

class BaseHandler(IHandler):

    def set_next(self,next_handler):
        self._next_handler = next_handler

    def validate(self,request ):
        if self._next_handler:
            return self._next_handler.validate(request)
        return Response(True,'',None)