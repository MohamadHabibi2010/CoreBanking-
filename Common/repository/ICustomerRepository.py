from abc import ABC,abstractmethod
from Common.enums.SearchEnums.customer_search_type import CustomerSearchEnum

class ICustomerRepository(ABC):

    @abstractmethod
    def insert(self,f_name,l_name,email,national_code):
        pass
    @abstractmethod
    def get_customer(self,search_type:CustomerSearchEnum,search_value):
        pass