from Common.DTO.response import Response
from Common.DTO.transaction_dto import TransactionDTO
from  Common.enums.transaction_type import TransactionType
from Common.enums.bank_account_status import BackAccountStatus
import time

class AccountBusiness:
    def __init__(self,account_repository,customer_repository,transaction_business,otp_manager,common_validator):
        self.account_repository = account_repository
        self.customer_repository = customer_repository
        self.transaction_business = transaction_business
        self.otp_manager = otp_manager
        self.common_validator = common_validator

    def get_account_list(self,term,page_size,page_num):
        try:
            total_count = self.account_repository.get_account_count(term)
            account_list= self.account_repository.get_account_list(term,page_size,page_num)
            return Response(True,"",{
                "account_list" : account_list,
                "total_count" : total_count})
        except:
            return Response(False,"Internal error. Couldn't load data",None)


    def generate_account_number(self):
        bank_code = "101"
        time_part = str(int(time.time() * 10))[-5:]
        base = bank_code + time_part
        check_digit = f"{(int(base) % 97):02d}"

        return f"{base}{check_digit}"

    def code_match_check(self, user_code, email):
        return self.otp_manager.code_match_check(user_code, email)

    def send_code(self,email):
        return self.otp_manager.send_code_to_email(email)

    def delete_account(self,search_type,account_id):
        account = self.account_repository.get_account(search_type,account_id)
        if account.is_active == BackAccountStatus.DEACTIVE.value:
            return Response(False,"Account already deactivated",None)
        self.account_repository.delete_account(account_id)

        return Response(True,"Account deleted successfully",None)



    def validate_customer_info(self,customer):
        entries  =[customer.first_name,customer.last_name,customer.national_code,customer.email]
        full_name = f"{customer.first_name} {customer.last_name}"

        result = self.common_validator.validate_customer(entries,full_name,customer.email,customer.national_code)
        if not result.success:
            return result

        if self.customer_repository.national_code_exists(customer.national_code):
            return Response(False,"National Code already exists",None)

        if self.customer_repository.email_exists(customer.email):
            return Response(False,"Email already exists",None)


        return Response(True," ",customer)

    def validate_edited_account_info(self,account):
        result = self.common_validator.validate_account(account.account_number, account.account_type, account.account_initial_balance)
        if not result.success:
            return result

        return Response(True,"",account)

    def validate_edited_customer_info(self,customer):
        entries  =[customer.first_name,customer.last_name,customer.national_code,customer.email]
        full_name = f"{customer.first_name} {customer.last_name}"
        result = self.common_validator.validate_customer(entries,full_name,customer.email,customer.national_code)
        if not result.success:
            return result
        return Response(True," ",customer)


    def validate_account_info(self,account):

        result = self.common_validator.validate_account(account.account_number, account.account_type, account.account_initial_balance)
        if not result.success:
            return result

        if self.account_repository.account_exists(account.account_number):
            return Response(False,"Account already exists. enter another account number",None)


        return Response(True,"",account)

    def get_customer(self,search_type,full_name):
        return self.customer_repository.get_customer(search_type,full_name)

    def get_account(self,search_type,full_name):
        return self.account_repository.get_account(search_type,full_name)

    def insert_customer(self,f_name,l_name,national_code,email):
        customer = self.customer_repository.insert(f_name, l_name, email, national_code)
        return Response(True,"",customer)

    def insert_account(self,account_number,account_owner_id,account_type,account_initial_balance):
        account_id= self.account_repository.create_account(account_number,account_owner_id,account_type)
        initial_transaction = TransactionDTO(amount=account_initial_balance,transaction_type=TransactionType.Deposit.value,
                                             transaction_insert_date=None,account_number=account_number,
                                             account_id=account_id,destination_account_number=None)

        self.transaction_business.add_transaction(initial_transaction)
        return Response(True,"Account created successfully",None)


    def update_account(self,account_id,account_number,account_type):
        self.account_repository.update_account(account_id,account_number,account_type)
        return Response(True,"Account updated successfully",None)


    def update_customer(self,customer_id,first_name,last_name,national_code,email):
        self.customer_repository.update_customer(customer_id,first_name,last_name,email,national_code)
        return