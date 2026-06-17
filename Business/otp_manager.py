import random
import smtplib
import datetime
from email.mime.text import MIMEText
from Common.DTO.response import Response
import os
from datetime import timedelta,datetime


class OtpManager:
    def __init__(self,repository):
        self.email = None
        self.code =  None

        self.employee_repository = repository

        self.EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
        self.EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

    def generate_code(self):
        return f"{random.randint(0,99999):05}"

    def send_code_to_email(self,email):
        code = self.generate_code()
        current_time = datetime.now()
        #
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
        self.employee_repository.insert_code(email,code,current_time)
        return code

    def code_match_check(self, user_code, email):
        ai_code ,date = self.employee_repository.get_code_by_email(email)
        if str(user_code).strip() != str(ai_code).strip() :
            return Response(False, "Code doesnt match", None)

        if isinstance(date,str):
            main_part, franc  = date.split(".")
            franc=franc[6]
            date = f"{main_part}.{franc}"
            exp = datetime.strptime(date,"%Y-%m-%d %H:%M:%S.%f")
        else:
            exp = date

        if datetime.now() > exp + timedelta(minutes=2):
            return Response(False,"Code id expired",None)

        return Response(True, "Now you can edit your information", None)



