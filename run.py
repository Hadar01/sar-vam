"""Runs Claude Code on Ghar Sarthi, one phase per fresh session.

python run.py              up to 2 sessions, stops when STATE.md says WAITING or DONE
python run.py --budget 15  change the estimated-dollar cap per session
"""
import argparse
import datetime
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent


def status() -> str:
    m = re.search(r"^STATUS:\s*(\w+)", (ROOT / "STATE.md").read_text(encoding="utf-8"), re.M)
    return m.group(1).upper() if m else "UNKNOWN"


def head() -> str:
    r = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    return r.stdout.strip()


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--sessions", type=int, default=2)
    p.add_argument("--budget", type=float, default=10)
    p.add_argument("--model", default="fable")
    p.add_argument("--effort", default="medium")
    a = p.parse_args()

    claude = shutil.which("claude")
    if not claude:
        print("Claude Code isn't on PATH.")
        return 1
    if status() == "DONE":
        print("STATE.md says DONE.")
        return 0

    prompt = (ROOT / "PROMPT.md").read_text(encoding="utf-8")
    (ROOT / "runs").mkdir(exist_ok=True)
    for n in range(1, a.sessions + 1):
        before = head()
        print(f"Session {n} started {datetime.datetime.now():%H:%M}")
        r = subprocess.run(
            [claude, "-p", "--model", a.model, "--effort", a.effort, "--max-turns", "120",
             "--max-budget-usd", str(a.budget), "--permission-mode", "acceptEdits"],
            input=prompt, cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
        )
        log = ROOT / "runs" / f"{datetime.datetime.now():%m%d-%H%M}.txt"
        log.write_text((r.stdout or "") + (r.stderr or ""), encoding="utf-8")
        print((r.stdout or r.stderr or "").strip()[-1500:])
        if r.returncode != 0:
            print(f"Stopped: Claude Code exited with {r.returncode}. Log: {log}")
            return r.returncode
        if status() != "READY":
            print(f"Stopped: STATUS is {status()}. Check NEEDS_ME in STATE.md.")
            return 0
        if head() == before:
            print("Stopped: that session made no commit, so another would likely waste tokens.")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
