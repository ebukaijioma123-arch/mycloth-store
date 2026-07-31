from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db
from app.models import User


class AuthError(Exception):
    """Raised when authentication or registration fails for a known reason."""
    def __init__(self, message: str, status_code: int = 400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


def register_user(name: str, email: str, password: str) -> User:
    """Create a new user account with a securely hashed password."""
    if not name or not email or not password:
        raise AuthError("Name, email, and password are all required.")

    if len(password) < 6:
        raise AuthError("Password must be at least 6 characters.")

    existing = User.query.filter_by(email=email.lower().strip()).first()
    if existing:
        raise AuthError("An account with this email already exists.", status_code=409)

    user = User(
        name=name.strip(),
        email=email.lower().strip(),
        password_hash=generate_password_hash(password),
    )
    db.session.add(user)
    db.session.commit()
    return user


def authenticate_user(email: str, password: str) -> User:
    """Verify credentials and return the matching user, or raise AuthError."""
    user = User.query.filter_by(email=email.lower().strip()).first()
    if not user or not check_password_hash(user.password_hash, password):
        raise AuthError("Invalid email or password.", status_code=401)
    return user