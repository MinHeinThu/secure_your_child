from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["Argon2"], deprecated="auto")

def verify_password(password: str,hash_passwrod: str) -> bool:
    return pwd_context.verify(password, hash_passwrod)