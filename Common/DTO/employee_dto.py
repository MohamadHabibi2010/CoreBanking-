from dataclasses import dataclass

@dataclass
class EmployeeDTO:
    first_name: str
    last_name: str
    email: str
    username: str
    gender: str
    role_id: int
    password: str | None = None
