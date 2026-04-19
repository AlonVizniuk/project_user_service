from fastapi import FastAPI
from repository.database import database
from controller import user_controller

app = FastAPI()
app.include_router(user_controller.router)


@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()