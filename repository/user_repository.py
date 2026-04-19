from typing import List, Optional
from pymysql.err import IntegrityError
from model.user import User
from repository.database import database


async def create_user(user: User) -> User:
    query = """
        INSERT INTO user (first_name, last_name, email, age, address)
        VALUES (:first_name, :last_name, :email, :age, :address)
    """
    values = {
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "age": user.age,
        "address": user.address,
    }

    try:
        async with database.transaction():
            await database.execute(query=query, values=values)
            last_record_id = await database.fetch_one("SELECT LAST_INSERT_ID()")
    except IntegrityError as e:
        if e.args and e.args[0] == 1062:
            raise ValueError(f"Email '{user.email}' already exists")
        raise

    return await get_user_by_id(last_record_id[0])


async def get_user_by_id(user_id: int) -> Optional[User]:
    query = "SELECT * FROM user WHERE id = :id"
    result = await database.fetch_one(query=query, values={"id": user_id})
    if result:
        return User(**result)
    return None


async def get_all_users() -> List[User]:
    query = "SELECT * FROM user"
    results = await database.fetch_all(query=query)
    return [User(**result) for result in results]


async def update_user(user_id: int, user: User) -> None:
    query = """
        UPDATE user
        SET first_name = :first_name,
            last_name = :last_name,
            email = :email,
            age = :age,
            address = :address
        WHERE id = :id
    """
    values = {
        "id": user_id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "age": user.age,
        "address": user.address,
    }

    try:
        await database.execute(query=query, values=values)
    except IntegrityError as e:
        if e.args and e.args[0] == 1062:
            raise ValueError(f"Email '{user.email}' already exists")
        raise


async def delete_user_by_id(user_id: int) -> None:
    query = "DELETE FROM user WHERE id = :id"
    await database.execute(query=query, values={"id": user_id})


async def toggle_registration_state(user_id: int) -> None:
    query = """
        UPDATE user
        SET is_registered = NOT is_registered
        WHERE id = :id
    """

    await database.execute(query=query, values={"id": user_id})