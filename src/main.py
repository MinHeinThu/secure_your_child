from fastapi import FastAPI
from src.user.router import user_router
from src.auth.router import auth_router

app = FastAPI()
app.include_router(user_router)
app.include_router(auth_router)