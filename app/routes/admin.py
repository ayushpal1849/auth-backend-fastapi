from fastapi import APIRouter

router = APIRouter()

@router.get("/admin")
def admin_panel():
    return {"message": "Admin access only"}
