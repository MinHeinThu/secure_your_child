from fastapi import FastAPI, Depends
# from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession

from src.database.db.db_engine import get_db

from src.router.parent import parent_router


app = FastAPI()
app.include_router(parent_router)

@app.get("/")
async def check_status() -> dict:
    return {"status": "Success"}

@app.get("/db_status/")
async def check_db_status(db: AsyncSession = Depends(get_db)) -> dict:
    if db:
        return {"status": "ok"}
    else:
        return {"status": "fail"}
