from dataclasses import dataclass

@dataclass
class CustomerDTO:
    first_name: str
    last_name: str
    email: str
    national_code: str