from abc import ABC,abstractmethod
class ITransactionRepository(ABC):
    @abstractmethod
    def get_transaction_list(self, account_id,term):
        pass
    @abstractmethod
    def create_transaction(self, transaction):
        pass