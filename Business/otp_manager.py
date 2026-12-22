import random
import smtplib
import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from Common.DTO.response import Response
from datetime import timedelta,datetime


class OtpManager:
    def __init__(self,otp_repository,email_address,email_password):

        self.otp_repository = otp_repository
        self.EMAIL_ADDRESS = email_address
        self.EMAIL_PASSWORD = email_password

    @staticmethod
    def _generate_code():
        return f"{random.randint(0,99999):05}"

    def send_code_to_email(self,email):
        code = self._generate_code()
        current_time = datetime.now()

        # msg = MIMEText(f"Your code is {code}")
        # msg['Subject'] = "Verification Code"
        # msg['From'] = self.EMAIL_ADDRESS
        # msg['To'] = email
        #
        # with smtplib.SMTP("smtp.gmail.com",587) as connection:
        #     connection.starttls()
        #     connection.login(self.EMAIL_ADDRESS, self.EMAIL_PASSWORD)
        #     connection.send_message(msg)
        print(code)
        self.otp_repository.insert_code(email,code,current_time)
        return code

    def check_code_match(self, user_code, email):
        ai_code ,date = self.otp_repository.get_code_by_email(email)
        print(ai_code)
        print(date)
        print(user_code)
        # if str(user_code).strip() != str(ai_code).strip() :
        #     return Response(False, "Code doesnt match", None)
        #
        # if isinstance(date,str):
        #     main_part, franc  = date.split(".")
        #     franc=franc[6]
        #     date = f"{main_part}.{franc}"
        #     exp = datetime.strptime(date,"%Y-%m-%d %H:%M:%S.%f")
        # else:
        #     exp = date
        #
        # if datetime.now() > exp + timedelta(minutes=2):
        #     return Response(False,"Code id expired",None)

        return Response(True, "", None)



    def send_password_to_email(self,email,password):
        # msg = MIMEText(f"""
        # Your Account has been created!
        # your password is: {password}.
        # Don't forget to change your password after login.""")
        # msg['Subject'] = "Your Password"
        # msg['From'] = self.EMAIL_ADDRESS
        # msg['To'] = email
        #
        # with smtplib.SMTP("smtp.gmail.com",587) as connection:
        #     connection.starttls()
        #     connection.login(self.EMAIL_ADDRESS,self.EMAIL_PASSWORD)
        #     connection.send_message(msg)
        print(password)