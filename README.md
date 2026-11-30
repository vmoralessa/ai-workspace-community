# AI Workspace Community

![AI Workspace Community](docs/publication/assets/icon.png)

**0.1.2 - Source preview / Versión preliminar del código fuente**

[Version notes / Notas de versión](CHANGELOG.md) | [Technical readiness / Estado técnico](READINESS.md)

[Start here / Empieza aquí](START-HERE.md) | [Download plugin ZIP / Descargar complemento](downloads/ai-workspace-community-0.1.2.zip) | [SHA-256](downloads/ai-workspace-community-0.1.2.zip.sha256)

A native-first methodology and skills-only plugin that helps coordinate technical and nontechnical projects. Start with a goal; the coordinator discovers available capabilities, selects roles, plans work, validates outcomes and reconciles failures. The portable package bundles its own protocol and catalogue, without a required developer account, local computer, private repository or new service.

AI Workspace Community ayuda a organizar proyectos técnicos y no técnicos: analiza el objetivo, descubre capacidades, configura roles, coordina trabajo y comprueba resultados. Reutiliza recursos existentes antes de crear otros. No es un modelo de IA ni un orquestador que garantice ejecución permanente.

## Documentation / Documentación

| English | Español |
|---|---|
| [Installation and first run](docs/en/INSTALLATION.md) | [Instalación y primer uso](docs/es/INSTALACION.md) |
| [User manual, examples and troubleshooting](docs/en/USER-GUIDE.md) | [Manual de usuario, ejemplos y resolución de problemas](docs/es/MANUAL.md) |

Technical reference / Referencia técnica:
- [Bundled protocol](plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/PROTOCOL.md) — architecture and operating principles.
- [Capability catalogue](plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/CATALOGUE.md) — roles and selection.
- [Advanced preflight](plugins/ai-workspace-community/skills/aiws-project-bootstrap/references/ADVANCED.md) and [optional adapters](optional/advanced/README.md).
- [Bootstrap skill](plugins/ai-workspace-community/skills/aiws-project-bootstrap/SKILL.md) and [continuity audit](plugins/ai-workspace-community/skills/aiws-continuity-audit/SKILL.md).
- [Security](SECURITY.md), [validation](VALIDATION.md), [publication status](PUBLICATION.md).

[Support / Soporte](SUPPORT.md) | [Publication preparation / Preparación](PUBLICATION.md)

## Modes / Modalidades

| | Basic | Advanced |
|---|---|---|
| Technical and nontechnical projects | Yes | Yes |
| Chat-based roles and adaptive planning | Yes | Yes |
| Git, Codex, independent agents | Not required | Only when needed and verified |
| Local host and automation | Not required | Target-specific authorization and tests |
| Persistent execution | Not guaranteed | Not guaranteed |

The optional Windows review adapter has live dispatch disabled. The optional scheduler passed a bounded Windows one-shot recovery of a synthetic terminal receipt. Live target Windows model dispatch is not validated. Neither adapter is installed by the plugin.

## Quick start / Inicio rápido

1. Download the standalone ZIP or use the bundled native repo marketplace. Read [Start here / Empieza aquí](START-HERE.md).
2. Install or register the plugin through an eligible supported workflow. The public directory listing is not available yet.
3. Run native setup when offered, or explicitly select AI Workspace Community in an authorized test conversation.
4. Ask: “Start a fictional training project with AI Workspace. Use synthetic data, no external writes, and verify the preflight.”
5. Review the AIWS-BOOTSTRAP/1 receipt. READY means preflight only; it is not permission to install or write.

## Status / Estado

Static package checks and 14 synthetic local tests (Git fixtures and mocked policy guards) passed for this source candidate. A bounded local-model continuity audit and Windows scheduled terminal-receipt recovery also passed. Independent-agent delegation, authenticated native provider execution and another-account compatibility remain unverified. See [VALIDATION.md](VALIDATION.md). No guarantee of automatic chat rotation, uninterrupted 24/7 execution, independent agents in all accounts or universal tool access. No private operational history is distributed.

Licensed under [Apache License 2.0](LICENSE). Source publication on GitHub does not constitute OpenAI directory approval or an official OpenAI product.
