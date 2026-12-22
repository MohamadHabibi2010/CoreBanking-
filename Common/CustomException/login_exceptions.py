from Common.CustomException.main_exception import ApplicationException


class InvalidCaptcha(ApplicationException):
    """ Raised when the user attempts to login with an invalid captcha """
    def __init__(self, message="Invalid Captcha"):
        self.message = message
        super().__init__(message)

class InvalidUsernamePassword(ApplicationException):
    """ Raised when the user attempts to login with an invalid username password """
    def __init__(self, message="Invalid Username or Password"):
        self.message = message
        super().__init__(message)

class AccountStatusPending(ApplicationException):
    """ Raised when the user attempts to login with a pending account status  """
    def __init__(self, message="Account status pending. Contact Admins!"):
        self.message = message
        super().__init__(message)

class AccountStatusDeactivate(ApplicationException):
    """ Raised when the user attempts to login with a deactivated account status """
    def __init__(self, message="Account status deactivated. Contact Admins!"):
        self.message = message
        super().__init__(message)