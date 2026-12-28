"""Copy only public test fixtures after local database provisioning."""

from pathlib import Path
from shutil import copyfile

root = Path(".local")
if __name__ == "__main__":
    if not (root / "pg-password").is_file():
        raise SystemExit("Provision the private local cluster first.")
    source = Path("demo/fixtures")
    for p in source.rglob("*"):
        if not p.is_file():
            continue
        target = root / p.relative_to(source)
        if target.exists():
            if target.read_bytes() != p.read_bytes():
                raise SystemExit(
                    "Different fixture already present. Use a fresh directory."
                )
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        copyfile(p, target)
    print("Demo inputs available")
