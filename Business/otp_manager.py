import random
import smtplib
import socket
import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from Common.DTO.response import Response
from datetime import timedelta,datetime
from Common.CustomException.otp_exceptions import OtpTimeOutException,OtpEmailConnectionException,OtpInvalidRecipientException

class OtpManager:
    def __init__(self,otp_repository,email_address,email_password):

        self.otp_repository = otp_repository
        self.EMAIL_ADDRESS = email_address
        self.EMAIL_PASSWORD = email_password

    @staticmethod
    def _generate_code():
        return f"{random.randint(0,99999):05}"

    def send_verification_code(self,email):
        code = self._generate_code()
        current_time = datetime.now()
        msg = MIMEText(f"Your Verification code is {code}")
        msg['Subject'] = "Verification Code"

        print(code)
        self.send_email(email,msg)
        self.otp_repository.insert_code(email,code,current_time)
        return code

    def check_verification_code(self, user_code, email):
        ai_code ,date = self.otp_repository.get_code_by_email(email)
        if str(user_code).strip() != str(ai_code).strip() :
            return Response(False, "Code doesnt match", None)

        date = datetime.fromisoformat(str(date))
        if datetime.now() > date + timedelta(minutes=2):
            return Response(False,"Code id expired",None)

        return Response(True, "", None)


    def send_account_creation_notification(self,email,password):
        msg = MIMEText(f"""
        Your Account has been created!
        your password is: {password}.
        Don't forget to change your password after login.""")

        msg['Subject'] = "Account Created"

        self.send_email(email,msg)

    def send_password_reset_notification(self,email,password):
        msg = MIMEText(f"""
        Your Password has been Reset!.
        Your new password is: {password}.
        Don't forget to change your password after login.""")

        msg['Subject'] = "Password Reset"

        self.send_email(email,msg)

    def send_email(self,email,msg):
        try:
            msg['From'] = self.EMAIL_ADDRESS
            msg['To'] = email
            with smtplib.SMTP("smtp.gmail.com", 587) as connection:
                connection.starttls()
                connection.login(self.EMAIL_ADDRESS, self.EMAIL_PASSWORD)
                connection.send_message(msg)

        except (TimeoutError, socket.timeout):
            raise OtpTimeOutException()

        except smtplib.SMTPRecipientsRefused:
            raise OtpInvalidRecipientException("Recipient was rejected")

        except smtplib.SMTPConnectError as e:
            raise OtpEmailConnectionException(message=str(e))
