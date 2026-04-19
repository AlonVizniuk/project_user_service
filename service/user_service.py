from typing import List, Optional
from api.internal_api.poll_service import poll_service_api
from model.user import User
from repository import user_repository

async def create_user(user: User) -> User:
    if user.age is not None and user.age < 0:
        raise ValueError("Age must be greater than or equal to 0")

    return await user_repository.create_user(user)


async def get_user_by_id(user_id: int) -> Optional[User]:
    return await user_repository.get_user_by_id(user_id)


async def get_all_users() -> List[User]:
    return await user_repository.get_all_users()


async def update_user(user_id: int, user: User) -> None:
    if user.age is not None and user.age < 0:
        raise ValueError("Age must be greater than or equal to 0")
    await user_repository.update_user(user_id, user)


async def delete_user_by_id(user_id: int) -> None:
    await poll_service_api.delete_answers_by_user_id(user_id)
    await user_repository.delete_user_by_id(user_id)


async def toggle_registration_state(user_id: int) -> None:
    await user_repository.toggle_registration_state(user_id)
