from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_pwd(password:str):
    return pwd_context.hash(password)

def verify_user(plane_pass, hash_pass):
    return pwd_context.verify(plane_pass,hash_pass)


# pip install python-jose[cryptography]