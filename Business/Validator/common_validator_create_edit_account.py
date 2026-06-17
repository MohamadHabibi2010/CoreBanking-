from Common.DTO.response import Response
from email_validator import validate_email , EmailNotValidError


class CommonValidatorCreateEditAccount:

    def check_strip(self,entries):
        if any(entry.strip()=="" for entry in entries):
            return Response(False,"Please fill in all the fields carefully",None)
        return Response(True,"",None)

    def validate_customer(self,entries,full_name,email,national_code):

        strip_check_result = self.check_strip(entries)
        if not strip_check_result.success:
            return strip_check_result

        if not all(char.isalpha()or char ==" " for char in full_name):
            return Response(False,"Full name must contain only letters",None)

        if len(national_code) > 10 :
            return Response(False,"National code length must be 10 or less",None)

        if not all(index.isdigit() for index in national_code):
            return Response(False, "National code must contain only digits", None)

        try:
            validation_result = validate_email(email,check_deliverability=False)

        except EmailNotValidError as e:
            return Response(False,f"{e}",None)

        return Response(True,"",None)

    def validate_account(self,account_number, account_type, account_initial_balance):
        entries = [account_number,str(account_initial_balance)]

        strip_check_result = self.check_strip(entries)
        if not strip_check_result:
            return strip_check_result

        if len(account_number)!= 10 or  not all(index.isdigit() for index in account_number):
            return Response(False,"Please enter a valid account number(10 width and only digits)",None)

        return Response(True,"",None)

