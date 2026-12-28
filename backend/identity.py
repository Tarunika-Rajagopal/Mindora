import re
from datetime import UTC, datetime, timedelta
from secrets import token_urlsafe

from sqlalchemy.dialects.postgresql import insert

from backend import repository
from backend.contracts import Rejection
from backend.models import LoginSession, User
from backend.security import digest


def register(db, security, data):
    hashed = security.hasher.hash(data.password.get_secret_value())
    # Same outward response for an existing email. Never replace credentials.
    db.execute(
        insert(User)
        .values(email=data.email, display_name=data.display_name, password_hash=hashed)
        .on_conflict_do_nothing(index_elements=[User.email])
    )


def login(db, security, data, previous, lifetime):
    user = repository.by_email(db, data.email)
    valid = security.verify(
        user.password_hash if user else None, data.password.get_secret_value()
    )
    if not valid or not user or user.status != "active":
        raise Rejection(401, "invalid_credentials", "Email or password is incorrect.")
    if previous:
        repository.revoke(db, user.id, digest(previous))
    token = token_urlsafe(32)
    db.add(
        LoginSession(
            user_id=user.id,
            token_digest=digest(token),
            expires_at=datetime.now(UTC) + timedelta(seconds=lifetime),
        )
    )
    db.flush()
    return user, token


def authenticate(db, token):
    match = (
        repository.principal(db, digest(token))
        if re.fullmatch(r"[A-Za-z0-9_-]{43}", token)
        else None
    )
    if not match:
        raise Rejection(401, "authentication_required", "Please sign in.")
    return match


def logout(db, principal):
    user, session = principal
    repository.revoke(db, user.id, session.token_digest)
