from typing import List
from fastapi import APIRouter, HTTPException, status
from model.user import User
from service import user_service

router = APIRouter(
    prefix="/user",
    tags=["user"]
)


@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: User):
    try:
        return await user_service.create_user(user)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )


@router.get("/{user_id}", response_model=User)
async def get_user_by_id(user_id: int):
    user = await user_service.get_user_by_id(user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {user_id} not found")
    return user

@router.get("/", response_model=List[User])
async def get_all_users():
    return await user_service.get_all_users()

@router.put("/{user_id}", response_model=User)
async def update_user(user_id: int, user: User):
    existing_user = await user_service.get_user_by_id(user_id)
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Can't update user with id {user_id}, user not found"
        )
    try:
        await user_service.update_user(user_id, user)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return await user_service.get_user_by_id(user_id)

@router.post("/registration/{user_id}", response_model=User)
async def toggle_registration(user_id: int):
    existing_user = await user_service.get_user_by_id(user_id)
    if not existing_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {user_id} not found")
    await user_service.toggle_registration_state(user_id)
    return await user_service.get_user_by_id(user_id)


@router.delete("/{user_id}", response_model=User)
async def delete_user_by_id(user_id: int):
    existing_user = await user_service.get_user_by_id(user_id)
    if not existing_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Can't delete user with id {user_id}, user not found")

    try:
        await user_service.delete_user_by_id(user_id)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=f"Failed to delete user answers in poll service: {str(e)}")

    return existing_user


