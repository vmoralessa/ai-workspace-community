# Architecture and features / Arquitectura y características

## Current scope — 2026-12-02
Private 0.4.0 stable published with bounded Basic same-account evidence. Features below are capability descriptions, not guaranteed runtime availability. Advanced live dispatch, independent-account support and permanent autonomous operation are not validated. [READINESS](READINESS.md).

> **Version/status note (2026-12-02) / Nota de vigencia:** earlier version, publication and readiness statements below are historical records of their date; [READINESS](READINESS.md) is authoritative. Existing security rules and test criteria remain applicable unless explicitly superseded. No historical next step is authorization.

User goal -> explicit scope gate -> capability discovery -> minimum team and tools -> execution within permission -> validation -> evidence and recovery.

The plugin packages two skills. Its bundled protocol and catalogue are sufficient for Basic planning. It does not create permanent agents or grant access. Actual independent workers, connectors, local execution and automation belong to the consumer's eligible host.

| Component | Responsibility |
|---|---|
| aiws-project-bootstrap | Setup, objective/scope, adaptive capability lifecycle, AIWS-BOOTSTRAP/1 and AIWS-CAPABILITY/1 |
| aiws-continuity-audit | Read-only evidence review, AIWS-CONTINUITY/1; HOLD, NO_WORK or ELIGIBLE recommendation |
| Bundled references | Protocol, capability catalogue, conservative Advanced preflight |
| Optional Advanced source | Git admission, publication and reconciliation, one-shot Windows scheduler, disabled review candidate |
| Host-native runtime | Actual execution, permissions, storage, agents and limits |

## Use cases / Casos de uso

- Nontechnical: training events, research, writing, documentation, planning; logical roles when sufficient.
- Technical: design, code review, development, diagnosis; native execution only after exact destination and permission checks.
- Continuity: reconcile claim and terminal evidence, retain uncertainty, avoid duplicate effects.
- Learning: propose a reusable rule only after evidence, validate positive and negative controls and preserve rollback.

## What is and is not included

Basic: no mandatory developer repository, new server, service, billing flow or local executor. Optional Advanced requires separately authorized storage, host and effective permissions. Native Codex and Ollama tests demonstrate bounded capabilities, not universal compatibility. The review adapter remains RUN_NOT_VALIDATED. No cross-account certification, always-on agent, automatic chat rotation or general crash-resume guarantee. No host configuration or private consumer data is distributed.

## Documentation ownership

[README.md](README.md) is the landing page. [START-HERE.md](START-HERE.md) is the entry workflow. The [English user guide](docs/en/USER-GUIDE.md) and [manual en español](docs/es/MANUAL.md) explain usage. [READINESS.md](READINESS.md) is authoritative for current technical status; [VALIDATION.md](VALIDATION.md) is chronological evidence. The source-kit [Advanced manual](optional/advanced/README.md) defines optional execution gates. [PUBLICATION.md](PUBLICATION.md) tracks legal and directory submission separately.

Frozen releases preserve their own evidence and conservative bundled gates. Update documentation without silently changing package bytes. Promote reusable improvements only after sanitization, review, versioning and affected tests. Do not copy private account metadata or operational history. No automatic synchronization with private consumer repositories.

## Resumen

Community es una metodología portable con dos skills y adaptadores opcionales. Coordina proyectos técnicos y no técnicos, reutiliza herramientas existentes y exige permisos efectivos. Basic puede funcionar sin infraestructura propia. Advanced no es una instalación productiva ni una promesa de autonomía ilimitada. Consulta siempre el [estado actual](READINESS.md).

## Block continuity (0.1.3) / Continuidad de bloques

One functional gate, grouped compatible work, evidence-based recovery (at most two repairs per gate, second only with demonstrated new cause), compact checkpoint and resume without duplicate dispatch. Applies to Basic and Advanced, subject to existing permissions and runtime limits. No guarantee of automatic chat rotation or background execution. / Un gate funcional, trabajo agrupado, recuperación limitada y reanudación sin duplicar operaciones. Sin nuevos permisos ni ejecución permanente garantizada.

The [shared-core maintenance contract](MAINTENANCE.md) establishes the sanitized public canonical source and cross-distribution equivalence/release gates. Community-specific Basic/Advanced onboarding, portability and consumer-owned scope remain intentional differences.

Detailed component, dependency and recovery diagrams: [English architecture](docs/en/ARCHITECTURE.md) · [Arquitectura en español](docs/es/ARQUITECTURA.md). The diagrams illustrate contracts, not deployed infrastructure.

## 0.3.0 distribution status

**Current distribution — 0.3.0 source preview (2026-12-01).** Private plugin publication confirmed; 9/9 source files match the immutable release revision `ea137e7d8862414a36880af2b461bc4313c20035`. Scheduled read-only regression `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001` completed with 5/5 reported controls (four synthetic decisions and an actual HTTP 404), 5/5 exact source documents and zero external effects. Native skill inventory was empty. Pinned documentary recovery is validated only for this bounded use; native scheduled plugin availability, independent-account activation, technical isolation and live Advanced remain unverified. No public-directory approval or permission expansion.

## Candidate 0.4.0 architecture
See [bounded block continuity design](DESIGN-0.4.0.md). Native executor handoff and minimal integration glue are proposed, not enabled. Existing Basic and Advanced boundaries remain unchanged.
