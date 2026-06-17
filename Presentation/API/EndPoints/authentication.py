from fastapi import APIRouter ,Depends
from Data.SQLServerRepository.customer_repository import CustomerDatabaseAccess
from Presentation.API.DependencyInjection.get_customer_repository import get_customer_repository
from Common.enums.SearchEnums.account_search_type import AccountSearchType
from Common.enums.SearchEnums.customer_search_type import CustomerSearchEnum
from Presentation.API.DependencyInjection.get_account_business import get_account_business
from Business.account_business import AccountBusiness

auth_router = APIRouter()

@auth_router.get("/get_account")
def get_account_by_email(email,account_business:AccountBusiness = Depends(get_account_business)):
    customer = account_business.get_customer(CustomerSearchEnum.BY_EMAIL,email)
    full_name  =[customer.first_name,customer.last_name]
    account = account_business.get_account(AccountSearchType.BY_OWNER_FULLNAME,full_name)
    return account

@auth_router.get("/email_exists")
def email_exists(email,customer_repository :CustomerDatabaseAccess = Depends(get_customer_repository)):
    if customer_repository.email_exists(email):
        return True
    return False
