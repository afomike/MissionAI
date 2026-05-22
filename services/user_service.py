from typing import Optional
from models.user import User


def get_user_by_email(email: str) -> Optional[User]:
    if not email:
        return None
    return User.query.filter_by(email=email.lower()).first()


def get_user_by_id(user_id: int) -> Optional[User]:
    if not user_id:
        return None
    return User.query.get(user_id)
