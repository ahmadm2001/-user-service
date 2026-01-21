from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date


# מודל ליצירת משתמש חדש (מה שהלקוח שולח)
class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    age: Optional[int] = None
    address: Optional[str] = None
    joining_date: date


# מודל לעדכון משתמש (כל השדות אופציונליים)
class UserUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None
    address: Optional[str] = None
    is_registered: Optional[bool] = None


# מודל מלא של משתמש (מה שחוזר מהמסד נתונים)
class User(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    age: Optional[int] = None
    address: Optional[str] = None
    joining_date: date
    is_registered: bool = False

    class Config:
        from_attributes = True  # מאפשר המרה מאובייקט של מסד נתונים
