import datetime
import hashlib
from Common.enums.role_enum import Role
from Common.enums.status_enum import Status

def hash_password(password)->str:
    return  hashlib.md5(password.encode()).hexdigest()

def default_role():
    return Role.User.value

def default_status():
    #pending
    return Status.PENDING.value

def date():
    return datetime.datetime.date(datetime.datetime.now())


