# Technical readiness / Estado técnico

**2026-11-30 | Basic: bounded preview accepted. Advanced live dispatch: HOLD. Stable release and directory submission: HOLD.**

Consolidated technical decision for the existing 0.1.2 source preview, not a new binary release, independent security audit or OpenAI approval. Evidence baseline: 3d8db3e42e87053f669b68ab10f7654129dbb24c. Fixed preview tag: fcdf6683cc5ae0a3fc6f94710aadd77a5e9e12aa. Unchanged nine-file ZIP SHA-256: 85de45806a9203bb3e6566eea9ddb3d16b90bd5811c6c692d3370acfafd13b7c.

## Effective capability matrix

| Capability | Decision and scope |
|---|---|
| Package integrity and private import | PASS: exact ZIP and source; import in one account. Never export host-generated publisher metadata. |
| Basic project coordination | Accepted bounded conversational report from another chat in the same account; logical roles and bundled reference reading reported. Exact commit not independently verified in that chat. |
| Native automatic onboarding | NOT VERIFIED. Explicit selection is the fallback where supported. |
| Native Codex local installation and skills | PASS: both enabled namespaced skills, exact installed bytes, isolated profile. |
| Local-model continuity audit | PASS: synthetic Ollama gpt-oss:20b parent turn, correct HOLD and NO_WORK, stored result. |
| Independent agents | HOLD: no observed child in the local-provider probes. Authenticated target test pending. |
| Git and policy checks | PASS: 14/14 suite in Linux fixture and actual Windows; seven additional Windows CLI negative controls. Cooperative guards only. |
| Scheduled receipt recovery | PASS: one-shot Windows Interactive/Limited task on local Git fixture, terminal receipt recovered; no model dispatch. |
| Interrupted publication and native turn state | PASS: three controlled worker exits with claim/receipt reconciliation; interrupted model turn read back after App Server restart. No continuation of generation. |
| Native sandbox filesystem and network | PASS in bounded synthetic MXC command probes. Named profile provenance and server command boundary verified. Not all agent, tool, network or connector surfaces. |
| Actual target review executor | HOLD: RUN_NOT_VALIDATED. Named profile integration must avoid legacy sandbox override; target model and permissions need end-to-end testing. |
| Cross-account, other platforms, reboot and continuous autonomy | NOT VERIFIED beyond the specific tests described above. No automatic chat rotation or general persistence guarantee. |

Sources: [Validation](VALIDATION.md), [security](SECURITY.md), [Advanced adapter gates](optional/advanced/README.md). Historical evidence describes the state at each test. Later verified results supersede earlier pending statuses only within their stated scope.

## Distribution decision

The existing [Basic preview ZIP](downloads/ai-workspace-community-0.1.2.zip) is the smallest sufficient portable distribution for eligible hosts. No new code, mandatory service, API purchase, connector or global setup is required to start a Basic planning exercise. Use the existing [quick start](START-HERE.md). Do not advertise independent agents, universal availability, technical isolation in Chat or production Advanced dispatch. The frozen bundled Advanced reference describes the conservative original release-time gate; subsequent source-only tests do not remove its safety restrictions. Use this matrix and the current source-kit manual for later evidence. No new version is needed solely for these documentation corrections.

Stable release is not accepted. The private vulnerability-reporting channel and maintainer notification arrangements must be verified; target-account and onboarding limits remain explicit. Directory submission additionally requires acceptable verified publisher identity, final privacy/terms, contacts, listing assets and portal checks. See [publication preparation](PUBLICATION.md). Distribution is free under Apache-2.0; this is not a legal attestation or trademark clearance.

## Next decision gates

1. Stop repetitive local-provider dispatch attempts without new compatibility evidence. An authenticated native provider in a dedicated consumer profile remains the test route for actual independent-agent execution and target permissions. No credential copying.
2. Keep the optional review adapter disabled. Server command probes do not prove model-process or child isolation. Revalidate exact effective profile, native execution and policy boundaries before any live approval.
3. Verify private security reporting and support arrangements; obtain actual publisher/legal decisions without exposing a personal identity. No directory submission while identity is unacceptable.
4. Only after applicable gates, prepare a reviewed release candidate, validate changed bytes and request separate submission approval. Preserve the existing preview tag.

## Resumen en español

Basic queda aceptado como versión preliminar de alcance acotado: instalación privada y descubrimiento de skills comprobados, coordinación lógica comunicada desde otro chat de la misma cuenta. Las pruebas locales acreditan continuidad, recuperación de recibos, interrupciones y restricciones nativas en casos ficticios. No equivalen a certificación de seguridad ni a ejecución avanzada productiva. La delegación real, otra cuenta, la configuración inicial automática y las condiciones de publicación siguen pendientes. Se conserva el ZIP probado sin cambios.

## Development candidate

Version 0.1.3 exists on fix/v0.1.3-block-continuity (observed afc953694b29a5316c57b76f4c06e0ebee4397e8). It is not integrated into main or published. The 0.1.2 preview remains the distribution and private-import baseline. Reconcile this documentation-only main update before reviewing the candidate; do not promote by version number alone. No candidate validation or import is claimed here.

## Current 0.1.3 preview — distribution update

The 0.1.2 technical matrix above is a historical, bounded runtime evidence baseline; its outstanding gates remain. Version 0.1.3 changes only the two skills, protocol and manifest, adds the verified [ZIP](downloads/ai-workspace-community-0.1.3.zip) and [checksum](downloads/ai-workspace-community-0.1.3.zip.sha256), and clarifies block continuity. Private publication readback matched all nine source files. A fresh-conversation load and functional behavior test is still required. Basic preview is not a production or independent-account validation; live Advanced dispatch, automatic chat rotation and directory approval are still unverified or HOLD. No new executor or permission is introduced.
