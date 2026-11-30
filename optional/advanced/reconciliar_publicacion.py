"""Persist and reconcile a Git publication receipt. This tool never pushes."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", repo, *args], check=True, capture_output=True, timeout=20,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
    ).stdout


def write_receipt(path, receipt, *, create=False):
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as temporary:
        staging = Path(temporary.name)
    try:
        with staging.open("w", encoding="utf-8") as handle:
            json.dump(receipt, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        if create:
            os.link(staging, path)
        else:
            staging.replace(path)
    finally:
        staging.unlink(missing_ok=True)
    if os.name == "posix":
        directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)


def require_commit(repo, sha):
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", sha):
        raise ValueError("Use a full Git object ID")
    if git(repo, "cat-file", "-t", sha).strip() != b"commit":
        raise ValueError("Expected a commit")


def artifact_hash(repo, candidate, artifact):
    return hashlib.sha256(git(repo, "cat-file", "blob", f"{candidate}:{artifact}")).hexdigest()


def origin_fingerprint(repo):
    read = git(repo, "remote", "get-url", "--all", "origin").decode().splitlines()
    write = git(repo, "remote", "get-url", "--push", "--all", "origin").decode().splitlines()
    if len(read) != 1 or not read[0] or read != write:
        raise ValueError("Origin must have one matching read and push URL")
    return hashlib.sha256(read[0].encode()).hexdigest()


def prepare(args):
    require_commit(args.repo, args.base)
    require_commit(args.repo, args.candidate)
    if git(args.repo, "rev-parse", f"{args.candidate}^").decode().strip() != args.base:
        raise ValueError("Candidate must have the expected first parent")
    if not args.ref.startswith("refs/heads/"):
        raise ValueError("Use a full branch ref")
    git(args.repo, "check-ref-format", args.ref)
    receipt = {
        "id": args.job, "origin_sha256": origin_fingerprint(args.repo), "ref": args.ref,
        "base": args.base, "candidate": args.candidate, "artifact": args.artifact,
        "sha256": artifact_hash(args.repo, args.candidate, args.artifact),
        "status": "PREPARED",
    }
    write_receipt(args.receipt, receipt, create=True)
    return receipt


def reconcile(args):
    receipt = json.loads(args.receipt.read_text(encoding="utf-8"))
    observed = None
    decision = "HOLD_REMOTE_UNVERIFIED"
    try:
        if origin_fingerprint(args.repo) != receipt["origin_sha256"]:
            raise ValueError("Receipt origin does not match")
        ref = receipt["ref"]
        if not ref.startswith("refs/heads/"):
            raise ValueError("Receipt ref is not a branch")
        git(args.repo, "check-ref-format", ref)
        output = git(args.repo, "ls-remote", "--exit-code", "--refs", "origin", ref)
        observed, returned_ref = output.decode().strip().split("\t")
        if returned_ref != ref or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", observed):
            raise ValueError("Unexpected remote response")
        if observed == receipt["candidate"]:
            require_commit(args.repo, observed)
            if artifact_hash(args.repo, observed, receipt["artifact"]) == receipt["sha256"]:
                decision = "PUBLISHED"
            else:
                decision = "HOLD_ARTIFACT_MISMATCH"
        elif observed == receipt["base"]:
            decision = "HOLD_AT_BASE"
        else:
            decision = "HOLD_REF_MOVED"
            try:
                git(args.repo, "merge-base", "--is-ancestor", receipt["candidate"], observed)
            except (subprocess.SubprocessError, OSError):
                pass
            else:
                decision = "HOLD_CANDIDATE_IN_HISTORY"
    except (ValueError, subprocess.SubprocessError, OSError):
        pass
    receipt.update(
        status=decision, observed=observed,
        observed_at=datetime.now(timezone.utc).isoformat(),
    )
    write_receipt(args.receipt, receipt)
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--receipt", required=True, type=Path)
    commands = parser.add_subparsers(dest="command", required=True)
    preparation = commands.add_parser("prepare")
    for name in ("job", "ref", "base", "candidate", "artifact"):
        preparation.add_argument(f"--{name}", required=True)
    preparation.set_defaults(action=prepare)
    commands.add_parser("reconcile").set_defaults(action=reconcile)
    args = parser.parse_args()
    try:
        result = args.action(args)
    except (ValueError, KeyError, subprocess.SubprocessError, OSError) as error:
        parser.exit(2, f"Receipt operation failed ({type(error).__name__}).\n")
    print(json.dumps({"status": result["status"], "observed": result.get("observed")}))
    return 0 if result["status"] in {"PREPARED", "PUBLISHED"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
