from dataclasses import dataclass

@dataclass
class EmployeeSearchFilter:
    employee_id: int | None = None
    username: str | None = None
    role_id : int |None = None
    account_status_id : int | None = None