from dataclasses import dataclass

@dataclass
class EmployeeDTO:
    first_name: str
    last_name: str
    email: str
    username: str
    password: str
    confirm_password: str
    number: str
