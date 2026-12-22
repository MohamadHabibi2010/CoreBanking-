from Common.CustomException.main_exception import ApplicationException


class EmailAlreadyExistsException(ApplicationException):
    """ Raised when entered email already exists while creating new employee """
    def __init__(self,message="Email Already Exists"):
        self.message = message
        super().__init__(message)

class UsernameAlreadyExistsException(ApplicationException):
    """ Raised when entered Username already exists while creating new employee """
    def __init__(self,message="Username Already Exists"):
        self.message = message
        super().__init__(message)

class EmptyFieldsException(ApplicationException):
    """ Raised when there are empty fields entered while creating new employee """
    def __init__(self,message="Please fill in all the fields carefully"):
        self.message = message
        super().__init__(message)

class FullNameLengthException(ApplicationException):
    """ Raised when entered full name length is not between 6 and 30 characters """
    def __init__(self,message="Full Name must contain at least 6 letters and at max 30 letters"):
        self.message = message
        super().__init__(message)

class InvalidFullNameException(ApplicationException):
    """ Raised when entered full name is not fully string"""
    def __init__(self,message="Full Name must contain only letters"):
        self.message = message
        super().__init__(message)

class InvalidUsernameException(ApplicationException):
    """ Raised when entered username does not have below's terms """
    def __init__(self,message="Your username must be at least 3 characters and at most 16 characters and contain letters and digits"):
        self.message = message
        super().__init__(message)

class InvalidPhoneNumberException(ApplicationException):
    """ Raised when entered phone number is not valid"""
    def __init__(self,message="Invalid PhoneNumber. example :0912 *** ****"):
        self.message = message
        super().__init__(message)

class InvalidEmailAddressException(ApplicationException):
    """ Raised when entered email address is not valid"""
    def __init__(self,message):
        self.message = message
        super().__init__(message)