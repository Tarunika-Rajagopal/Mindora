"""Build a local archive from the source allowlist. Never include local runtime state."""

import hashlib
import subprocess
import zipfile
from pathlib import Path


def sha(data):
    return hashlib.sha256(data).hexdigest()


def build():
    names = (
        subprocess.check_output(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"]
        )
        .decode()
        .split("\0")[:-1]
    )
    files = {}
    roots = {
        ".env.example",
        ".gitignore",
        ".gitattributes",
        "README.md",
        "REQUIREMENTS.md",
        "PROJECT_SCOPE.md",
        "MODULE_REGISTRY.md",
        "ACCEPTANCE_CRITERIA.md",
    }
    for name in sorted(names):
        path = Path(name)
        if name not in roots and path.parts[0] not in {
            "backend",
            "frontend",
            "docs",
            "tests",
            "demo",
        }:
            continue
        if (
            path.is_symlink()
            or set(path.parts)
            & {
                ".env",
                "node_modules",
                ".venv",
                ".git",
                ".local",
                ".next",
                "__pycache__",
            }
            or path.suffix in {".log", ".bak", ".key", ".pem", ".zip", ".dump"}
        ):
            raise ValueError(name)
        files[name] = path.read_bytes()
    secrets = [
        p.read_bytes().strip() for p in Path(".local").glob("biblion_*") if p.is_file()
    ]
    if Path(".env").exists():
        secrets.extend(
            line.split(b"=", 1)[1].strip().strip(b"\\\"'")
            for line in Path(".env").read_bytes().splitlines()
            if b"=" in line and b"KEY" in line.split(b"=", 1)[0]
        )
    for name, value in files.items():
        if any(s in value for s in secrets if len(s) >= 12):
            raise ValueError("Private material detected in " + name)
    files["SHA256SUMS.txt"] = (
        "".join(f"{sha(v)}  {k}\\n" for k, v in files.items())
        .replace("\\n", "\n")
        .encode()
    )
    out = Path("BIBLION-Stage20.zip")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in files.items():
            z.writestr(k, v)
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None and set(z.namelist()) == set(files)
        assert all(sha(z.read(k)) == sha(v) for k, v in files.items())
    print(len(files), sha(out.read_bytes()))


if __name__ == "__main__":
    build()
