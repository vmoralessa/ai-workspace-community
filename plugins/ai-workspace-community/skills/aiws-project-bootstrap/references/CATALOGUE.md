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

## Runtime identity preflight — 0.3.2
Before diagnosing authentication or dispatching a local native executor, recover its authorized host, capability-specific admitted version, absolute executable path and approved dedicated profile from the destination's current operational records. The client device does not choose the execution host. Do not assume PATH, global HOME or desktop-session credentials are the correct runtime. Use bounded discovery only within approved installation locations if the admitted executable is missing; verify compatibility rather than choosing the newest binary. For Codex, bind CODEX_HOME and CODEX_SQLITE_HOME explicitly to the approved dedicated profile in both the authentication-check child and the execution child, where applicable to the verified configuration. Do not change global environment or read credential files directly. Run the official login-status check with a finite timeout, native exit status and sanitized classification; stderr alone is not failure. Require positive authentication evidence and exit 0. Missing PATH or failed authentication without verified profile identity => HOLD_RUNTIME_IDENTITY; correct the execution context first, not credentials. Failure with the verified profile => HOLD_RUNTIME_AUTH; no credential mutation or permission bypass. One directed repair, second only with demonstrated new cause under the block contract. Reconcile checkpoint and ownership before dispatch; successful authentication is not dispatch authorization. Record host, capability, executable/version, logical profile, explicit environment binding, exit status and classification without secrets. Do not assume another host, install anything automatically, or require maintainer infrastructure. Basic remains independent of local runtime. This is a shared contract correction; independent Community Advanced runtime validation is still pending.

Español: antes de diagnosticar autenticación o ejecutar un runtime local, comprobar identidad del host autorizado, binario absoluto, versión admitida y perfil dedicado del destino. Usar el mismo perfil explícito en preflight y ejecución; no asumir PATH ni HOME global. Diferenciar HOLD_RUNTIME_IDENTITY de HOLD_RUNTIME_AUTH, sin cambiar credenciales; reconciliar reserva y checkpoint antes de despachar. No depende del ordenador cliente ni de infraestructura del mantenedor.
