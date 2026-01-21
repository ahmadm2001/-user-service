from fastapi import FastAPI
from controller.user_controller import router as user_router

# יצירת האפליקציה
app = FastAPI(
    title="User Service",
    description="Microservice for managing users in the Poll System",
    version="1.0.0"
)

# רישום ה-routes מה-controller
app.include_router(user_router, prefix="/users", tags=["Users"])


# נקודת בדיקה בסיסית - Health Check
@app.get("/", tags=["Health"])
def health_check():
    return {"status": "healthy", "service": "user-service"}


# הרצת השרת (כשמריצים ישירות את הקובץ)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
