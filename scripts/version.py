#!/usr/bin/env python3
"""Pre-render step: write _variables.yml from git so the cover shows
which revision of the book is being displayed."""
import subprocess
from pathlib import Path


def git(*args):
    try:
        result = subprocess.run(["git", *args], capture_output=True,
                                text=True, check=True)
        return result.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""


# On a tag:            v4.1
# 3 commits after it:  v4.1-3-g1a2b3c4
# Uncommitted edits:   ...-dirty  (local builds only)
# No tags at all:      the short commit hash
revision = git("describe", "--tags", "--always", "--dirty") or "unknown"
date = git("log", "-1", "--format=%cs") or "unknown"

Path("_variables.yml").write_text(
    f'revision: "{revision}"\nrevision-date: "{date}"\n',
    encoding="utf-8",
)
print(f"Book revision: {revision} ({date})")
