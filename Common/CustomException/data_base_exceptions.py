from Common.CustomException.main_exception import ApplicationException


class DataBaseOperationFailedException(ApplicationException):
    """ Raised when commited rows are not updated as expected"""
    def __init__(self,message="Update Failed! Please try again "):
        super().__init__(message)