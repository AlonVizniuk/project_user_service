from typing import Optional
from datetime import date
from pydantic import BaseModel


class User(BaseModel):
    id: Optional[int]
    first_name: str
    last_name: str
    email: str
    age: Optional[int]
    address: Optional[str]
    joining_date: Optional[date]
    is_registered: bool = False