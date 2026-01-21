from repository.user_repository import user_repository
from model.user import User, UserCreate, UserUpdate
from typing import List, Optional
import httpx
import os


class UserService:
    
    def __init__(self ):
        # כתובת ה-Poll Service לתקשורת בין שירותים
        self.poll_service_url = os.getenv("POLL_SERVICE_URL", "http://localhost:8002" )
    
    def create_user(self, user: UserCreate) -> User:
        """
        יוצר משתמש חדש
        """
        user_id = user_repository.create(user)
        return self.get_user(user_id)
    
    def get_user(self, user_id: int) -> Optional[User]:
        """
        מחזיר משתמש לפי ID
        """
        user_data = user_repository.get_by_id(user_id)
        if user_data:
            return User(**user_data)
        return None
    
    def get_all_users(self) -> List[User]:
        """
        מחזיר את כל המשתמשים
        """
        users_data = user_repository.get_all()
        return [User(**user_data) for user_data in users_data]
    
    def update_user(self, user_id: int, user: UserUpdate) -> Optional[User]:
        """
        מעדכן משתמש קיים
        """
        # בדיקה שהמשתמש קיים
        existing_user = self.get_user(user_id)
        if not existing_user:
            return None
        
        # עדכון המשתמש
        user_repository.update(user_id, user)
        return self.get_user(user_id)
    
    def delete_user(self, user_id: int) -> bool:
        """
        מוחק משתמש וגם את כל התשובות שלו ב-Poll Service
        """
        # בדיקה שהמשתמש קיים
        existing_user = self.get_user(user_id)
        if not existing_user:
            return False
        
        # מחיקת התשובות של המשתמש ב-Poll Service
        self._delete_user_answers(user_id)
        
        # מחיקת המשתמש
        return user_repository.delete(user_id)
    
    def register_user(self, user_id: int) -> Optional[User]:
        """
        רושם משתמש (מסמן אותו כרשום)
        """
        # בדיקה שהמשתמש קיים
        existing_user = self.get_user(user_id)
        if not existing_user:
            return None
        
        # רישום המשתמש
        user_repository.register(user_id)
        return self.get_user(user_id)
    
    def _delete_user_answers(self, user_id: int):
        """
        קורא ל-Poll Service למחוק את כל התשובות של המשתמש
        (פונקציה פנימית)
        """
        try:
            with httpx.Client( ) as client:
                response = client.delete(
                    f"{self.poll_service_url}/users/{user_id}/answers",
                    timeout=10.0
                )
                # לא זורקים שגיאה אם Poll Service לא זמין
                # כי המשתמש עדיין צריך להימחק
        except Exception as e:
            print(f"Warning: Could not delete user answers from Poll Service: {e}")


# יצירת instance יחיד
user_service = UserService()
