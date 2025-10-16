from passlib.context import CryptContext
import bcrypt

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class Hash:

    def bcrypt(password: str):
        # Truncate password to 72 bytes after encoding
        new_password_bytes = password.encode("utf-8")[:72]
        hashed = bcrypt.hashpw(new_password_bytes, bcrypt.gensalt())
        return hashed.decode('utf-8')

    def verify(plain_password: str, hashed_password: str):
        # Truncate plain_password to 72 bytes after encoding
        print(f"Verifying password... Plain: {plain_password}, Hashed: {hashed_password}")
        new_password_bytes = plain_password.encode("utf-8")[:72]
        return bcrypt.checkpw(new_password_bytes, hashed_password.encode('utf-8'))