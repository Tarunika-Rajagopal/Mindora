"""Shared timeout and redacted service health boundary."""

from contextlib import contextmanager
from threading import Lock
from time import monotonic

import httpx

guard = Lock()
health = {}


def snapshot():
    with guard:
        return {k: v.copy() for k, v in health.items()}


@contextmanager
def channel(service, **options):
    if options.get("trust_env", True) or options.get("follow_redirects", False):
        raise ValueError("Unsafe transport")
    timeout = options["timeout"]
    t = timeout if isinstance(timeout, httpx.Timeout) else httpx.Timeout(timeout)
    if not all(v and 0 < v <= 20 for v in t.as_dict().values()):
        raise ValueError("Timeout required")
    started = monotonic()
    outcome = "unavailable"

    def receive(response):
        nonlocal outcome
        status = response.status_code
        outcome = (
            "ok"
            if 200 <= status < 300
            else "authentication"
            if status in (401, 403)
            else "limited"
            if status == 429
            else "unavailable"
        )

    try:
        with httpx.Client(**options, event_hooks={"response": [receive]}) as client:
            yield client
    except httpx.TimeoutException:
        outcome = "timeout"
        raise
    except httpx.HTTPError:
        if outcome == "ok":
            outcome = "interrupted"
        raise
    except (ValueError, KeyError, TypeError):
        if outcome == "ok":
            outcome = "invalid"
        raise
    finally:
        with guard:
            health[service] = {
                "status": outcome,
                "latency_ms": round((monotonic() - started) * 1000),
                "fixture": options.get("transport") is not None,
            }
