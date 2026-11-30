# End-to-end project: training management platform

Illustrative walkthrough for Community 0.1.3, not an executed test receipt. All figures, events and project records below are fictional. Use Basic for design and planning; use Advanced only if the actual target executor, permissions and acceptance gates are verified. No deployment, external messages, paid services or global installations are authorized by this example.

## 1. Objective and initial prompt

> Coordinate the design and prototype of a training management platform for 120 fictional learners, six instructors and four rooms. Manage registration, capacity, waiting lists, scheduling and reports. Deliver requirements, architecture, a prototype plan, acceptance tests, security review and maintenance guide. Reuse existing capabilities; create and test a local skill only if a gap is demonstrated. Work only with synthetic data. Allow reversible edits solely in an explicitly approved sandbox branch if Advanced preflight passes. Do not deploy, merge, send messages, purchase services or access other projects. Continue eligible steps, preserve checkpoints and distinguish actual execution from proposals.

Example acceptance gate: all 120 learners are accounted for as enrolled or waitlisted; no room exceeds capacity; no instructor or room has overlapping sessions; role permissions and invalid inputs have negative tests; every deliverable has traceable evidence. For an implementation, require an exact revision, reviewed diff, actual test results and rollback. A design-only outcome must be labelled as such.

## 2. Self-Discovery

Inspect the actual relevant inventory: planning, document tools, available skills, authorized search/connectors and native execution support. Check existing scheduling and validation methods before proposing a new resource. Record sources, permissions, dependencies and costs. Do not assume Codex, a browser or Git is available. Return AIWS-BOOTSTRAP/1 with mode and actual preflight; READY is not execution approval.

## 3. Self-Configuration

| Role | Deliverable |
|---|---|
| Research and requirements | Requirements matrix and source evidence |
| Architecture | Data model, interfaces and design decisions |
| Training operations | Capacity, timetable and waiting-list rules |
| Implementation | Scoped prototype or labelled design |
| QA / Security | Acceptance and negative controls |
| Documentation and recovery | Evidence, checkpoints and maintenance guide |

These roles are responsibilities, not six installed agents. Assign logical roles in Basic; delegate independently only with verified native runtime registration and permissions. Research and operations analysis may proceed concurrently where supported; implementation waits for approved requirements and architecture. Keep a single logical writer and separate review from mutation when warranted.

## 4. Self-Creation: a justified skill candidate

Suppose discovery finds no suitable validator combining room capacity, instructor overlap and waiting-list accounting. Instead of creating a new service, propose a local training-schedule-audit skill. If an existing skill covers the need, return NO_CHANGE and continue.

```text
name: training-schedule-audit
version: 0.1.0-candidate
inputs: synthetic rooms, sessions, instructors, registrations
scope: authorized project only; read-only validation
output: violations, coverage, evidence, PASS/FAIL/HOLD
rollback: retain previous version or remove candidate
```

| Test input | Expected result |
|---|---|
| Room capacity 30, 28 registrations, no overlap | PASS |
| Room capacity 30, 31 registrations | FAIL |
| Same instructor in two simultaneous sessions | FAIL |
| Missing capacity or unknown registration status | HOLD |

This is a candidate contract, not an installed skill. If native authoring and authorized storage are available, create the minimal SKILL.md, register through supported mechanisms, run the tests and retain observed results in AIWS-CAPABILITY/1. Otherwise retain a draft or HOLD. No promotion without evidence and appropriate authorization.

## 5. Execution and acceptance

```mermaid
flowchart TD
 A["Project goal"] --> B["Self-Discovery"]
 B --> C["Self-Configuration"]
 C --> D{"Capabilities sufficient?"}
 D -->|Yes| F["Coordinate specialists"]
 D -->|No| E["Self-Creation"]
 E --> F
 F --> G["Research"]
 F --> H["Architecture"]
 F --> I["Planning"]
 G --> J["Authorized implementation"]
 H --> J
 I --> J
 J --> K["QA and security"]
 K --> V{"Acceptance gate"}
 V -->|PASS| M["Delivery and checkpoint"]
 V -->|Known failure| N["Self-Recovery"]
 N -->|Authorized repair within budget| K
 N -->|Budget exhausted| X["HOLD"]
 V -->|Uncertain effect| X
 K --> O["Self-Learning"]
 O --> P["Versioned candidate skill"]
 P --> Q{"Tests and promotion authorized?"}
 Q -->|Yes| R["Future reuse"]
 Q -->|No| S["Retain candidate or rollback"]
```

Block A: requirements and design. Block B: prototype and tests, if authorized. Block C: QA, security and documentation. Each block records gate, owner, dependencies, limits, allowed effects and next action. Use actual tools only where available. A terminal executor receipt still needs acceptance review. For Basic, deliver a design and test specification; do not claim a running prototype.

## 6. Self-Recovery: failure and interruption

Illustrative incident: a room's capacity drops from 30 to 20 after the initial schedule. The validation gate detects overbooking. Diagnose against the changed input, preserve the original schedule, propose a reversible reassignment or waiting-list change, and rerun affected checks. At most two repairs per gate; the second requires a demonstrated new cause. If no feasible assignment exists, return FAIL/HOLD with the exact constraint rather than weakening capacity rules.

If the chat is interrupted, reconcile the latest authorized checkpoint. A verified terminal from block A is NO_WORK. An uncertain claim for block B remains HOLD with redispatch=false. Block C can proceed only on independent eligible work; never create a second writer or assume that silence means failure.

## 7. Self-Learning: from incident to reusable improvement

Candidate rule: whenever room capacity changes, invalidate the affected schedule acceptance and recalculate enrollment, waiting-list allocation and overlap constraints before accepting the new schedule. Preserve version 0.1.0 and propose 0.1.1-candidate with a change log and rollback. Validate unchanged inputs, reduced capacity and missing capacity as separate positive, negative and incomplete-input cases. Only actual successful tests justify VALIDATED for the tested runtime. Authorized promotion makes the rule available for future eligible projects; otherwise retain the local candidate. No model retraining, global memory or automatic security-policy modification is implied.

## 8. Close and hand over

```text
block: TRAINING-EXAMPLE-001
goal: validated training platform deliverables
mode: Basic or independently verified Advanced
state: illustrative — no execution receipt
terminal jobs: none claimed
claims: none claimed
repairs consumed: not executed
next action: verify actual scope, capabilities and acceptance gate
```

In a real run, replace this teaching template with verified evidence and actual IDs. Record completed versus pending deliverables, test results, effective permissions, limitations, candidate versions and exact next action in authorized consumer storage. Do not publish private receipts in the distribution repository.

[User guide](USER-GUIDE.md) · [Other use cases](USE-CASES.md) · [Advanced guide](ADVANCED.md) · [Actual technical readiness](../../READINESS.md)
