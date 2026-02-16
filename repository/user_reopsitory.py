from typing import List, Optional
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

    user_id = await database.execute(query=query, values=values)
    return await get_user_by_id(user_id)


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

    await database.execute(query=query, values=values)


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