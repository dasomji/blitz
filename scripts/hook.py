#!/usr/bin/env python3
"""Check a disposable checkout of the index; never stash or rewrite user files."""
from pathlib import Path
import os
import subprocess
import tarfile
import tempfile


def snapshot():
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    os.chdir(root)
    # Chain both the default user hook and a previously configured hook directory.
    old = subprocess.run(["git", "config", "--get", "kitchen.previousHooksPath"], capture_output=True, text=True).stdout.strip()
    paths = [Path(subprocess.check_output(["git", "rev-parse", "--git-common-dir"], text=True).strip()) / "hooks/pre-commit"]
    if old:
        paths.append(Path(old) / "pre-commit")
    seen = set()
    for path in paths:
        path = path.resolve()
        if path in seen or path == (root / ".githooks/pre-commit").resolve():
            continue
        seen.add(path)
        if path.is_file() and os.access(path, os.X_OK):
            subprocess.run([str(path)], check=True)
    # write-tree fails for unresolved merges instead of validating a different tree.
    tree = subprocess.check_output(["git", "write-tree"], text=True).strip()
    with tempfile.TemporaryDirectory(prefix="kitchen-index-") as temp:
        target = Path(temp)
        env = os.environ.copy()
        for key in list(env):
            if key.startswith("GIT_"):
                env.pop(key)
        subprocess.run(["git", "clone", "--quiet", "--shared", "--no-checkout", str(root), str(target)], check=True, env=env)
        archive = target / "index.tar"
        with archive.open("wb") as output:
            subprocess.run(["git", "archive", tree], stdout=output, check=True)
        with tarfile.open(archive) as source:
            source.extractall(target, filter="data")
        archive.unlink()
        # Shared clone retains reference history; index/worktree operations
        # are read-only here. Override inherited Git paths in nested Git processes.
        subprocess.run(["git", "add", "-A"], cwd=target, check=True, env=env)
        result = subprocess.run(["python3", "scripts/check.py", "fast"], cwd=target, env=env)
        logs = root / ".kitchen/logs"; logs.mkdir(parents=True, exist_ok=True)
        for log in (target / ".kitchen/logs").glob("*"):
            dest = logs / log.name
            dest.write_bytes(log.read_bytes())
            print("Hook log:", dest)
        raise SystemExit(result.returncode)

if __name__ == "__main__":
    snapshot()
