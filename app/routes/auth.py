from fastapi import APIRouter
from app.services.user_service import create_user
from app.utils.token import create_access_token

router = APIRouter()

@router.post("/register")
def register(email: str, password: str):
    user = create_user(email, password)
    token = create_access_token({"sub": user.email})
    return {"access_token": token}
