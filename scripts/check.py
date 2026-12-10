#!/usr/bin/env python3
"""Repository checks, with complete ignored logs and a compact result."""
import ast
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]

def run(command, log):
    log.write("$ " + " ".join(command) + "\n"); log.flush()
    subprocess.run(command, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, check=True)

def selected(mode):
    if mode == "full":
        data = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    else:
        data = subprocess.run(["git", "diff", "--name-only", "--diff-filter=ACMR", "-z", "HEAD"], cwd=ROOT, stderr=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout
        if not data:
            data = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    data += subprocess.check_output(["git", "ls-files", "--others", "--exclude-standard", "-z"], cwd=ROOT)
    return sorted({p for p in data.decode().split("\0") if p and (ROOT / p).is_file()})

def main():
    mode = sys.argv[1]
    if mode not in {"fast", "full"}:
        raise SystemExit("expected fast or full")
    started = time.monotonic()
    logs = ROOT / ".kitchen/logs"; logs.mkdir(parents=True, exist_ok=True)
    path = logs / f"check-{mode}-{time.time_ns()}.log"
    status = 0
    with path.open("w") as log:
        try:
            files = selected(mode)
            for name in files:
                p = ROOT / name
                if p.suffix in {".md", ".py", ".yml", ".yaml"} or p.name in {"Makefile", ".gitignore", "pre-commit"}:
                    content = p.read_text()
                    if content and (not content.endswith("\n") or any(line.rstrip() != line for line in content.splitlines())):
                        raise ValueError(f"{name}: trailing whitespace or missing final newline")
                if p.suffix == ".py":
                    ast.parse(p.read_text(), filename=name)
            go = [p for p in files if p.endswith(".go")]
            if go:
                formatted = subprocess.check_output(["gofmt", "-l", *go], cwd=ROOT, text=True)
                if formatted:
                    raise ValueError("gofmt required: " + formatted)
            run(["sh", "-n", ".githooks/pre-commit"], log)
            run(["python3", "scripts/check_refs.py", "AGENTS.md", "GLOSSARY.md", "README.md", *map(str, sorted(Path("docs").rglob("*.md")))], log)
            run(["go", "vet", "./..."], log)
            run(["go", "test", "./..."], log)
            if mode == "full":
                run(["go", "build", "-o", os.devnull, "./cmd/blitz"], log)
        except (Exception, KeyboardInterrupt) as error:
            log.write(str(error) + "\n"); status = 1
    print(f"check:{mode} {'FAIL' if status else 'PASS'} ({time.monotonic()-started:.1f}s); log: {path}")
    if status and os.environ.get("CI"):
        print(path.read_text())
    return status

if __name__ == "__main__":
    os.chdir(ROOT)
    raise SystemExit(main())
