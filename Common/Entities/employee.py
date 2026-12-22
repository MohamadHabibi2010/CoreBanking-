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


    @classmethod
    def full_name(cls):
        return f"{cls.f_name} {cls.l_name}"

    @classmethod
    def set_values(cls,row):
        cls.employee_id = row[0]
        cls.f_name = row[1]
        cls.l_name = row[2]
        cls.username = row[3]
        cls.email = row[4]
        cls.password = row[5]
        cls.account_status = Status(row[6])
        cls.role = EmployeeRole(row[7])
        cls.date_joined = str(row[8]).split(".")[0]
        cls.gender = row[9]
        cls.is_first_login = row[10]
        return cls