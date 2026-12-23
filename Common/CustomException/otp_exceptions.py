from Common.CustomException.main_exception import ApplicationException


class OtpTimeOutException(ApplicationException):
    """ Raised when OTP Faces Timed Out"""
    def __init__(self, message="Notification Timed Out! Check your internet connection and try again."):
        self.message = message
        super().__init__(message)


class OtpInvalidRecipientException(ApplicationException):
    """ Raised when OTP Recipient is invalid OR rejects Connecting"""
    def __init__(self, message="Invalid Recipient!"):
        self.message = message
        super().__init__(message)

class OtpEmailConnectionException(ApplicationException):
    """ Raised when OTP Email Connection Fails"""
    def __init__(self, message):
        self.message = message
        super().__init__(message)