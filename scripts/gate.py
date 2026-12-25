"""Phase gates as runnable checks. python scripts/gate.py 1"""
import datetime
import pathlib
import re
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).parent.parent


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def sarvam_live() -> str:
    r = subprocess.run([sys.executable, "sarvam_check.py"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, "sarvam_check.py failed:\n" + r.stdout[-600:]
    return "all five Sarvam calls pass"


def repo_public_and_pushed_today() -> str:
    url = git("remote", "get-url", "origin")
    assert url, "no git remote named origin"
    m = re.search(r"github\.com[:/](.+?)(?:\.git)?$", url)
    assert m, f"origin is not a GitHub repo: {url}"
    remote = git("ls-remote", "origin", "refs/heads/main").split("\t")[0]
    assert remote and remote == git("rev-parse", "HEAD"), "HEAD is not pushed to origin/main"
    today = datetime.datetime.now().astimezone().date().isoformat()
    assert git("log", "-1", "--format=%cd", "--date=short") == today, "latest commit is not from today"
    with urllib.request.urlopen(f"https://github.com/{m.group(1)}", timeout=20) as r:  # no login: 200 only if public
        assert r.status == 200
    return f"public, pushed today: {m.group(1)}"


def readme_three_lines() -> str:
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    intro = [s for s in re.split(r"(?<=[.?!])\s+", text.split("\n## ")[0].split("\n", 1)[1].strip()) if s]
    assert 1 <= len(intro) <= 5 and "Sarvam" in text, "README intro should say what this is in a few lines"
    return f"README intro is {len(intro)} sentences"


GATES = {"1": [sarvam_live, repo_public_and_pushed_today, readme_three_lines]}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    failed = 0
    for check in GATES[sys.argv[1] if len(sys.argv) > 1 else "1"]:
        try:
            print(f"ok    {check.__name__}: {check()}")
        except Exception as e:
            failed += 1
            print(f"FAIL  {check.__name__}: {str(e)[:700]}")
    sys.exit(1 if failed else 0)
