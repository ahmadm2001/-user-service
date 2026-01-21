from config.database_config import get_db_connection, close_connection
from model.user import User, UserCreate, UserUpdate
from typing import List, Optional


class UserRepository:
    
    def create(self, user: UserCreate) -> int:
        """
        יוצר משתמש חדש ומחזיר את ה-ID שלו
        """
        connection = get_db_connection()
        cursor = connection.cursor()
        
        try:
            query = """
                INSERT INTO users (first_name, last_name, email, age, address, joining_date)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            values = (
                user.first_name,
                user.last_name,
                user.email,
                user.age,
                user.address,
                user.joining_date
            )
            cursor.execute(query, values)
            connection.commit()
            return cursor.lastrowid  # מחזיר את ה-ID של המשתמש החדש
        finally:
            cursor.close()
            close_connection(connection)
    
    def get_by_id(self, user_id: int) -> Optional[dict]:
        """
        מחזיר משתמש לפי ID
        """
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        try:
            query = "SELECT * FROM users WHERE id = %s"
            cursor.execute(query, (user_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            close_connection(connection)
    
    def get_all(self) -> List[dict]:
        """
        מחזיר את כל המשתמשים
        """
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        try:
            query = "SELECT * FROM users"
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            cursor.close()
            close_connection(connection)
    
    def update(self, user_id: int, user: UserUpdate) -> bool:
        """
        מעדכן משתמש קיים
        """
        connection = get_db_connection()
        cursor = connection.cursor()
        
        try:
            # בונים את השאילתה דינמית - רק שדות שהתקבלו
            update_fields = []
            values = []
            
            if user.first_name is not None:
                update_fields.append("first_name = %s")
                values.append(user.first_name)
            if user.last_name is not None:
                update_fields.append("last_name = %s")
                values.append(user.last_name)
            if user.email is not None:
                update_fields.append("email = %s")
                values.append(user.email)
            if user.age is not None:
                update_fields.append("age = %s")
                values.append(user.age)
            if user.address is not None:
                update_fields.append("address = %s")
                values.append(user.address)
            if user.is_registered is not None:
                update_fields.append("is_registered = %s")
                values.append(user.is_registered)
            
            if not update_fields:
                return False  # אין מה לעדכן
            
            values.append(user_id)
            query = f"UPDATE users SET {', '.join(update_fields)} WHERE id = %s"
            cursor.execute(query, values)
            connection.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            close_connection(connection)
    
    def delete(self, user_id: int) -> bool:
        """
        מוחק משתמש לפי ID
        """
        connection = get_db_connection()
        cursor = connection.cursor()
        
        try:
            query = "DELETE FROM users WHERE id = %s"
            cursor.execute(query, (user_id,))
            connection.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            close_connection(connection)
    
    def register(self, user_id: int) -> bool:
        """
        מסמן משתמש כרשום (is_registered = True)
        """
        connection = get_db_connection()
        cursor = connection.cursor()
        
        try:
            query = "UPDATE users SET is_registered = TRUE WHERE id = %s"
            cursor.execute(query, (user_id,))
            connection.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            close_connection(connection)


# יצירת instance יחיד (Singleton pattern)
user_repository = UserRepository()
