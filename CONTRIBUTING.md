# Contributing / Colaboración

Community welcomes reproducible, portable improvements. Read [AGENTS.md](AGENTS.md), [MAINTENANCE.md](MAINTENANCE.md), [READINESS.md](READINESS.md) and [SECURITY.md](SECURITY.md) first.

1. Describe the problem, affected version, synthetic reproduction and expected outcome. Do not share consumer records or private configuration.
2. Prefer native capabilities and existing components; explain why a new capability is necessary.
3. Use a scoped branch and PR. Classify documentation, shared contract, portable adapter or distribution-specific impact.
4. For functional changes, provide affected positive, negative and recovery evidence, permission impact and rollback. Do not treat static checks as runtime tests.
5. For documentation, check English/Spanish parity, links, diagrams, status labels and consistency with the actual protocol. Keep historical evidence intact.
6. Review public additions for secrets, private identifiers and host-specific assumptions. Do not enable disabled adapters or change release bytes for docs-only edits.
7. Follow the coordinated release gate in MAINTENANCE. A merge does not imply directory approval or deployment.

## Español

Describe el problema con una reproducción ficticia; usa rama y PR acotadas. Prioriza soluciones nativas y reutilizables. Aporta pruebas reales para cambios funcionales, revisa enlaces y traducciones para cambios documentales y conserva rollback. No compartas datos privados ni debilites controles. Consulta [soporte](SUPPORT.md) para incidencias y [seguridad](SECURITY.md) para vulnerabilidades; no publiques detalles sensibles.

[Documentation index / Índice](docs/README.md).
