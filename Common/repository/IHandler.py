from abc import ABC, abstractmethod
from typing import Optional


class IHandler(ABC):
    def __init__(self,next_handler:Optional["IHandler"]=None):
        self._next_handler = next_handler

    @abstractmethod
    def validate(self,request ):
        pass
    @abstractmethod
    def set_next(self,request):
        pass