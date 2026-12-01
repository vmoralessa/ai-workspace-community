# Architecture and execution

These diagrams describe the contract, not a deployed agent network. The host supplies real execution, authentication, permissions and persistence.

## 1. Components and boundaries

```mermaid
flowchart TD
 U["User: goal and scope"] --> C["Coordinator / bootstrap skill"]
 C --> P["Bundled protocol and catalogue"]
 C --> M{"Minimum sufficient mode"}
 M --> B["Basic: Chat and allowed tools"]
 M --> A["Advanced: verified native runtime"]
 A --> G["Admission and effective permissions"]
 B --> R["Result and evidence"]
 G --> R
 R --> V["Acceptance and checkpoint"]
 V --> Q["Continuity audit: read only"]
```

The plugin includes bootstrap and continuity audit skills plus references. Optional adapters are separate source files, not installed services. Logical roles share the current model; an independent agent requires observed native child identity and output. A profile, working directory or instruction is not an access-control boundary.

## 2. Dependency-aware coordination

```mermaid
flowchart LR
 G["Goal and gate"] --> A["Research"]
 G --> B["Requirements"]
 A --> C["Single writer: produce"]
 B --> C
 C --> D["Review and test"]
 D --> E["Deliver and checkpoint"]
```

Independent reads may run in parallel only if the runtime supports it; dependent writes remain ordered. A role label does not prove a separate worker. A terminal result is not acceptance until checked against the gate.

## 3. Failure and recovery

```mermaid
flowchart TD
 S["Read current checkpoint"] --> T{"Verified terminal?"}
 T -->|Yes| N["NO_WORK"]
 T -->|No| Q{"Uncertain claim or effect?"}
 Q -->|Yes| H["HOLD: reconcile, no redispatch"]
 Q -->|No| F{"Known reversible failure?"}
 F -->|Yes| B{"Budget and new evidence?"}
 B -->|Yes| R["Authorized repair and test"]
 B -->|No| H
 F -->|No| E{"All admission gates passed?"}
 E -->|Yes| W["Next eligible action"]
 E -->|No| H
 R --> K["Persist result and repair count"]
```

At most two repairs per gate, second only with demonstrated new cause. Preserve the count when changing role, chat or runtime. Never expire uncertain claims automatically. A silent chat does not prove a process failed.

## 4. Authority and storage

| Layer | Responsibility |
|---|---|
| Project guide | Goal, permitted effects, owner and limits |
| Bundled skills | Common coordination and audit contract |
| Host | Effective authentication, tools and enforceable restrictions |
| Consumer storage | Job identity, claim, exact revision, evidence, checkpoint and rollback |

The public distribution repository is never the consumer's operational registry. See [technical status](../../READINESS.md), [protocol](../../plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/PROTOCOL.md) and [maintenance](../../MAINTENANCE.md).

## Scheduled execution
[Documentary recovery and diagrams](../SCHEDULED-EXECUTION.md). Native availability is unresolved; explicit pinned-source authorization is required.
