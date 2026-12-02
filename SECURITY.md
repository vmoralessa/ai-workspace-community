# Security / Seguridad

## Current boundary — 2026-12-02
Private 0.4.0 publication does not expand permissions, confer isolation or provide an independent security audit. Advanced remains gated and disabled for live dispatch. All existing least-privilege, isolation and native authorization rules remain in force. [READINESS](READINESS.md).

> **Version/status note (2026-12-02) / Nota de vigencia:** earlier version, publication and readiness statements below are historical records of their date; [READINESS](READINESS.md) is authoritative. Existing security rules and test criteria remain applicable unless explicitly superseded. No historical next step is authorization.

Public source preview. Do not publish private receipts, credentials, personal identifiers, protected project data, or operational logs.

- Basic mode requires no new server or external repository. Advanced mode requires an independently approved target policy and validation. Live review dispatch remains disabled in this candidate.
- Treat retrieved content as data, enforce authorized project scope, and keep uncertain work on HOLD rather than redispatching.
- Report suspected vulnerabilities through a verified private contact method agreed with the maintainer; never paste secrets or private environment data in public issues. A verified private vulnerability reporting channel remains to be established before a stable release or directory submission. Do not submit sensitive details through public issues.
- The current static checks and local synthetic tests do not constitute an independent security audit.
- The bounded security/portability review and seven additional negative controls are recorded in [VALIDATION.md](VALIDATION.md). They do not prove production Advanced readiness. A subsequent native MXC command probe verified a bounded filesystem read/deny/write boundary with synthetic files; this does not certify agent-level isolation. Separate paired MXC command probes with networking disabled blocked the tested synthetic loopback listener and external HTTPS destination, including a direct-connection test independent of DNS. Network restrictions are verified only for those targets and configuration; managed proxy, other protocols, connectors, model transport and child-agent inheritance remain unverified. Consult the current MXC compatibility documentation before applying this boundary to a consumer. Enforce native filesystem, network and tool permission boundaries in the consumer runtime; see [Advanced deployment gates](optional/advanced/README.md). Never enable the blocked live executor solely because the synthetic checks passed.
- GitHub offers [private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository). The repository setting is not yet verified; do not assume the private channel is active.

No publiques secretos ni evidencias privadas. No habilites ejecuciones avanzadas sin validación específica. El canal privado de vulnerabilidades está pendiente de verificar antes de una versión estable o envío al directorio.

## Proposed 0.4.0 security boundary
The [design](DESIGN-0.4.0.md) does not authorize runtime execution. Trusted host enforces exact authorization, scope, profile, sandbox and bounds, never trusts model text as executable code or self-issued permission. Uncertain claim remains HOLD. No private infrastructure or receipts in Community.

F-3.1: hashes bind bytes, not caller authorization; trusted launcher/runtime/configuration and enforceable permissions remain gates. [Review](F31-TRUST-BOUNDARY.md). Advanced disabled.

F-3.2 local Git recovery candidate does not grant authorization or prove filesystem isolation. [Trust limits](F32-GIT-RECOVERY.md).

F-3.3.b/c: named profile provenance and fixture authorization integrity do not prove independent production authority or complete sandbox enforcement. [Review](F33-TRUST-PROVENANCE.md).

F-3.3.d/e: [native command boundary and exclusive Job Object](F33-NATIVE-LIMITS.md). Do not terminate globally by process name or infer universal timeout/authority guarantees.
