from Common.enums.role_enum import Role
from Common.enums.status_enum import Status


class Employee:
    def __init__(self,id_,f_name,l_name,username,email,password,status_id,remember_me,role,date_joined,number):
        self.id = id_
        self.f_name = f_name
        self.l_name = l_name
        self.username = username
        self.password = password
        self.role = Role(role)
        self.status =Status(status_id)
        self.remember_me = remember_me
        self.date_joined = date_joined.split(" ")[0]
        self.email = email
        self.number = number

    @property
    def is_pending(self):
        return self.status ==Status.PENDING

    def full_name(self):
        return f"{self.f_name} {self.l_name}"