# SPDX-License-Identifier: Apache-2.0
"""Reproduce the one-file PC-1130 input locally. No network access or checker invocation."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

PIN = "d5998bff926a5b1699957d0890698728ab9c7822"
INPUT = "4229da59f931f954e1d5a37b3cbd7eab5cbbbc62fa3f06df592639f81769d909"
OUTPUT = "21583f35d0c86178ddbbb7d522e8763228d0998e155d1d393f12283032a4f0ba"

def require(ok, why):
    if not ok:
        raise ValueError(why)

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    os.umask(0o077)
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("checkout", type=Path, help="clean v1.1.1 Git checkout")
    ap.add_argument("task", type=Path, help="authorized Challenge.lean or PC-001130 task root")
    ap.add_argument("private", type=Path, help="new directory outside repositories and task")
    a = ap.parse_args()
    repo, task, dest = (p.resolve() for p in (a.checkout, a.task, a.private))
    for parent in (repo, task if task.is_dir() else task.parent, Path(__file__).resolve().parent):
        require(not dest.is_relative_to(parent), "keep generated files private and separate")
    require(not any((p / ".git").is_file() or (p / ".git" / "HEAD").is_file() for p in dest.parents), "destination inside a checkout")
    git = ["git", "-C", str(repo)]
    require(subprocess.check_output(git + ["rev-parse", "HEAD"], text=True).strip() == PIN, "wrong commit")
    require(not subprocess.check_output(git + ["status", "--porcelain", "--untracked-files=all"]), "dirty checkout")
    subprocess.run(["sha256sum", "--quiet", "--check", "SHA256SUMS"], cwd=repo, check=True)
    if task.is_file():
        require(task.name == "Challenge.lean", "expected Challenge.lean")
        source = task
    else:
        source = task / "tests/verifier/lean/Challenge.lean"
        other = task / "environment/task/files/lean/Challenge.lean"
        require(source.is_file() and other.is_file(), "incomplete task root, pass the authorized Challenge.lean file directly")
        require(other.read_bytes() == source.read_bytes(), "challenge copies differ")
    require(sha(source) == INPUT, "wrong challenge")
    dest.mkdir(mode=0o700, parents=True, exist_ok=False)
    work = dest / "assembly"
    subprocess.run([sys.executable, "-I", str(repo / "pc1130/prepare.py"), "standalone",
                    str(source), str(work)], check=True)
    proof = work / "Solution.lean"
    require(sha(proof) == OUTPUT and proof.stat().st_size == 1012974, "unexpected generated input")
    sub = dest / "submission"
    sub.mkdir(mode=0o700)
    target = sub / proof.name
    shutil.copyfile(proof, target)
    require(sha(target) == OUTPUT and list(sub.iterdir()) == [target], "staging failed")
    print(OUTPUT + "  submission/Solution.lean")

if __name__ == "__main__":
    main()
