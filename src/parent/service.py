from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from .exceptions import DuplicatedUsername,DuplicatedEmailException, DuplicatedPhoneNumberException
from sqlalchemy import select

from src.security.password import hash_password
from .schema import ParentCreate
from .model import Parent

async def create_parent(session: AsyncSession, data: ParentCreate) -> Parent:
    # Username query
    username_query = select(Parent).where(Parent.username==data.username)
    result_username = await session.execute(username_query)
    if result_username.scalar_one_or_none():
        raise DuplicatedUsername()
    # Email query
    email_query = select(Parent).where(Parent.email==data.email)
    result_email = await session.execute(email_query)
    if result_email.scalar_one_or_none():
        raise DuplicatedEmailException()
    #  Phone query
    phone_query = select(Parent).where(Parent.phone_number==data.phone_number)
    result_phone_number = await session.execute(phone_query)
    if result_phone_number.scalar_one_or_none():
        raise DuplicatedPhoneNumberException()
    
    hashed_password = hash_password(data.password.get_secret_value())
    new_parent = Parent(
    username=data.username,
    hashed_password= hashed_password,
    email=data.email,
    phone_number = data.phone_number
    )

    session.add(new_parent)
    await session.commit()
    await session.refresh(new_parent)
    return new_parent

    
