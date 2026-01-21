import mysql.connector
from mysql.connector import pooling
import os

# קריאת הגדרות מסד הנתונים ממשתני סביבה
DATABASE_CONFIG = {
    "host": os.getenv("DATABASE_HOST", "localhost"),
    "port": int(os.getenv("DATABASE_PORT", "3306")),
    "user": os.getenv("DATABASE_USER", "root"),
    "password": os.getenv("DATABASE_PASSWORD", "rootpassword"),
    "database": os.getenv("DATABASE_NAME", "user_db")
}

# יצירת Connection Pool (מאגר חיבורים לביצועים טובים יותר)
connection_pool = pooling.MySQLConnectionPool(
    pool_name="user_service_pool",
    pool_size=5,
    **DATABASE_CONFIG
)


def get_db_connection():
    """
    מחזיר חיבור למסד הנתונים מה-pool
    """
    return connection_pool.get_connection()


def close_connection(connection):
    """
    מחזיר את החיבור ל-pool
    """
    if connection:
        connection.close()
