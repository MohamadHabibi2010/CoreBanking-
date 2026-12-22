from dataclasses import dataclass

@dataclass
class CreateRegisterRequest:
    full_name: str
    username: str
    email: str

