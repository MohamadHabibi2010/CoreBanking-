from fastapi import APIRouter ,Depends
from Common.DTO.transaction_dto import TransactionDTO
from Presentation.API.DependencyInjection.get_transaction_business import get_transaction_business
from Business.transaction_business import TransactionBusiness

transaction_router = APIRouter()

@transaction_router.get("/transactions_list")
def get_transaction_list(account_id,transaction_business : TransactionBusiness = Depends(get_transaction_business)):
    result = transaction_business.get_transaction_list(account_id,None)
    transaction_list =result.data["transaction_list"]
    return transaction_list


@transaction_router.post("/create_transactions")
def create_transaction(transaction : TransactionDTO,transaction_business :TransactionBusiness = Depends(get_transaction_business)):
    return transaction_business.add_transaction(transaction)

