from hashlib import sha256
from secrets import token_urlsafe
from threading import Lock
from time import monotonic

from argon2 import PasswordHasher, Type
from argon2.exceptions import VerifyMismatchError

from backend.contracts import Rejection


def digest(token: str):
    return sha256(token.encode()).digest()


class Security:
    def __init__(self):
        self.hasher = PasswordHasher(
            time_cost=3, memory_cost=65536, parallelism=1, type=Type.ID
        )
        self.dummy = self.hasher.hash(token_urlsafe(32))
        self.lock = Lock()
        self.attempts = {}

    def verify(self, encoded, password):
        try:
            return self.hasher.verify(encoded or self.dummy, password)
        except VerifyMismatchError:
            return False

    def limit(self, ip, email):
        # Do not trust arbitrary forwarded IP headers. Cap memory and expire idle keys.
        now = monotonic()
        with self.lock:
            self.attempts = {k: v for k, v in self.attempts.items() if v[0] > now}
            for key, limit in ((("ip", ip), 60), (("account", digest(email)), 8)):
                until, n = self.attempts.get(key, (now + 60, 0))
                if n >= limit or len(self.attempts) >= 4096:
                    raise Rejection(
                        429, "slow_down", "Too many attempts. Try again in a minute."
                    )
                self.attempts[key] = (until, n + 1)
