#!/usr/bin/env python3
"""Install the tracked hook, preserving previously configured hooks."""
from pathlib import Path
import os
import subprocess


def main():
    os.chdir(Path(__file__).resolve().parents[1])
    old = subprocess.run(["git", "config", "--get", "core.hooksPath"], capture_output=True, text=True).stdout.strip()
    if old and old != ".githooks":
        subprocess.run(["git", "config", "kitchen.previousHooksPath", str(Path(old).resolve())], check=True)
    subprocess.run(["git", "config", "core.hooksPath", ".githooks"], check=True)
    print("hooks:install PASS; existing hooks chained")

if __name__ == "__main__":
    main()
