"""Admission-only Git claim. Never launches an executor or releases a claim."""
import json
import re
import subprocess

from reconciliar_publicacion import git, require_commit


def admit(repo, expected_origin, job, base_ref, base, candidate):
    """Return ADMITTED only for a newly confirmed immutable claim.

    The caller supplies the authorized repository, base and unique empty claim
    commit. HOLD always means reconcile, never dispatch or retry automatically.
    """
    def hold(reason):
        return {"status": "HOLD", "reason": reason}

    if not isinstance(job, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", job):
        return hold("INVALID_JOB")
    if not isinstance(base_ref, str) or not base_ref.startswith("refs/heads/"):
        return hold("INVALID_BASE_REF")
    if base_ref.startswith(("refs/heads/aiws-claims/", "refs/heads/aiws-results/",
                            "refs/heads/aiws-receipts/")):
        return hold("INVALID_BASE_REF")
    ref = "refs/heads/aiws-claims/" + job
    try:
        def g(*args):
            return git(repo, "-c", "credential.interactive=never", *args)

        if not expected_origin or any(
            g("remote", "get-url", *opts, "origin").decode().splitlines() != [expected_origin]
            for opts in (("--all",), ("--push", "--all"))
        ):
            return hold("ORIGIN_MISMATCH")
        g("check-ref-format", base_ref)
        require_commit(repo, base)
        require_commit(repo, candidate)
        parents = g("rev-list", "--parents", "-n", "1", candidate).decode().split()
        if parents != [candidate, base]:
            return hold("INVALID_PARENT")
        if g("rev-parse", candidate + "^{tree}") != g("rev-parse", base + "^{tree}"):
            return hold("NONEMPTY_CLAIM")
        record = json.loads(g("log", "-1", "--format=%B", candidate))
        if (not isinstance(record, dict) or record.get("job") != job
                or record.get("base") != base or record.get("status") != "CLAIMED"
                or not isinstance(record.get("nonce"), str) or not record["nonce"]
                or not isinstance(record.get("owner"), str) or not record["owner"]):
            return hold("INVALID_CLAIM")
        expected_base = f"{base}\t{base_ref}".encode()
        if g("ls-remote", "--refs", "origin", base_ref).strip() != expected_base:
            return hold("BASE_MOVED")
        if g("ls-remote", "--refs", "origin", ref).strip():
            return hold("CLAIM_EXISTS")
        output = g("-c", "remote.origin.mirror=false", "push", "--porcelain",
                   "--no-follow-tags", "--recurse-submodules=no",
                   f"--force-with-lease={ref}:", "origin", f"{candidate}:{ref}")
        rows = [line.split(b"\t") for line in output.splitlines() if b"\t" in line]
        if (len(rows) != 1 or len(rows[0]) != 3 or rows[0][0] != b"*"
                or rows[0][1] != f"{candidate}:{ref}".encode()):
            return hold("NO_NEW_CREATION")
        if g("ls-remote", "--refs", "origin", ref).strip() != f"{candidate}\t{ref}".encode():
            return hold("CLAIM_UNCONFIRMED")
        if g("ls-remote", "--refs", "origin", base_ref).strip() != expected_base:
            return hold("BASE_MOVED_AFTER_CLAIM")
        return {"status": "ADMITTED", "ref": ref, "claim": candidate, "base": base}
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError):
        return hold("UNCONFIRMED")
