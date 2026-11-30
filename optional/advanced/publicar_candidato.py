"""Publish one prepared candidate and preserve its receipt in Git."""

import argparse
import json
from pathlib import Path
import re
import subprocess

from reconciliar_publicacion import artifact_hash, git, origin_fingerprint, prepare, reconcile, write_receipt


RECEIPT_PREFIX = "refs/heads/aiws-receipts/"


def push_expected(repo, ref, expected, commit):
    # A lease binds the server-side update to the expected old value.
    # The caller restricts the operation to creation or a direct child.
    git(
        repo, "-c", "remote.origin.mirror=false", "push", "--no-follow-tags",
        "--recurse-submodules=no", f"--force-with-lease={ref}:{expected}",
        "origin", f"{commit}:{ref}",
    )


def push_receipt(repo, registry, expected, commit):
    try:
        push_expected(repo, registry, expected, commit)
    except (subprocess.SubprocessError, OSError):
        # The remote may have accepted the commit before the connection failed.
        pass
    expected_tip = f"{commit}\t{registry}".encode()
    actual_tip = git(repo, "ls-remote", "--exit-code", "--refs", "origin", registry)
    if actual_tip.strip() != expected_tip:
        raise ValueError("Shared receipt was not confirmed")


def receipt_ref(job):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", job):
        raise ValueError("Invalid job ID")
    return RECEIPT_PREFIX + job


def publish(args):
    registry = receipt_ref(args.job)
    if not args.ref.startswith("refs/heads/") or args.ref.startswith(RECEIPT_PREFIX):
        raise ValueError("Expected a destination branch outside the receipt namespace")
    git(args.repo, "check-ref-format", args.ref)
    lines = git(
        args.repo, "ls-remote", "--symref", "origin", "HEAD", args.ref, registry
    ).decode().splitlines()
    default = next((line[5:-5] for line in lines if line.startswith("ref: ")
                    and line.endswith("\tHEAD")), None)
    if default is None or args.ref in {default, "refs/heads/main", "refs/heads/master"}:
        raise ValueError("Destination must differ from the verified default branch")
    if any(line.endswith("\t" + registry) for line in lines):
        raise ValueError("A shared receipt already exists for this job")
    if f"{args.base}\t{args.ref}" not in lines:
        raise ValueError("Destination is not at the expected base")

    receipt = prepare(args)
    # Pin the candidate as a parent so recovery does not depend on the publisher's
    # checkout, even if the process stops before sending the candidate itself.
    tree = git(args.repo, "rev-parse", f"{args.candidate}^{{tree}}").decode().strip()
    registry_commit = git(
        args.repo, "commit-tree", tree, "-p", args.candidate,
        "-m", json.dumps(receipt, ensure_ascii=True, sort_keys=True),
    ).decode().strip()
    push_receipt(args.repo, registry, "", registry_commit)

    try:
        push_expected(args.repo, args.ref, args.base, args.candidate)
    except (subprocess.SubprocessError, OSError):
        # A transport failure can happen after acceptance. Observe before deciding.
        pass
    return finish(args, registry, registry_commit)


def finish(args, registry, prepared_commit):
    result = reconcile(args)
    receipt_tip = prepared_commit
    if result["status"] == "PUBLISHED":
        tree = git(args.repo, "rev-parse", f"{prepared_commit}^{{tree}}").decode().strip()
        receipt_tip = git(
            args.repo, "commit-tree", tree, "-p", prepared_commit,
            "-m", json.dumps(result, ensure_ascii=True, sort_keys=True),
        ).decode().strip()
        push_receipt(args.repo, registry, prepared_commit, receipt_tip)
    return {"registry": registry, "receipt_commit": receipt_tip,
            "status": result["status"], "observed": result["observed"]}


def read_receipt(repo, commit):
    return json.loads(git(repo, "log", "-1", "--format=%B", commit))


def resume(args):
    registry = receipt_ref(args.job)
    fingerprint = origin_fingerprint(args.repo)
    git(args.repo, "fetch", "--no-tags", "--no-recurse-submodules", "origin", registry)
    tip = git(args.repo, "rev-parse", "FETCH_HEAD").decode().strip()
    record = read_receipt(args.repo, tip)

    prepared_commit = tip
    if record["status"] == "PUBLISHED":
        prepared_commit = git(args.repo, "rev-parse", f"{tip}^").decode().strip()
    prepared = read_receipt(args.repo, prepared_commit)
    candidate = git(args.repo, "rev-parse", f"{prepared_commit}^").decode().strip()
    base = git(args.repo, "rev-parse", f"{candidate}^").decode().strip()
    if (prepared["status"] != "PREPARED" or prepared["id"] != args.job
            or prepared["origin_sha256"] != fingerprint
            or prepared["candidate"] != candidate or prepared["base"] != base
            or not prepared["ref"].startswith("refs/heads/")
            or prepared["ref"].startswith(RECEIPT_PREFIX)):
        raise ValueError("Invalid shared receipt")
    if artifact_hash(args.repo, candidate, prepared["artifact"]) != prepared["sha256"]:
        raise ValueError("Shared receipt artifact hash does not match candidate")
    if record["status"] == "PUBLISHED":
        if (record["observed"] != candidate
                or any(record[key] != value for key, value in prepared.items()
                       if key != "status")):
            raise ValueError("Invalid terminal receipt")
        write_receipt(args.receipt, record, create=True)
        return {"registry": registry, "receipt_commit": tip,
                "status": "PUBLISHED", "observed": candidate}

    write_receipt(args.receipt, prepared, create=True)
    return finish(args, registry, prepared_commit)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("repo", "job"):
        parser.add_argument(f"--{field}", required=True)
    publication_fields = ("ref", "base", "candidate", "artifact")
    for field in publication_fields:
        parser.add_argument(f"--{field}")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    supplied = [getattr(args, field) is not None for field in publication_fields]
    if args.resume and any(supplied):
        parser.error("--resume only accepts the repository, job ID and receipt path")
    if not args.resume and not all(supplied):
        parser.error("Publication requires --ref, --base, --candidate and --artifact")
    try:
        result = resume(args) if args.resume else publish(args)
    except (ValueError, KeyError, TypeError, subprocess.SubprocessError, OSError) as error:
        parser.exit(2, f"Publication stopped ({type(error).__name__}).\n")
    print(json.dumps(result))
    return 0 if result["status"] == "PUBLISHED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
