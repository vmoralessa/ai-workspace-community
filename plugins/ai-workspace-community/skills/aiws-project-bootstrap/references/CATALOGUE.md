# Capability catalogue / Catálogo de capacidades

The catalogue is a selection matrix, not a list of installed agents. Check the actual inventory of the current runtime before selection.

| Role / Rol | Native-first route | Boundary |
|---|---|---|
| Coordination / Coordinación | Chat; native goal/task coordinator if needed | Scope, dependencies, single writer |
| Research / Investigación | Chat, explorer, authorized search/connectors | Reliable sources, read-only by default |
| Architecture / Arquitectura | Configured native role, independent review when needed | No premature implementation |
| Operations / DevOps | Eligible native worker, approved API/CLI | Preflight, reversible changes |
| Programming / Programación | Eligible native worker | Scoped checkout, diff, tests |
| QA / Calidad | Independent reviewer if necessary | Actual acceptance evidence |
| Security / Seguridad | Read-only reviewer | No implied independent sandbox |
| Recovery / Recuperación | aiws-continuity-audit; optional native recovery auditor | HOLD uncertain claims; no writes |
| Documentation / Documentación | Chat or authorized editor | Versioned, minimal records |
| Capability management / Gestión de capacidades | Native skill authoring and configuration tools if available | Justified need, tests, rollback |

Roles are not ten persistent agents. Add domain-specific roles dynamically, for example training logistics, editorial review or customer support, only as needed. Check skills, plugins and MCP before creating anything. The recovery skill is bundled; the optional Codex TOML profile is distributed separately in the source kit. It must not be automatically installed or treated as an independent security boundary. Its precise configuration and actual child output must be verified in the target runtime.
