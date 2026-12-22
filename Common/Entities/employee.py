from Common.enums.employee_role import EmployeeRole
from Common.enums.employee_status import Status
from dataclasses import dataclass

@dataclass
class Employee:
    employee_id: int
    f_name: str
    l_name: str
    username: str
    email: str
    password: str
    account_status: Status
    role: EmployeeRole
    date_joined: str
    gender: str
    is_first_login: bool


    @property
    def full_name(self):
        return f"{self.f_name} {self.l_name}"

    @classmethod
    def set_values(cls,row):
        return cls(
            row[0],
            row[1],
            row[2],
            row[3],
            row[4],
            row[5],
            Status(row[6]),
            EmployeeRole(row[7]),
            str(row[8]).split(".")[0],
            row[9],
            row[10],
        )