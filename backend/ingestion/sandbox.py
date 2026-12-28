"""Wall clock and sampled working-set limits. No claim of OS sandboxing."""

import json
import os
import subprocess
import sys
from threading import BoundedSemaphore, Thread

import psutil

from backend.ingestion.quality import Invalid, require

slots = BoundedSemaphore(2)


def run(data, kind, inspect=False, page=None):
    require(slots.acquire(timeout=1), "Parser busy. Try again later.")
    try:
        env = {
            k: v
            for k, v in os.environ.items()
            if k.upper()
            in {
                "SYSTEMROOT",
                "WINDIR",
                "PATH",
                "TEMP",
                "TMP",
                "USERPROFILE",
                "LOCALAPPDATA",
                "APPDATA",
            }
        }
        mode = str(page) if page is not None else ("inspect" if inspect else "extract")
        with subprocess.Popen(
            [sys.executable, "-E", "-s", "-m", "backend.ingestion.extract", kind, mode],
            env=env,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        ) as child:

            def guard():
                try:
                    proc = psutil.Process(child.pid)
                    while child.poll() is None:
                        if proc.memory_info().rss > 1200 * 1024**2:
                            child.kill()
                            return
                        try:
                            child.wait(timeout=0.1)
                        except subprocess.TimeoutExpired:
                            pass
                except psutil.Error:
                    return

            Thread(target=guard, daemon=True).start()
            try:
                output, _ = child.communicate(data, timeout=25 if inspect else 120)
            except subprocess.TimeoutExpired:
                child.kill()
                child.communicate()
                raise Invalid("Document processing timed out.") from None
            require(
                child.returncode == 0 and b"\nBIBLION:" in output,
                "Document processing stopped at a resource or parser error.",
            )
            answer = json.loads(output.rsplit(b"\nBIBLION:", 1)[1])
            if "error" in answer:
                raise Invalid(answer["error"])
            return answer
    finally:
        slots.release()
