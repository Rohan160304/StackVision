from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.user import UserRegister, UserResponse, UserLogin
from app.services.auth_service import register_user, login_user

router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"]
)


@router.post("/register", response_model=UserResponse)
def register(user: UserRegister, db: Session = Depends(get_db)):
    try:
        return register_user(db, user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500, detail="An internal server error occurred")
    
@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    try:
        return login_user(db, user)
    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )