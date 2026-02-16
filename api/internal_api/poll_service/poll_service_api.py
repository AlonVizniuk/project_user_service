import httpx
from config.config import Config

config = Config()


async def delete_answers_by_user_id(user_id: int) -> None:
    url = f"{config.POLL_SERVICE_BASE_URL}/poll_answer/{user_id}"

    try:
        async with httpx.AsyncClient() as client:
            response = await client.delete(url)

        if response.status_code not in (200, 204):
            raise Exception(
                f"Poll service failed deleting answers for user {user_id}. "
                f"Status={response.status_code}, Body={response.text}"
            )

    except httpx.RequestError as e:
        raise Exception(
            f"Could not connect to Poll service while deleting answers for user {user_id}: {str(e)}"
        )
