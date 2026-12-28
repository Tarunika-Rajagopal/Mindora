"""Run after a local build from the repository root. Never print secret values."""

import re
import subprocess
from pathlib import Path


def check():
    names = (
        subprocess.check_output(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"]
        )
        .decode()
        .split("\0")
    )
    files = {Path(n) for n in names if n}
    if any(
        ".local" in f.parts or f.name.startswith(".env") and f.name != ".env.example"
        for f in files
    ):
        raise RuntimeError("Private paths visible to Git")
    secrets = [
        p.read_bytes().strip()
        for p in Path(".local").iterdir()
        if p.name.startswith("biblion_") or p.name == "pg-password"
    ]
    if len(secrets) < 7 or not all(secrets):
        raise RuntimeError("Provision local credentials first")
    static = {
        f
        for root in ("static", "server/app")
        for f in (Path("frontend/.next") / root).rglob("*")
        if f.is_file()
    }
    if not static:
        raise RuntimeError("Build the frontend first")
    for path in files | static:
        content = path.read_bytes()
        if any(s in content for s in secrets):
            raise RuntimeError("Local credential found outside protected directory")
        if path.parts[0] == "frontend" and re.search(
            rb"SARVAM_API_KEY|DATABASE_URL|pg-password|biblion_(dev|test)_(app|owner)",
            content,
        ):
            raise RuntimeError("Private backend reference in frontend")
        if path.suffix in {".py", ".tsx", ".ts", ".js", ".mjs"} and re.search(
            rb"postgresql(\+psycopg)?://[^\s:/]+:[a-zA-Z0-9_-]{8,}@", content
        ):
            raise RuntimeError("Possible embedded database credential")
    print(len(files), "Git-visible files,", len(static), "build files, no matches")


if __name__ == "__main__":
    check()
