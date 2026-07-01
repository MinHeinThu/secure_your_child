from fastapi import HTTPException

class AppException(HTTPException):
    def __init__(self, status_code: int, detail: str):
        super().__init__(status_code=status_code, detail=detail)

class DuplicatedUsername(AppException):
    def __init__(self):
        super().__init__(status_code=409, detail="Username is already exists")

class DuplicatedEmailException(AppException):
    def __init__(self):
        super().__init__(status_code=409, detail="This email already exists")

class DuplicatedPhoneNumberException(AppException):
    def __init__(self):
        super().__init__(status_code=409, detail="This phone number is already in use")

class NotFoundExceptionHandler(AppException):
    def __init__(self, resource_name: str):
        super().__init__(status_code=404, detail=f"{resource_name} not found")

class InvalidCredentialsException(AppException):
    def __init__(self):
        super().__init__(status_code=401, detail="Invalid credentials")
