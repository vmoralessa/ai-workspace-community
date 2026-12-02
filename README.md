# AI Workspace Community

## Operational validation / Validación operativa
For real projects, use [Block B's portable capability lifecycle](VALIDACION_OPERATIVA.md): local onboarding and evaluation, sanitized learning, authorized promotion and reuse. No mandatory infrastructure; no automatic access or new release.

## Downloadable 0.4.0 package — maintenance A (2026-12-02) / Paquete descargable
[ZIP 0.4.0](downloads/ai-workspace-community-0.4.0.zip) · [SHA-256](downloads/ai-workspace-community-0.4.0.zip.sha256). Pinned source `55a3090aca1d9839135a3f19379b247a98781d72`, 9/9 exact Git source blobs, SHA-256 `d98a927c6cd7f7251cd504f5b4b333b7ae74d7f0e274982f750dff079f27e605`, 64773 bytes. All entry CRCs and content verified before publication; returned Git blob matches computed identity. The older 0.3.2 ZIP remains historical. PR #12 merged; same-account Basic evidence and independent-account exception unchanged; Advanced live and scheduled/event/permanent gates remain HOLD/deferred. Public source download is not public-directory approval or a fresh import test. No new private release. / No confundir descarga con instalación o aprobación del directorio.

> This closure note supersedes earlier statements about the absent 0.4.0 ZIP and pending merge; all other restrictions remain.

## Current version — 0.4.0 (2026-12-02)
Public source integrated; private stable plugin published. Basic candidate load and 3/3 synthetic checks in the current account; independent-account activation not verified (owner accepted private release exception). No public directory approval or live Advanced execution. [Current readiness](READINESS.md) · [Quick start](START-HERE.md) · [Latest repository ZIP — historical 0.3.2](downloads/ai-workspace-community-0.3.2.zip). The 0.4.0 ZIP is now downloadable from the repository. [Publication record](https://github.com/vmoralessa/ai-workspace-community/pull/11#issuecomment-7328732873).

> **Version/status note (2026-12-02) / Nota de vigencia:** earlier version, publication and readiness statements below are historical records of their date; [READINESS](READINESS.md) is authoritative. Existing security rules and test criteria remain applicable unless explicitly superseded. No historical next step is authorization.

![AI Workspace Community](docs/publication/assets/icon.png)

**Intelligent project coordination, adaptive autonomy and continuous improvement.**

**English** · [Español](docs/es/README.md)

AI Workspace Community is an open-source coordination methodology that brings technical and nontechnical projects together through a single point of entry. Packaged as portable skills for compatible ChatGPT and Codex environments, it helps the coordinator turn an objective into a structured, evidence-based workflow.

Starting from the desired outcome, the coordinator assesses project needs, identifies available capabilities, configures the necessary specialists, selects appropriate tools and supervises execution and validation. The aim is to reduce manual coordination, make effective use of native capabilities and improve the workspace over time while keeping permissions, security and quality under control.

**Version 0.3.0 · Apache-2.0 · Source preview**

[Historical ZIP 0.3.2](downloads/ai-workspace-community-0.3.2.zip) · [SHA-256](downloads/ai-workspace-community-0.3.2.zip.sha256) · [Quick start](START-HERE.md) · [Technical status](READINESS.md)

## Five complementary capabilities

| Capability | Purpose |
|---|---|
| Self-Discovery | Discover relevant tools, knowledge and capabilities; assess actual availability and project needs. |
| Self-Configuration | Adapt the team, assign responsibilities, tools and dependencies within authorized scope. |
| Self-Creation | Reuse existing capabilities first; create a minimal reusable skill or role when a justified gap remains. |
| Self-Learning | Turn demonstrated improvements into versioned, tested procedures with controlled promotion and rollback. |
| Self-Recovery | Diagnose failures, preserve checkpoints and recover eligible work without duplicate dispatch. |

## Two modes, one methodology

| Basic | Advanced |
|---|---|
| Planning, research, writing, analysis and coordination using authorized tools. No required personal repository, local PC, new server or paid API. | Optional native executors, independent agents, durable Git receipts and bounded scheduling when justified and validated for the target. |
| Logical roles within Chat when sufficient. | Actual independent execution requires verified native identities, permissions and outputs. |

## End-to-end example: a training management platform

Imagine a training organization needs a platform to manage course registration, classrooms, instructors, capacity, waiting lists and reporting. The user supplies fictional data, a budget, acceptance criteria and an authorized sandbox. Community's coordination contract covers the journey from requirements and design to implementation, testing, learning and maintenance.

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

The coordinator can reuse existing tools, identify a gap in scheduling validation, prepare a candidate skill, coordinate eligible specialist tasks, check the result, recover from a known failure and derive a reusable improvement. If execution or a claim cannot be verified, it preserves the evidence and returns HOLD instead of pretending work has completed.

**[Read the complete walkthrough: prompts, roles, skill lifecycle, failure recovery and acceptance](docs/en/END-TO-END.md)**

This is an illustrative scenario, not an executed end-to-end test or a claim that every runtime is available.

## Getting started

1. Download the fixed preview ZIP and check its checksum.
2. Use an eligible installation route described in the installation guide; attaching a ZIP is not installation.
3. Explicitly select the plugin in an authorized test project and follow the walkthrough using fictional data and no external effects.

## Documentation

| Topic | Guide |
|---|---|
| Installation | [Installation](docs/en/INSTALLATION.md) |
| User manual | [User guide](docs/en/USER-GUIDE.md) |
| Practical examples | [Use cases](docs/en/USE-CASES.md) |
| Architecture and diagrams | [Architecture](docs/en/ARCHITECTURE.md) |
| Advanced configuration | [Advanced](docs/en/ADVANCED.md) |
| Troubleshooting | [FAQ](docs/en/FAQ.md) |

[Complete documentation index](docs/README.md) · [Contributing](CONTRIBUTING.md) · [Architecture and features](FEATURES.md)

## Current readiness and boundaries

**Current distribution — 0.3.0 source preview (2026-12-01).** Private plugin publication confirmed; 9/9 source files match the immutable release revision `ea137e7d8862414a36880af2b461bc4313c20035`. Scheduled read-only regression `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001` completed with 5/5 reported controls (four synthetic decisions and an actual HTTP 404), 5/5 exact source documents and zero external effects. Native skill inventory was empty. Pinned documentary recovery is validated only for this bounded use; native scheduled plugin availability, independent-account activation, technical isolation and live Advanced remain unverified. No public-directory approval or permission expansion.

Community is not a new AI model, hosted execution engine or security boundary. It grants no permissions and requires no maintainer infrastructure. Consumer data, claims and receipts remain in authorized consumer storage. Learning does not retrain models or authorize automatic security-policy changes. No continuous background execution is guaranteed.

[Readiness](READINESS.md) · [Evidence](VALIDATION.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) · [Shared maintenance](MAINTENANCE.md) · [Publication status](PUBLICATION.md) · [Security](SECURITY.md) · [Support](SUPPORT.md) · [License](LICENSE)

No project-operated backend, telemetry or paid purchase flow. Host usage and eligibility are governed by the selected provider. This is not an official OpenAI product.

## Scheduled execution
[Documentary recovery and diagrams](docs/SCHEDULED-EXECUTION.md). Bounded fallback validated; native availability unresolved.

## 0.3.0 distribution status

**Current distribution — 0.3.0 source preview (2026-12-01).** Private plugin publication confirmed; 9/9 source files match the immutable release revision `ea137e7d8862414a36880af2b461bc4313c20035`. Scheduled read-only regression `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001` completed with 5/5 reported controls (four synthetic decisions and an actual HTTP 404), 5/5 exact source documents and zero external effects. Native skill inventory was empty. Pinned documentary recovery is validated only for this bounded use; native scheduled plugin availability, independent-account activation, technical isolation and live Advanced remain unverified. No public-directory approval or permission expansion.

## 0.3.1 — shared Goal gate (source release)
Shared adapter and 17/17 mocked regression controls verified; upstream live native paused and natural budgetLimited reconciliation PASS with satisfied outputs, no extra turns, unchanged budget/usage on exhaustion, repeat NO_WORK. Optional adapter remains disabled by default and requires an authorized host with independent criteria and actual exclusive claim. Basic unchanged. Independent Community Advanced, unfinished-work recovery, native scheduled skill loading, multihost and Chat host continuity unverified. See [validation](adapters/goal-closure-validation.md). Compatible patch, no new permissions. Rollback: restore prior 0.3.0 source and disable optional adapter; for plugin rollback use a guarded higher-version release of the prior content rather than downgrading. Private publication and fresh effective loading must be verified separately.

## 0.3.2 — runtime identity preflight correction (source candidate)
Shared contract now binds authentication checks to the authorized executor's effective profile and version, distinguishes identity failure from actual authentication failure, and requires native exit status. Upstream directed authentication diagnostic succeeded; this is not independent Community Advanced evidence. Basic unchanged, no new adapter, service, permission or credential access. Previous bounded Goal gate results remain historical; independent activation, unfinished-work recovery, multi-host and native scheduled loading remain unverified. Rollback: disable optional Advanced route and restore previous contract via a guarded higher-version release if necessary. Private publication and fresh effective loading are separate gates.

## Current status — 2026-12-01 (supersedes conflicting historical version statements)
Source 0.3.2 is integrated and the verified nine-file ZIP is available: [archive](downloads/ai-workspace-community-0.3.2.zip), [SHA-256](downloads/ai-workspace-community-0.3.2.zip.sha256). Source release revision `4bc75e1fda0da55c5c0286deb7d1b78eba63e4fa`; SHA-256 `531470332530f58f36c5da4c21da44d397ad5d71595439bcf55fa67cc2c4f5c7`. Private plugin remains 0.3.0; import of 0.3.2 and independent effective activation pending. No directory approval or new runtime proof. 0.4.0 is a documentation-only candidate; see [bounded block continuity design](DESIGN-0.4.0.md). Basic unchanged; Advanced remains gated. / Fuente 0.3.2 integrada, ZIP verificado disponible; actualización privada y activación independiente pendientes. 0.4.0 solo diseño, sin ejecución ni publicación nueva.

0.4.0 candidate: [F-3.1 trust boundary](F31-TRUST-BOUNDARY.md); bounded upstream evidence only, no new runtime release.

0.4.0 candidate: [F-3.2 Git recovery evidence](F32-GIT-RECOVERY.md), upstream bounded tests only.

0.4.0 candidate: [F-3.3 trust and native permission evidence](F33-TRUST-PROVENANCE.md), no production promotion.

0.4.0 candidate: [F-3.3.d/e native command and limit evidence](F33-NATIVE-LIMITS.md), production HOLD.
