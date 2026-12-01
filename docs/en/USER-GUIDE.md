# User guide — AI Workspace Community

See [features and architecture](../../FEATURES.md) and [current readiness](../../READINESS.md) before choosing Basic or Advanced.

[Installation](INSTALLATION.md) · [Protocol](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/PROTOCOL.md) · [Catalogue](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/CATALOGUE.md)

## 1. What it is

AI Workspace Community is an adaptive coordination methodology packaged as a skills-only plugin. It receives a goal and organizes work using actual available capabilities. Use it for training, research, travel, documentation, planning, software development and systems administration. It is not a new AI model, unrestricted desktop controller or permanent execution engine.

The coordinator is the main point of contact. Roles may be logical specializations within Chat or independent agents when an authorized runtime supports verified execution. A role name does not prove a separate agent exists. Skills define reusable procedures; plugins bundle capabilities; apps or MCP provide tools under their own permissions. The plugin installs no servers and grants no permissions.

## 2. Architecture and workflow

```text
Authorized goal
  -> preflight (sources, scope, permissions, capabilities)
  -> adaptive Basic / Advanced selection
  -> coordination of roles and tasks
  -> execution with actual available tools
  -> validation, learning or recovery
  -> receipt, checkpoint and next step
```

Basic uses Chat and existing authorized capabilities. Advanced adds runtimes, repositories, profiles and tools only when justified and validated for the target. There is no universal mode granting all actions.

Native First prefers native capabilities; Minimum Development means configure before developing.

| Stage | Expected result |
|---|---|
| Self-Discovery | Needs, actual inventory, dependencies and acceptance |
| Self-Configuration | Roles, tools, inputs, outputs and owners |
| Self-Creation | Reuse first; create a candidate only for a justified gap |
| Self-Learning | Versioned and validated rule or procedure |
| Self-Recovery | Diagnosis, reconciliation and authorized reversible repair |
| Validation | Applicable positive, negative and failure evidence |

Learning updates governed rules and procedures. It does not retrain models, provide universal memory or authorize self-modification of security policy.

## 3. Start a project

1. Select the plugin in an authorized chat. Define the goal and deliverable rather than each specialist.
2. State essential constraints: sources, scope, permissions, budget and forbidden actions. Identify the governing guide and state for existing projects. Do not grant unrelated or protected project access by default.
3. Review AIWS-BOOTSTRAP/1: project, goal, verified sources, mode, roles, tools, permissions, limits and next action.
4. READY permits continuation only within existing authorization; sensitive changes or costs still need appropriate approval. HOLD calls for a specific missing prerequisite or permitted alternative.
5. Review outcomes and evidence; retain a compact checkpoint in the authorized project.

Example prompt:

> Start this project with AI Workspace. Goal: organize documentation for a fictional team. Deliverable: structure, naming convention and review plan. Use synthetic data, do not modify real files, and reuse existing capabilities. Validate the output and record where to continue.

## 4. Practical examples

**Training:** “Organize two 60-minute workshops for 24 fictional attendees, two rooms of capacity 12 and two instructors. Check capacity, coverage and overlaps. Then reduce one room to 8 seats and revise the plan. Do not book anything.” Expected: planning, verification and constraint recovery without persistent agents.

**Software:** “Analyze an authorized software project. Propose the smallest sufficient team and acceptance criteria; verify actual tools, branch and revision before editing. Do not install services or merge.” Expected: plan and, only when authorized and verified, an advanced execution route. Codex is not mandatory if Chat is sufficient.

**New capability:** “Check whether an existing skill can review an editorial procedure. If a necessary gap exists, prepare a local candidate with positive and negative tests and rollback.” Expected: NO_CHANGE when reuse suffices, otherwise AIWS-CAPABILITY/1 with CANDIDATE/VALIDATED/HOLD and actual evidence.

**Recovery:** “A task has a claim but no verified terminal receipt. Audit continuity without relaunching it.” Expected: HOLD, redispatch=false and the specific read-only reconciliation needed. A verified terminal with matching lineage and hash implies NO_WORK, not a new dispatch.

These are synthetic suggested workflows, not completed tests in another account.

## 5. Advanced mode and agents

Read the [Advanced preflight](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/ADVANCED.md) and [optional adapter guide](../../optional/advanced/README.md). Verify environment identity, executor/version, exact origin and revision, dedicated profile, permissions, allowed tools, limits and rollback. Use your own private operational records and checkpoints, never the public distribution repository.

The optional auditor profile must be registered and tested in the target runtime before claiming independent execution. A profile or working directory is not a sandbox. Git adapters have synthetic Linux and Windows tests; the Scheduler passed a bounded one-shot recovery of a synthetic terminal receipt on Windows. The Community review adapter's live run remains disabled. See [current technical readiness](../../READINESS.md). Do not bypass these guards. There is no automatic tool installation or 24/7 guarantee.

## 6. Receipts and states

- AIWS-BOOTSTRAP/1: READY (preflight only), HOLD (missing prerequisite), EXCLUDED (out of scope).
- AIWS-CAPABILITY/1: need, version, resources, permissions, tests and rollback; CANDIDATE, VALIDATED or HOLD. NO_CHANGE if creation is unnecessary.
- AIWS-CONTINUITY/1: HOLD, NO_WORK or ELIGIBLE recommendation; redispatch=false. ELIGIBLE is not dispatch authorization.

Keep stable job identity, exact evidence and next authorized action. Do not publish real receipts in public repositories.

## 7. Security, limits and troubleshooting

| Situation | Action |
|---|---|
| Plugin missing | Check account, plan, interface, permissions and install route. No public listing yet. |
| Bundled references unreadable | HOLD_DOCUMENTATION; inspect installed package. |
| Codex, Work or app unavailable | Use Basic if sufficient; otherwise HOLD that action. |
| Independent agents required | Verify a real runtime and permissions; never simulate separate agents. |
| Interrupted job | Reconcile receipts; never repeat a terminal job or redispatch an uncertain claim. |
| Advanced configuration error | Keep host, origin, version and profile guards; fix the cause and revalidate. |
| New conversation | Recover the authorized guide and checkpoint; do not assume automatic rotation. |

Keep secrets, unnecessary real names, private paths, credentials and customer records out of public examples. Instructions do not replace technical access controls. Report ordinary bugs with version, host surface, synthetic reproduction and observed result, without private data. For vulnerabilities see [SECURITY.md](../../SECURITY.md): a verified private reporting channel remains pending.

## 8. Status and validation

The current source preview is 0.1.3; private publication and nine-file readback are verified, but fresh-conversation loading and behavior remain pending. Static checks and 14 synthetic local tests for the historical 0.1.2 baseline are recorded in [VALIDATION.md](../../VALIDATION.md). Another account, live Advanced execution and official directory publication remain pending. These checks are not an independent security audit.

Architecture sources: [bootstrap skill](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/SKILL.md), [continuity audit](../../plugins/ai-workspace-community/skills/aiws-continuity-audit/SKILL.md). Host documentation: [OpenAI — Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

## 0.1.3 — Execution blocks and interruption recovery

Define a functional gate and finite limits. Continue eligible steps within the same turn where possible; progress messages are not artificial pauses. If an operation fails, diagnose from new evidence, make at most two authorized reversible repairs per gate (the second only with a demonstrated new cause), preserve the count across handovers. Unknown effects remain HOLD; verified terminal means NO_WORK. On interruption, use the latest authorized checkpoint and resume the first eligible unfinished dependency. Basic can use a compact Chat receipt. The source and private publication are verified; fresh-conversation behavior remains pending. Earlier 0.1.2 tests are historical.

**Additional validation:** 0.1.3 directed recovery fixture: 9 assertions PASS in bounded scope (process/filesystem and policy), without independent AI agents. Isolated fresh single-plugin activation remains pending. See [readiness](../../READINESS.md), [validation](../../VALIDATION.md) and [shared maintenance](../../MAINTENANCE.md).

## 9. Run a complete project

Define the goal in one sentence, then provide deliverable, authorized sources, permitted effects, prohibitions and acceptance criteria. For a report, require identifiable sources, supported conclusions and discrepancy review. The coordinator selects the smallest team and Basic or Advanced per action. A plan is not actual execution.

Group compatible steps into a block: objective, gate, owner, revision where applicable, dependencies, limits and next action. Check real results and avoid repeating valid tests. If a change needs new permission, separate that action; do not stop independent authorized work.

## 10. Continue after interruption

Keep a checkpoint in your authorized space. Include ID, goal/gate, revision and owner where applicable, permission, last result, effects, claims/terminals, repairs consumed, state and next action. Teaching example: block DOC-001, A verified terminal, B uncertain claim, 1 repair consumed, next action read B receipt; HOLD for B. Do not reuse this as actual evidence.

In a new chat select the plugin and provide the authorized checkpoint. Ask to reconcile it with current destination state before continuing. NO_WORK avoids repeating A; B remains HOLD while uncertain. Automatic chat rotation is not guaranteed.

## 11. Learn by doing

[Use cases and prompts](USE-CASES.md) · [Diagrams](ARCHITECTURE.md) · [Advanced configuration](ADVANCED.md) · [FAQ](FAQ.md) · [Full index](../README.md).

## 0.3.0 distribution status

**Current distribution — 0.3.0 source preview (2026-12-01).** Private plugin publication confirmed; 9/9 source files match the immutable release revision `ea137e7d8862414a36880af2b461bc4313c20035`. Scheduled read-only regression `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001` completed with 5/5 reported controls (four synthetic decisions and an actual HTTP 404), 5/5 exact source documents and zero external effects. Native skill inventory was empty. Pinned documentary recovery is validated only for this bounded use; native scheduled plugin availability, independent-account activation, technical isolation and live Advanced remain unverified. No public-directory approval or permission expansion.
