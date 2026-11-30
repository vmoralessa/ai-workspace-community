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
