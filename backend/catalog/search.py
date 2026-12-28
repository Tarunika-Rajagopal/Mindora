"""Process-local bounded provider responses and owner-scoped selection tickets."""

from collections import Counter, OrderedDict
from hashlib import sha256
from threading import Lock
from time import monotonic
from uuid import UUID, uuid4

from pydantic import BaseModel

from backend.catalog.domain import View, normalized, rank, view
from backend.catalog.providers import Failure, Provider
from backend.contracts import Rejection


class Results(BaseModel):
    items: list[View]
    issues: dict[str, str]
    cached: list[str]


class Search:
    def __init__(self, providers: list[Provider], ttl=300, clock=monotonic):
        self.providers = tuple(providers)
        self.ttl = ttl
        self.clock = clock
        self.lock = Lock()
        self.gates = {p.name: Lock() for p in providers}
        self.cache = OrderedDict()
        self.tickets = OrderedDict()
        self.until = {}
        self.counts = Counter()
        self.buckets = {}

    def limit(self, owner):
        now = self.clock()
        with self.lock:
            self.buckets = {k: v for k, v in self.buckets.items() if v[0] > now}
            end, n = self.buckets.get(owner, (now + 60, 0))
            if n >= 30 or len(self.buckets) >= 4096:
                raise Rejection(
                    429, "slow_down", "Wait a minute before searching again."
                )
            self.buckets[owner] = (end, n + 1)

    def lookup(self, provider, q, owner):
        name = provider.name
        key = (
            name,
            sha256(
                repr(
                    (
                        owner,
                        normalized(q.title),
                        normalized(q.author),
                        q.isbn,
                        normalized(q.language),
                        q.page,
                        q.work,
                    )
                ).encode()
            ).digest(),
        )
        with self.gates[name]:
            now = self.clock()
            with self.lock:
                if key in self.cache:
                    expires, items = self.cache.pop(key)
                    if expires > now:
                        self.counts[name, "hit"] += 1
                        self.cache[key] = (expires, items)
                        return items, True
                self.counts[name, "miss"] += 1
                if now < self.until.get(name, 0):
                    raise Failure("limited")
                self.until[name] = now + 1.1
                self.counts[name, "requests"] += 1
            try:
                items = provider.search(q)
            except Failure as e:
                with self.lock:
                    self.counts[name, "failures"] += 1
                    self.until[name] = max(self.until[name], self.clock() + e.delay)
                raise
            with self.lock:
                if items:
                    self.cache[key] = (self.clock() + self.ttl, items)
                    if len(self.cache) > 128:
                        self.cache.popitem(last=False)
            return items, False

    def search(self, owner, q):
        self.limit(owner)
        data = []
        issues = {}
        cached = []
        success = False
        for provider in self.providers:
            try:
                items, hit = self.lookup(provider, q, owner)
                success = True
                data.extend(items)
                if hit:
                    cached.append(provider.name)
            except Failure as e:
                issues[provider.name] = e.reason
        if not success:
            if "limited" in issues.values():
                raise Rejection(
                    429,
                    "limited",
                    "Source rate limit. Wait before trying again or enter manually.",
                )
            raise Rejection(
                503,
                "metadata_unavailable",
                "Search unavailable. Try later or enter the book manually.",
            )
        results = []
        for item in rank(q, data):
            uid = uuid4()
            with self.lock:
                self.tickets[uid] = (owner, self.clock() + 300, item)
                if len(self.tickets) > 1024:
                    self.tickets.popitem(last=False)
            results.append(view(item, uid))
        return Results(items=results, issues=issues, cached=cached)

    def resolve(self, owner, key: UUID):
        with self.lock:
            record = self.tickets.get(key)
            if record and record[0] == owner and record[1] > self.clock():
                return record[2]
        raise Rejection(404, "missing", "Selection unavailable. Search again.")
