import jwt
from datetime import datetime, timedelta
from typing import Optional, Tuple
from werkzeug.security import generate_password_hash, check_password_hash
from models import db
from models.user import User
from services.user_service import get_user_by_email
from config import Config


def _build_token_payload(user: User) -> dict:
    exp = datetime.utcnow() + timedelta(minutes=Config.JWT_EXPIRATION_MINUTES)
    return {
        'sub': user.id,
        'email': user.email,
        'username': user.username,
        'exp': exp
    }


def generate_access_token(user: User) -> str:
    payload = _build_token_payload(user)
    token = jwt.encode(payload, Config.JWT_SECRET_KEY, algorithm=Config.JWT_ALGORITHM)
    return token


def decode_token(token: str) -> Optional[dict]:
    try:
        payload = jwt.decode(token, Config.JWT_SECRET_KEY, algorithms=[Config.JWT_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def register_user(username: str, email: str, password: str) -> Tuple[Optional[User], Optional[str]]:
    existing_user = get_user_by_email(email)
    if existing_user:
        return None, None

    existing_username = User.query.filter_by(username=username).first()
    if existing_username:
        return None, None

    password_hash = generate_password_hash(password)
    user = User(username=username, email=email, password_hash=password_hash)
    db.session.add(user)
    db.session.commit()

    token = generate_access_token(user)
    return user, token


def authenticate_user(email: str, password: str) -> Tuple[Optional[User], Optional[str]]:
    user = get_user_by_email(email)
    if user is None or not check_password_hash(user.password_hash, password):
        return None, None

    token = generate_access_token(user)
    return user, token
