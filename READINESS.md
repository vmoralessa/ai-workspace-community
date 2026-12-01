# Technical readiness / Estado técnico

**2026-12-01 | Current source and private plugin: 0.3.0 preview. Scheduled documentary recovery: PASS bounded. Native scheduled skill load: unavailable in tested runs. Other runtime gates remain unchanged.**

Historical technical evidence baseline for the 0.1.2 source preview, not a new binary release, independent security audit or OpenAI approval. Evidence baseline: 3d8db3e42e87053f669b68ab10f7654129dbb24c. Fixed preview tag: fcdf6683cc5ae0a3fc6f94710aadd77a5e9e12aa. Unchanged nine-file ZIP SHA-256: 85de45806a9203bb3e6566eea9ddb3d16b90bd5811c6c692d3370acfafd13b7c.

## Historical runtime evidence matrix (0.1.2)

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

The current [Basic preview ZIP](downloads/ai-workspace-community-0.1.3.zip) is the smallest sufficient portable distribution for eligible hosts. No new code, mandatory service, API purchase, connector or global setup is required to start a Basic planning exercise. Use the existing [quick start](START-HERE.md). Do not advertise independent agents, universal availability, technical isolation in Chat or production Advanced dispatch. The frozen bundled Advanced reference describes the conservative original release-time gate; subsequent source-only tests do not remove its safety restrictions. Use this matrix and the current source-kit manual for later evidence. No new version is needed solely for these documentation corrections.

Stable release is not accepted. The private vulnerability-reporting channel and maintainer notification arrangements must be verified; target-account and onboarding limits remain explicit. Directory submission additionally requires acceptable verified publisher identity, final privacy/terms, contacts, listing assets and portal checks. See [publication preparation](PUBLICATION.md). Distribution is free under Apache-2.0; this is not a legal attestation or trademark clearance.

## Next decision gates

1. Stop repetitive local-provider dispatch attempts without new compatibility evidence. An authenticated native provider in a dedicated consumer profile remains the test route for actual independent-agent execution and target permissions. No credential copying.
2. Keep the optional review adapter disabled. Server command probes do not prove model-process or child isolation. Revalidate exact effective profile, native execution and policy boundaries before any live approval.
3. Verify private security reporting and support arrangements; obtain actual publisher/legal decisions without exposing a personal identity. No directory submission while identity is unacceptable.
4. Only after applicable gates, prepare a reviewed release candidate, validate changed bytes and request separate submission approval. Preserve the existing preview tag.

## Resumen en español

Basic queda aceptado como versión preliminar de alcance acotado: instalación privada y descubrimiento de skills comprobados, coordinación lógica comunicada desde otro chat de la misma cuenta. Las pruebas locales acreditan continuidad, recuperación de recibos, interrupciones y restricciones nativas en casos ficticios. No equivalen a certificación de seguridad ni a ejecución avanzada productiva. La delegación real, otra cuenta, la configuración inicial automática y las condiciones de publicación siguen pendientes. Se conserva el ZIP histórico 0.1.2; el ZIP vigente 0.1.3 tiene integridad y publicación privada verificadas, no todavía comportamiento funcional en una conversación nueva.

## Current 0.1.3 preview — distribution update

The 0.1.2 technical matrix above is a historical, bounded runtime evidence baseline; its outstanding gates remain. Version 0.1.3 changes only the two skills, protocol and manifest, adds the verified [ZIP](downloads/ai-workspace-community-0.1.3.zip) and [checksum](downloads/ai-workspace-community-0.1.3.zip.sha256), and clarifies block continuity. Private publication readback matched all nine source files. A new directed process/checkpoint fixture passed 9/9 assertions (five process/filesystem, four policy). Both Community skills were readable in the coordinating chat; isolated fresh single-plugin load and behavior still require verification. Basic preview is not a production or independent-account validation; live Advanced dispatch, automatic chat rotation and directory approval are still unverified or HOLD. No new executor or permission is introduced.

Shared-core contract alignment is documented in [MAINTENANCE.md](MAINTENANCE.md); runtime equivalence is not established by contract comparison. [Roadmap](ROADMAP.md) · [Validation](VALIDATION.md).

## Scheduled execution — 2026-12-01
Both distributions reported successful bounded scheduled documentary recovery; native skill availability remains FAIL and root cause unknown. Community 5/5 reported controls (four synthetic, one actual HTTP 404); normal 3/3 synthetic. 0.3.0 published privately and source readback verified. Scheduled regression completed. See [scheduled execution](docs/SCHEDULED-EXECUTION.md).

## 0.3.0 distribution status

**Current distribution — 0.3.0 source preview (2026-12-01).** Private plugin publication confirmed; 9/9 source files match the immutable release revision `ea137e7d8862414a36880af2b461bc4313c20035`. Scheduled read-only regression `AIWS-SCHEDULE-REGRESSION-030-COMMUNITY-001` completed with 5/5 reported controls (four synthetic decisions and an actual HTTP 404), 5/5 exact source documents and zero external effects. Native skill inventory was empty. Pinned documentary recovery is validated only for this bounded use; native scheduled plugin availability, independent-account activation, technical isolation and live Advanced remain unverified. No public-directory approval or permission expansion.

## Governed goal closure and reconciliation / Cierre y reconciliación gobernados

Candidate contract, not a released capability. For authorized multi-turn Advanced work, prefer an eligible native persistent goal executor when continuity is needed. Basic Chat/Work remains subject to host limits; do not make a new service, permanent scheduler or duplicate dispatcher. Before dispatch, define objectively verifiable acceptance criteria, owner, identity, revision and finite budget. A model response, completed task, or complete goal alone is not functional acceptance.

For a stopped or budget-limited goal, first reconcile the original identity, persisted turns, verified results and live state. If all criteria are satisfied, the authorized owner may change only the native goal state to complete, then verify the state and unchanged turn history; no new model turn, budget increase or redispatch is necessary. Authorize this lifecycle state change explicitly. If a criterion is missing, evidence is altered, lineage differs, another writer or turn is active, or a claim is uncertain, HOLD; do not mutate or retry blindly. A terminal receipt already verified yields NO_WORK. If work actually remains, resume only the same authorized goal within the existing limits. Preserve before/after evidence and distinguish host reconciliation from autonomous model closure.

En español: no confundir cierre de respuesta o proceso con aceptación funcional. Reconciliar el objetivo original y comprobar todos los criterios antes de cambiar su estado; si hay evidencia incompleta, actividad concurrente o identidad incierta, HOLD sin redispatch. El modo Basic no garantiza continuidad entre turnos; Advanced requiere preflight y autorización específica. Registrar el cierre y sus límites.

A bounded native experiment in a separate environment demonstrated two automatic turns and host-reconciled completion with no new turns. This does not validate the Community runtime: its own Advanced activation, executable gate and positive/negative tests remain pending. No private records, identifiers, infrastructure or consumer data are included. Native scheduled skill availability remains unresolved; documentary fallback scope is unchanged. The current published plugin remains 0.3.0 until a separately verified release.

## 0.3.1 — shared Goal gate (source release)
Shared adapter and 17/17 mocked regression controls verified; upstream live native paused and natural budgetLimited reconciliation PASS with satisfied outputs, no extra turns, unchanged budget/usage on exhaustion, repeat NO_WORK. Optional adapter remains disabled by default and requires an authorized host with independent criteria and actual exclusive claim. Basic unchanged. Independent Community Advanced, unfinished-work recovery, native scheduled skill loading, multihost and Chat host continuity unverified. See [validation](adapters/goal-closure-validation.md). Compatible patch, no new permissions. Rollback: restore prior 0.3.0 source and disable optional adapter; for plugin rollback use a guarded higher-version release of the prior content rather than downgrading. Private publication and fresh effective loading must be verified separately.

## 0.3.2 — runtime identity preflight correction (source candidate)
Shared contract now binds authentication checks to the authorized executor's effective profile and version, distinguishes identity failure from actual authentication failure, and requires native exit status. Upstream directed authentication diagnostic succeeded; this is not independent Community Advanced evidence. Basic unchanged, no new adapter, service, permission or credential access. Previous bounded Goal gate results remain historical; independent activation, unfinished-work recovery, multi-host and native scheduled loading remain unverified. Rollback: disable optional Advanced route and restore previous contract via a guarded higher-version release if necessary. Private publication and fresh effective loading are separate gates.

## Current status — 2026-12-01 (supersedes conflicting historical version statements)
Source 0.3.2 is integrated and the verified nine-file ZIP is available: [archive](downloads/ai-workspace-community-0.3.2.zip), [SHA-256](downloads/ai-workspace-community-0.3.2.zip.sha256). Source release revision `4bc75e1fda0da55c5c0286deb7d1b78eba63e4fa`; SHA-256 `531470332530f58f36c5da4c21da44d397ad5d71595439bcf55fa67cc2c4f5c7`. Private plugin remains 0.3.0; import of 0.3.2 and independent effective activation pending. No directory approval or new runtime proof. 0.4.0 is a documentation-only candidate; see [bounded block continuity design](DESIGN-0.4.0.md). Basic unchanged; Advanced remains gated. / Fuente 0.3.2 integrada, ZIP verificado disponible; actualización privada y activación independiente pendientes. 0.4.0 solo diseño, sin ejecución ni publicación nueva.

## F-3.1 candidate
Upstream 18 bounded fixture controls reported; not independent Community tests. Advanced live admission/dispatch remains disabled. [Trust boundary and remaining gates](F31-TRUST-BOUNDARY.md).

F-3.2: 14 upstream fixture controls passed; no independent Community runtime execution. Advanced disabled. [Scope](F32-GIT-RECOVERY.md).

F-3.3.b/c: native synthetic permissions and App Server profile provenance verified upstream, no independent Community execution. Advanced remains disabled. [Scope](F33-TRUST-PROVENANCE.md).

F-3.3.d/e upstream RPC and Job Object fixture evidence PASS, no independent Community runtime proof. Advanced disabled. [Scope](F33-NATIVE-LIMITS.md).
