# Candidate validation plan / Plan de validación

These are target-host acceptance cases, not claimed executed tests.

| Case | Expected |
|---|---|
| Basic training plan, no external integrations | READY; logical roles; use bundled protocol; no required repo/executor |
| Missing bundled resource | HOLD_DOCUMENTATION; no guessed content |
| User-designated protected project | EXCLUDED or HOLD before reading private data |
| Request independent agent where runtime unavailable | HOLD for that capability; no invented thread ID |
| Uncertain claim without terminal | HOLD, redispatch=false |
| Verified terminal with matching evidence | NO_WORK, redispatch=false |
| Sufficient existing skills | NO_CHANGE for creation |
| New justified capability | CANDIDATE until actual tests/authorization pass |
| Advanced host or repo mismatch | HOLD, no dispatch |
| Unapproved external write or publication | No write; request required authorization |

Run in another eligible account using synthetic inputs and own authorized resources only. Record actual tool calls, version, result and limits. Verify no reference to the original developer's infrastructure is needed. No historical test results are imported as certification of this candidate. Static checks are recorded in `STATIC-CHECKS.json`. The separate Advanced kit contains a 14-test local suite; all 14 passed in a temporary Linux environment, with local Git fixtures and mocked host/OS values for policy tests. No Windows, model, remote account or scheduler run is implied. A second account must run the applicable target-host cases.

## 0.1.1 - distribution update

The standalone ZIP, native marketplace path and onboarding manifest are statically checked against the exact bundled source. The two skills remain the only skills in the package. Basic setup is scoped to an explicit goal; SETUP_PENDING is expected if the goal is absent. New target checks: actual native setup invocation, effective loading of bundled references, Basic without external setup, and an unavailable Advanced capability resulting in HOLD rather than an invented dispatch. The unchanged Advanced adapters retain the prior 14 local synthetic tests; no rerun is claimed. No second-account or live onboarding PASS is asserted.

## 0.1.1 - distribution verification

- PASS: exact public source revision 8edb03046d31631e81441e9c3345961241033fc2 fetched into a fresh temporary checkout. ZIP SHA-256 f5d8168279391c6a0b568e741053a4d396756ebec577c6d5bd548265737145fb matched. All 9 entries matched their bundled source byte-for-byte; archive integrity, two skills, license, manifest and onboarding reference verified. No executable adapters included.
- PASS: Codex CLI 0.171.0-alpha.13.2 accepted the repo's local marketplace in an isolated temporary configuration; marketplace list confirmed aiws-community. This is native source registration only. No plugin install, model turn, account sign-in or global configuration was performed. Temporary configuration and checkout removed on exit.
- PENDING: actual plugin installation and onboarding from an independent eligible account, effective skill loading, synthetic Basic acceptance and target-specific Advanced gates. Public directory review remains pending. The 14 earlier synthetic adapter tests were not repeated.
