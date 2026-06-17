from abc import ABC,abstractmethod

from Common.Entities.account import Account


class IAccountRepository(ABC):
    @abstractmethod
    def get_account_list(self,term,page_size,page_num):
        pass
    def get_account_by_id(self,account_id):
        pass
    @abstractmethod
    def create_account(self,account_number,account_owner_id,account_type):
        pass
    @abstractmethod
    def delete_account(self,account_id):
        pass
    @abstractmethod
    def update_account(self,account_id,account_number,account_type):
        pass