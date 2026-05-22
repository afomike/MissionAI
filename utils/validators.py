import re

EMAIL_REGEX = re.compile(r'^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$')


def validate_email(email: str) -> bool:
    return bool(email and EMAIL_REGEX.match(email.strip().lower()))


def validate_password(password: str) -> bool:
    return bool(password and len(password) >= 8)


def validate_username(username: str) -> bool:
    return bool(username and len(username.strip()) >= 3)
