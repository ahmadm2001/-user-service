# שימוש ב-Python 3.11
FROM python:3.11-slim

# הגדרת תיקיית העבודה בתוך ה-container
WORKDIR /app

# העתקת קובץ התלויות
COPY requirements.txt .

# התקנת התלויות
RUN pip install --no-cache-dir -r requirements.txt

# העתקת כל הקוד לתוך ה-container
COPY . .

# חשיפת הפורט
EXPOSE 8000

# הפקודה שמריצה את השרת
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
