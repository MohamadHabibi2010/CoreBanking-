from fastapi import APIRouter ,Depends
from Business.otp_manager import OtpManager
from Presentation.API.DependencyInjection.get_otp_manager import get_otp_manager
otp_router = APIRouter()

@otp_router.get("/otp")
def send_code(email,otp_manager : OtpManager = Depends(get_otp_manager)):
    return otp_manager.send_verification_code(email)

@otp_router.get("/otp_code_check")
def code_match_check(email,user_code,otp_manager : OtpManager = Depends(get_otp_manager)):
    return otp_manager.code_match_check(email,user_code)


