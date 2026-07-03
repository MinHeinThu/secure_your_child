from fastapi import HTTPException


class TokenNotFoundException(HTTPException):
    def __init__(self):
        super().__init__(status_code=401, detail="Token not found")

class TokenRevokeException(HTTPException):
    def __init__(self):
        super().__init__(status_code=401, detail="Token has been revoked")

class TokenExpiredException(HTTPException):
    def __init__(self):
        super().__init__(status_code=401, detail="Token has expired")

class InvalidExpiredException(HTTPException):
    def __init__(self):
        super().__init__(status_code=401, detail="Invalid token")