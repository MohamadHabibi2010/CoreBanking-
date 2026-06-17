from dataclasses import dataclass

@dataclass
class CreateRegisterRequest:
    full_name: str
    username: str
    password : str
    confirm_password : str
    number: str
    email: str
    entries : list

