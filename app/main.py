from fastapi import FastAPI
from app.routes.auth import router as auth_router
from app.routes.users import router as user_router
from app.routes.admin import router as admin_router
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Auth Backend System")

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(admin_router)
