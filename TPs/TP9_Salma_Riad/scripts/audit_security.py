"""Contrôles locaux de secrets, sans afficher de valeur sensible."""
import ast
import json
import os
import re
import subprocess
from pathlib import Path

from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parents[1]
REPO = next(parent for parent in ROOT.parents if (parent / ".git").exists())
PREFIX = ROOT.relative_to(REPO).as_posix()
WORKFLOW = ".github/workflows/tp9-salma-riad.yml"


def git(*args):
    return subprocess.check_output(["git", "-C", str(REPO), *args])


def main():
    values = dotenv_values(Path(os.getenv("MAINTAI_SECRET_ENV_FILE", ROOT / ".env")))
    secrets = [values[name].encode() for name in ("MAINTAI_API_KEY", "MAINTAI_ADMIN_KEY")]
    paths = git("ls-files", "-z", "--", PREFIX, WORKFLOW).decode().strip("\0").split("\0")
    patterns = [rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
                rb"gh[pousr]_[A-Za-z0-9]{30,}", rb"AKIA[A-Z0-9]{16}",
                rb"(?m)^MAINTAI_(?:API|ADMIN)_KEY=[A-Za-z0-9_-]{32,}"]
    hits, forbidden, parsed = [], [], 0
    for name in paths:
        if not name:
            continue
        path = Path(name)
        if (path.name == ".env" or (path.name.startswith(".env.") and path.name != ".env.example")
                or path.suffix in {".tmp", ".log", ".pyc"} or any(part in {".git", ".venv", "index", "logs", "mlruns", "__pycache__", ".pytest_cache", ".ruff_cache"}
                                       for part in path.parts)):
            forbidden.append(name)
        data = git("show", ":" + name)
        if any(secret in data for secret in secrets) or any(re.search(pattern, data) for pattern in patterns):
            hits.append(name)
        if name.endswith(".py"):
            ast.parse((REPO / name).read_text(encoding="utf-8"), filename=name)
            parsed += 1
    commits = git("rev-list", "--all", "--", PREFIX, WORKFLOW).decode().splitlines()
    history_hits = []
    for commit in commits:
        for name in git("ls-tree", "-r", "--name-only", commit, "--", PREFIX, WORKFLOW).decode().splitlines():
            data = git("show", commit + ":" + name)
            if any(secret in data for secret in secrets) or any(re.search(pattern, data) for pattern in patterns):
                history_hits.append({"commit": commit, "path": name})
    log_hits = []
    for path in (ROOT / "logs").glob("*"):
        if path.is_file() and any(secret in path.read_bytes() for secret in secrets):
            log_hits.append(path.name)
    checks = [f"{PREFIX}/{suffix}" for suffix in (".env", ".venv/test", "index/test", ".ruff_cache/test",
                                                          "logs/test", "mlruns/test", "session.tmp")]
    ignored = {name: subprocess.run(["git", "-C", str(REPO), "check-ignore", "-q", name], check=False).returncode == 0
               for name in checks}
    result = {"staged_files": len(paths), "python_files_parsed": parsed,
              "active_keys_present_distinct": bool(secrets[0] and secrets[1] and secrets[0] != secrets[1]),
              "staged_secret_hits": hits, "forbidden_tracked_paths": forbidden,
              "history_commits_scanned": len(commits), "history_secret_hits": history_hits,
              "log_secret_hits": log_hits, "ignored": ignored,
              "scope": "TP9 folder and dedicated workflow only; active keys and common signatures. Other students are outside this audit scope."}
    (ROOT / "docs/mesures/audit-securite-publication.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result))
    assert not (hits or forbidden or history_hits or log_hits)
    assert all(ignored.values())


if __name__ == "__main__":
    main()
