# Advanced adapters — optional source, not a deployment

## Current gate — 2026-12-02
Community 0.4.0 privately published, Basic synthetic same-account acceptance only. Independent Advanced live execution and production trust remain HOLD. Do not bypass RUN_NOT_VALIDATED or install services as a prerequisite to Basic. [READINESS](../../READINESS.md).

> **Version/status note (2026-12-02) / Nota de vigencia:** earlier version, publication and readiness statements below are historical records of their date; [READINESS](../../READINESS.md) is authoritative. Existing security rules and test criteria remain applicable unless explicitly superseded. No historical next step is authorization.

This folder is separate from the plugin ZIP. The plugin does not execute, register or install any of these scripts.

## Reused components
- `admitir_encargo.py`: admission-only immutable claim, exact authorized origin, base and candidate lineage; uncertainty => HOLD. No executor.
- `reconciliar_publicacion.py`: persist/reconcile a publication receipt, origin fingerprint, artifact hash; no push.
- `publicar_candidato.py`: cooperative publisher with lease and durable Git receipt, rejects default branch. It does write branches; use only with separately approved exact destination, authorization and isolated checkout. The caller must enforce the approved origin, scope and permissions; these helpers are not general ACLs.
- `programar_sucesor.ps1`: Windows-only one-shot bounded recovery task, Interactive/Limited. Not installed or registered by the plugin. A one-shot recovery of an already terminal synthetic receipt was verified in a temporary Windows fixture. Require the actual consumer Windows/Scheduler gate, approved origin/repo, unique job and verified receipt before use. Do not enable by default.

The four files above are unmodified generic source components. Admission, publication, reconciliation, replay and origin mismatch are tested with temporary local Git fixtures. The PowerShell script passed an actual Windows one-shot terminal-receipt recovery test in a local-only fixture; see [VALIDATION.md](../../VALIDATION.md). Controlled process-exit tests also verified claim preservation, HOLD_AT_BASE before publication and terminal receipt recovery after a destination update, without republishing the artifact. A separate local Codex test recovered a persisted interrupted turn across App Server restart without redispatching it. None of these tests enables the live review adapter or proves automatic continuation of model generation.

## Parameterized review candidate
`ejecutar_revision.py` remains Windows-only. Its previous fixed machine name, dedicated profile path and CLI version are replaced with a separately approved local JSON policy. All equality checks, exact Git origin/branch/base, claim guard, read-only model request, bounded output, single dispatch and terminal reconciliation remain required. The candidate adds bounded local input, source allowlist, protected roots, an explicitly approved runtime executable, and durable exact request bytes before a new claim. It is not a universal security boundary. Its policy file must be controlled independently of the request and kept outside the consumer checkout. A hostname is a cooperative identity check, not hardware attestation. Do not grant authorization based only on discovery.

**Live run is intentionally disabled in the candidate CLI:** `RUN_NOT_VALIDATED`. Check mode requires the configured Windows host and a valid policy, then reconciles evidence; it does not dispatch. Do not bypass the guard by invoking Python functions directly or modifying the flag before an approved target-environment test and review. A Linux/Mac native executor may be considered separately; do not assume Windows parity. Generic Git helpers can be tested locally without Windows.

### AIWS-LOCAL-POLICY/1 — fields
Create an authorized, consumer-local JSON file with exactly these fields. Actual host, paths, origin and version must be explicitly approved and verified. Do not copy the synthetic test values as a live policy.

| Field | Value |
|---|---|
| `schema` | `AIWS-LOCAL-POLICY/1` |
| `host` | exact authorized Windows host identity (equals runtime node name and request owner) |
| `os` | `Windows` (only this adapter route) |
| `repo` | absolute approved checkout directory |
| `origin` | exact approved HTTPS GitHub origin, no embedded credentials |
| `ref` | exact approved branch ref |
| `receipts` | absolute directory outside checkout |
| `codex` | absolute approved executable |
| `profile` | absolute dedicated existing profile outside checkout, not global profile |
| `cli_version` | exact tested CLI version output |
| `sources` | explicit list of up to 8 approved relative Markdown paths |
| `protected_roots` | list of up to 32 protected existing absolute locations (never inspect their content) |

Request contract: JSON fields `job`, `origin`, `ref`, `base`, `owner`, `objective`, `sources`, `timeout_seconds`; full Git revision, matching policy, max 8 approved source files, 15–120 seconds. Store exact authorized bytes outside checkout. No credentials in either file. Do not send sensitive source content to a model unless separately authorized. `check` requires `--repo`, `--request`, `--receipts` and `--policy`; live `run` is disabled. Local receipt storage and a private consumer repository are required for real jobs, not the public distribution repository.

### Tests / Pruebas
`python -B -m unittest discover -s tests -v` from this folder, with isolated Git config and no external network. The suite creates and deletes temporary local bare Git repositories. The policy tests mock Windows and host name only for validation of inputs, not actual runtime. Result: 14/14 PASS in the original local synthetic suite and in a subsequent actual Windows Python 3.12.10 run. No model or Scheduler was invoked by that unit suite. Separate native Windows CLI guard and scheduler tests are documented in [VALIDATION.md](../../VALIDATION.md). No production executor or cross-account portability is implied.

## Portability and security boundary

The optional review candidate needs Python 3.11 or later (tomllib), Git and an eligible Windows Codex runtime. Python 3.12.10 on Windows is tested. The generic helpers use standard-library Python and Git; filesystem support for atomic receipt creation (including hard links) must be verified. No portable Scheduler implementation or Linux/macOS review executor is included. Interactive/Limited registration is not logged-off or reboot recovery.

Before any future live review approval: independently verify disjoint consumer storage, approved runtime/profile, trusted effective Git configuration and enforceable native filesystem and network permissions, including explicit exclusion of protected data; verify the child runtime inherits or enforces the intended policy. Test denial using fictional files before real data. A read-only mode prevents authorized writes within its contract but does not by itself establish the required read allowlist. Check tool/connector permissions independently. Keep receipts and policy controlled by the authorized owner; do not treat Git hashes as proof of signer identity or a historical terminal receipt as proof of the current destination state. Recheck the live ref separately when current state matters.

Use the current provider documentation for supported permissions and sandbox enforcement: https://learn.chatgpt.com/docs/permissions . If enforcement is unavailable, leave the action on HOLD. These are gates, not claims that target controls have already passed. The disabled live run guard remains unchanged.

## Native permission profile integration gate

The disabled review adapter currently uses the legacy --sandbox read-only argument. Per the current [native permissions documentation](https://learn.chatgpt.com/docs/permissions), this overrides named default_permissions rather than composing with it. The adapter must not be enabled on the assumption that adding a named profile alone enforces narrower reads.

A temporary App Server test verified a native named profile with no legacy override, effective config/read, permissionProfile/list, activePermissionProfile in thread/start, and bounded sandboxed command/exec positive and negative file probes. No model turn or live adapter dispatch occurred. See [VALIDATION.md](../../VALIDATION.md). Before a future integration, select the approved named profile, verify its effective provenance and permissions in the target runtime, keep unneeded tools disabled, and test actual end-to-end provider execution, including child permission inheritance if delegation is required. Do not use the out-of-sandbox thread/shellCommand API as evidence of sandbox enforcement. If these conditions cannot be verified, HOLD. No mandatory new adapter or production enablement is implied by this probe.

## Exclusions
No historical queue, experimental SQLite scheduler, device-specific scripts, real receipts, logs, credentials or private project references. No new daemon or orchestrator.

User-oriented preflight walkthrough: [English](../../docs/en/ADVANCED.md) · [Español](../../docs/es/AVANZADO.md). This exact adapter contract and its disabled-run guard remain authoritative.

F-3.1 alignment: [trust boundary](../../F31-TRUST-BOUNDARY.md). Existing helpers and disabled live guard unchanged. No new integration code distributed.

F-3.2: [bounded upstream Git recovery](../../F32-GIT-RECOVERY.md). Existing helpers and disabled Advanced guard unchanged.

F-3.3.b/c: [startup and permission provenance](../../F33-TRUST-PROVENANCE.md). Do not enable the disabled live route based on these upstream probes.
