# AI Workspace Community

![AI Workspace Community](docs/publication/assets/icon.png)

**Open-source adaptive project coordination | Coordinación adaptativa de proyectos**

Free Apache-2.0 source preview **0.1.3**. A portable skills-only plugin for compatible ChatGPT and Codex environments. It helps one coordinator discover capabilities, organize a team, choose tools, validate outcomes and recover uncertain jobs. It is not a new AI model, hosted service or autonomous execution platform.

**[Download ZIP](downloads/ai-workspace-community-0.1.3.zip) · [SHA-256](downloads/ai-workspace-community-0.1.3.zip.sha256) · [Start here / Empieza aquí](START-HERE.md) · [Current status](READINESS.md)**

## One goal, a coordinated workflow / Un objetivo, un flujo coordinado

Instead of manually selecting a specialist for each step, describe the outcome, boundaries and acceptance criteria. Community guides the coordinator to discover existing tools, assign the minimum roles, execute eligible steps and check evidence before completion. It helps reduce repeated work and unnecessary setup; it cannot grant permissions or guarantee autonomous background execution.

En lugar de elegir manualmente un especialista para cada paso, indica el resultado, los límites y el criterio de aceptación. Community guía al coordinador para descubrir herramientas, asignar los roles mínimos, ejecutar pasos elegibles y verificar evidencias. No concede permisos ni garantiza ejecución desatendida.

```mermaid
flowchart LR
 A["Goal / Objetivo"] --> B["Discover / Descubrir"]
 B --> C["Configure / Configurar"]
 C --> D["Execute / Ejecutar"]
 D --> E["Validate / Validar"]
 E --> F["Deliver / Entregar"]
 E --> G["Recover / Recuperar"]
 G --> H["Checkpoint or HOLD"]
```

### Example / Ejemplo

> Organize a fictional training event for 24 attendees. Check capacity, staffing and schedule. If a room becomes unavailable, revise the plan without making bookings.

> Organiza una formación ficticia para 24 asistentes. Comprueba aforos, personal y horario. Si un aula deja de estar disponible, adapta el plan sin reservar.

See the [English examples](docs/en/USE-CASES.md) or [casos en español](docs/es/CASOS-DE-USO.md) for travel, research, software, DevOps, documents and recovery.

## What it does / Características

| Capability | What it provides |
|---|---|
| Self-Discovery | Identify goal, constraints, suitable native tools and required roles. |
| Self-Configuration | Assign responsibilities, permissions, dependencies and acceptance tests. |
| Self-Creation | Reuse resources first; create only justified skills or profiles if the host supports it. |
| Self-Learning | Record and test bounded reusable improvements; no global model training. |
| Self-Recovery | Preserve claims and evidence; HOLD uncertain work; NO_WORK for a verified terminal. |
| Project isolation | Explicit scope and permission checks; host-enforced controls still required. |

## Two modes / Dos modalidades

**Basic** is for planning, research, writing, analysis and project coordination using existing authorized tools. No personal repository, local PC, new server or paid API required. Logical roles are not independent agents.

**Advanced** adds optional native executors, independent agents, Git receipts and bounded scheduling when justified and validated. The optional source kit is separate from the plugin ZIP. Its live review dispatcher remains disabled. No automatic installation, persistent execution guarantee or global permissions.

| Capability evidence | Status |
|---|---|
| Private import and same-account Basic exercise | Bounded preview validated |
| Native Codex installation and both skills | Verified |
| Local-model continuity audit | Verified in synthetic case |
| Git, one-shot scheduling and interrupted state recovery | Verified in bounded fixtures |
| MXC file/network command restrictions | Verified for tested profile only |
| Independent subagents, cross-account onboarding, live Advanced | Pending / HOLD |
| Official directory | Not published |

See [READINESS.md](READINESS.md) for precise evidence and limits.

## Start in three steps / Primeros pasos

1. Download the fixed preview package and verify its checksum.
2. Install through an eligible native plugin workflow or use the bundled local marketplace. See the installation guide; attaching a ZIP is not installation.
3. Explicitly select AI Workspace Community in an authorized test chat and ask: "Start a fictional training project. Use synthetic data, discover available capabilities and return AIWS-BOOTSTRAP/1. No external writes or installations."

## Documentation / Documentación

| Topic | English | Español |
|---|---|---|
| Installation | [Installation](docs/en/INSTALLATION.md) | [Instalación](docs/es/INSTALACION.md) |
| User manual | [User guide](docs/en/USER-GUIDE.md) | [Manual](docs/es/MANUAL.md) |
| Practical cases | [Use cases](docs/en/USE-CASES.md) | [Casos de uso](docs/es/CASOS-DE-USO.md) |
| Architecture and diagrams | [Architecture](docs/en/ARCHITECTURE.md) | [Arquitectura](docs/es/ARQUITECTURA.md) |
| Advanced configuration | [Advanced](docs/en/ADVANCED.md) | [Avanzado](docs/es/AVANZADO.md) |
| Troubleshooting | [FAQ](docs/en/FAQ.md) | [FAQ](docs/es/FAQ.md) |

- [Architecture and features](FEATURES.md): components, use cases and boundaries.
- [Protocol](plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/PROTOCOL.md), [capability catalogue](plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/CATALOGUE.md), [optional Advanced kit](optional/advanced/README.md).
- [Readiness](READINESS.md), [test evidence](VALIDATION.md), [version history](CHANGELOG.md).
- [Support](SUPPORT.md), [security](SECURITY.md), [publication status](PUBLICATION.md).

## Project boundaries / Límites

Community is a self-contained public distribution. It never requires the maintainer's personal infrastructure or private repositories. Keep consumer data and receipts in authorized consumer storage; do not use this repository as a job registry. Use only a single selected coordination plugin per task. Read-only instructions are not a technical sandbox.

Free under [Apache License 2.0](LICENSE). No project-operated backend, telemetry or paid purchase flow. Host usage and eligibility are governed by the selected provider. Source publication does not constitute OpenAI directory approval or an official OpenAI product.

## 0.1.3 — Block continuity / Continuidad de bloques

One functional gate, bounded repairs, checkpoint recovery and no artificial pauses. The nine-file source ZIP and private plugin readback match the published source; a new directed process/checkpoint recovery fixture passed in bounded scope; isolated fresh single-plugin loading and behavior remain pending. Prior 0.1.2 runtime evidence is historical and bounded. No new permission, service, live Advanced execution or approved directory listing. See [CHANGELOG](CHANGELOG.md) and [VALIDATION](VALIDATION.md).

Shared-core maintenance, compatibility and coordinated releases: [MAINTENANCE.md](MAINTENANCE.md). Current gates and future work: [ROADMAP.md](ROADMAP.md).

[Full documentation / Documentación completa](docs/README.md) · [Contributing / Colaboración](CONTRIBUTING.md).
