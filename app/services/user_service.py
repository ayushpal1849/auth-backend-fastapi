from app.database import SessionLocal
from app.models.user import User
from app.security import hash_password

def create_user(email, password):
    db = SessionLocal()
    user = User(email=email, password=hash_password(password))
    db.add(user)
    db.commit()
    db.close()
    return user
