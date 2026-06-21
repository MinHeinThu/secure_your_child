from fastapi import FastAPI
from src.parent.router import parent_router


app = FastAPI()
app.include_router(parent_router)
