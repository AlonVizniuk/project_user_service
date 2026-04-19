from typing import Optional
from datetime import date
from pydantic import BaseModel, EmailStr, constr


class User(BaseModel):
    id: Optional[int] = None
    first_name: constr(strip_whitespace=True, min_length=1)
    last_name: constr(strip_whitespace=True, min_length=1)
    email: EmailStr
    age: Optional[int] = None
    address: Optional[constr(strip_whitespace=True, min_length=1)] = None
    joining_date: Optional[date] = None
    is_registered: bool = False