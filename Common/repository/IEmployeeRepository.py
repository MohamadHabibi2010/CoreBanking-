from abc import ABC , abstractmethod


class IEmployeeRepository(ABC):
    @abstractmethod
    def insert(self,  f_name, l_name, username,email, password, role, status,date_joined,number):
        pass
    @abstractmethod
    def update(self,f_name,l_name,username,email,password,number,user_id):
        pass