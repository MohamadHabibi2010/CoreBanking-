import bcrypt
import string
import secrets

class PasswordHasher:
    @classmethod
    def hash_password(cls,password:str)->str:
        password_bytes = password.encode("utf-8")
        hashed = bcrypt.hashpw(password_bytes,bcrypt.gensalt())
        return hashed.decode("utf-8")

    @classmethod
    def verify_password(cls,password:str, stored_password:str)->bool:
        password_bytes = password.encode("utf-8")
        hash_bytes = stored_password.encode("utf-8")
        return bcrypt.checkpw(password_bytes,hash_bytes)

    @classmethod
    def generate_random_password(cls,length=10):
        chars = string.ascii_letters + string.digits + "_"
        password = ''.join(secrets.choice(chars) for c in range(length))
        return password