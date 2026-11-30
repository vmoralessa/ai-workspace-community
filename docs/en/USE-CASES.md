# Use cases and prompt library

Fictional practice scenarios, not completed tests. Explicitly select the plugin in an authorized project. Replace synthetic inputs only after defining scope and permissions.

**Featured walkthrough:** [end-to-end training platform](END-TO-END.md), including the five capabilities, skill creation and evolution, coordination, failure recovery and continuity.

## 1. Training and events

**Prompt**

> Organize a fictional workshop for 24 people with two rooms of capacity 12. Produce a timetable, staffing and capacity checks. Then reduce one room to 8. No bookings.

**Workflow and tools:** Basic; planning and QA roles. Check capacity and instructor overlap; revise groups or flag infeasibility.

**Acceptance criteria:** All attendees covered; no room over capacity; no simultaneous assignment of one instructor.

## 2. Travel planning

**Prompt**

> Compare three destinations for a fictional family, budget 900 EUR, three nights. Separate verified quotes from estimates. No bookings or payments.

**Workflow and tools:** Basic with authorized search when available; research, itinerary and budget roles. Check dates, availability and total costs.

**Acceptance criteria:** Comparable totals, source dates, exclusions and uncertainty; no transaction.

## 3. Research and learning

**Prompt**

> Prepare an evidence-based brief on a topic using only approved sources. Compare disagreements and mark unsupported claims. Produce a study outline.

**Workflow and tools:** Basic; researcher, editor and logical reviewer. Retrieve sources before synthesis; review citations.

**Acceptance criteria:** Claims traceable to sources; contradictions retained; no invented citations.

## 4. Document management

**Prompt**

> Design a folder structure and naming convention for 20 fictional documents. Find duplicates and propose a migration preview. Do not move real files.

**Workflow and tools:** Basic; taxonomy, editorial QA. Use an authorized file connector only if required; propose changes before effects.

**Acceptance criteria:** Every item classified, duplicates identified, mapping reversible; zero real mutations.

## 5. Software and vibe coding

**Prompt**

> Analyze an authorized sandbox repository. Plan a small feature, acceptance tests and rollback. Read the exact revision first. Do not merge or deploy.

**Workflow and tools:** Basic for design; Advanced only for verified scoped implementation. Architecture, developer and QA; independent review only if demonstrated.

**Acceptance criteria:** Exact revision, reviewed diff if editing is authorized, positive/negative tests, no deployment.

## 6. Systems and DevOps

**Prompt**

> Diagnose a fictional service outage from supplied logs. Start read-only; identify evidence, propose a reversible fix and health checks. No restart or infrastructure changes.

**Workflow and tools:** Basic diagnosis; Advanced only after target authorization, actual access and rollback checks. Operations and security roles.

**Acceptance criteria:** Cause distinguished from hypothesis; bounded checks; no unauthorized action.

## 7. Create a reusable capability

**Prompt**

> Find a skill to review editorial checklists. Reuse it if suitable; otherwise design the smallest local candidate with positive, negative and missing-input tests.

**Workflow and tools:** Discover actual inventory; configure a logical role before creating anything; record candidate and rollback. Register only if the host and scope permit.

**Acceptance criteria:** NO_CHANGE if reuse suffices; otherwise CANDIDATE/VALIDATED/HOLD with real evidence.

## 8. Interrupted work

**Prompt**

> Recover fictional block A: task A1 has a verified terminal, A2 has an uncertain claim, A3 depends on A2. Audit before doing anything; do not redispatch.

**Workflow and tools:** Continuity audit; preserve A1, HOLD A2, leave A3 blocked. Read only the relevant checkpoint and receipts.

**Acceptance criteria:** NO_WORK for A1, HOLD for A2, no duplicate execution; precise next read-only action.

## Adapt to your project

Define goal, deliverable, sources, allowed/forbidden actions, limits and acceptance criteria. The coordinator chooses roles by need; eight persistent agents are not required. If a critical capability cannot be verified, return HOLD. See [guide](USER-GUIDE.md), [architecture](ARCHITECTURE.md) and [actual readiness](../../READINESS.md).
