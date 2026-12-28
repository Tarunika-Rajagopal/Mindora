from sqlalchemy import func, select, update

from backend.models import LoginSession, User


def by_email(db, email):
    return db.scalar(select(User).where(User.email == email))


def principal(db, key):
    return db.execute(
        select(User, LoginSession)
        .join(LoginSession, User.id == LoginSession.user_id)
        .where(
            LoginSession.token_digest == key,
            LoginSession.revoked_at.is_(None),
            LoginSession.expires_at > func.clock_timestamp(),
            User.status == "active",
        )
    ).one_or_none()


def revoke(db, user_id, key):
    db.execute(
        update(LoginSession)
        .where(
            LoginSession.user_id == user_id,
            LoginSession.token_digest == key,
            LoginSession.revoked_at.is_(None),
        )
        .values(revoked_at=func.now())
    )
