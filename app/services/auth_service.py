from sqlalchemy.orm import Session

from app.core.security import create_access_token, get_password_hash, verify_password
from app.models.user import User


def authenticate_user(db: Session, username: str, password: str) -> User | None:
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user


def build_token(user: User) -> str:
    return create_access_token(subject=user.username, role=user.role, user_id=str(user.id))


def create_user(db: Session, username: str, password: str, role: str = "STUDENT") -> User:
    user = User(
        username=username,
        password_hash=get_password_hash(password),
        role=role,
    )
    db.add(user)
    db.flush()
    return user
