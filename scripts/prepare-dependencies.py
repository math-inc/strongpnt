#!/usr/bin/env python3
"""Configure Mathlib's conventional upstream remote without changing its sources.

Run after installing Lean, and again after deleting .lake or updating dependencies.
"""

import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
MATHLIB_URL = "https://github.com/leanprover-community/mathlib4.git"


def git(directory, *args):
    return subprocess.check_output(
        ["git", "-C", str(directory), *args], encoding="utf-8"
    ).strip()


def prepare(root):
    manifest = json.loads((root / "lake-manifest.json").read_text(encoding="utf-8"))
    package_dir = root / manifest["packagesDir"]
    mathlib_dir = package_dir / "mathlib"

    # Add upstream while retaining origin, which Lake uses to manage this dependency.
    remotes = git(mathlib_dir, "remote").splitlines()
    if "upstream" in remotes:
        url = git(mathlib_dir, "remote", "get-url", "upstream")
        canonical = url.rstrip("/").removesuffix(".git")
        if canonical not in (
            MATHLIB_URL.removesuffix(".git"),
            "git@github.com:leanprover-community/mathlib4",
            "ssh://git@github.com/leanprover-community/mathlib4",
        ):
            raise RuntimeError("Mathlib upstream already points elsewhere; refusing to change it")
    else:
        git(mathlib_dir, "remote", "add", "upstream", MATHLIB_URL)

    print("Prepared Mathlib upstream remote")


if __name__ == "__main__":
    # Materialize the locked packages without building the theorem library or updating pins.
    subprocess.run(["lake", "env", "lean", "--version"], cwd=ROOT, check=True)
    prepare(ROOT)
