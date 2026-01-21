from fastapi import APIRouter, HTTPException, status
from service.user_service import user_service
from model.user import User, UserCreate, UserUpdate
from typing import List

# יצירת Router - אוסף של endpoints
router = APIRouter()


@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    """
    יצירת משתמש חדש
    """
    try:
        return user_service.create_user(user)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/", response_model=List[User])
def get_all_users():
    """
    קבלת כל המשתמשים
    """
    return user_service.get_all_users()


@router.get("/{user_id}", response_model=User)
def get_user(user_id: int):
    """
    קבלת משתמש לפי ID
    """
    user = user_service.get_user(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return user


@router.put("/{user_id}", response_model=User)
def update_user(user_id: int, user: UserUpdate):
    """
    עדכון משתמש קיים
    """
    updated_user = user_service.update_user(user_id, user)
    if not updated_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return updated_user


@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
def delete_user(user_id: int):
    """
    מחיקת משתמש
    """
    success = user_service.delete_user(user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return {"message": f"User {user_id} deleted successfully"}


@router.post("/{user_id}/register", response_model=User)
def register_user(user_id: int):
    """
    רישום משתמש (הפיכתו לרשום)
    """
    user = user_service.register_user(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    return user
