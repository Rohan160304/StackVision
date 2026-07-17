from sqlalchemy.orm import Session

from app.core.jwt import create_access_token
from app.core.security import hash_password, verify_password
from app.models.user import User
from app.schemas.user import UserRegister


def register_user(db: Session, user_data: UserRegister) -> User:
    # Check if email already exists
    existing_user = (
        db.query(User)
        .filter(User.email == user_data.email)
        .first()
    )

    if existing_user:
        raise ValueError("Email already registered")

    # Create new user
    user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=hash_password(user_data.password),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def login_user(db: Session, user_data):
    user = (
        db.query(User)
        .filter(User.email == user_data.email)
        .first()
    )

    print("=" * 50)
    print("User found:", user.email if user else None)

    if not user:
        raise ValueError("Invalid email or password")

    print("Entered password:", user_data.password)
    print("Stored hash:", user.password_hash)

    result = verify_password(
        user_data.password,
        user.password_hash,
    )

    print("Password match:", result)
    print("=" * 50)

    if not result:
        raise ValueError("Invalid email or password")

    access_token = create_access_token(
        {"sub": str(user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }