# Technical readiness / Estado técnico

## Block B — contract formalization (2026-12-02)
[Operational validation](VALIDACION_OPERATIVA.md) defines portable capabilities, private environment bindings, scoped authentication, governed promotion and reuse. No new runtime tests, independent account activation, live Advanced, registry, distribution or promotion have been validated by this documentation change. All existing HOLD/deferred gates remain.

## Maintenance A receipt — 2026-12-02
**PASS_INTEGRATION / PASS_ZIP_REMOTE_READBACK / PASS_CANDIDATE_NOT_INSTALLED / HOLD_CANDIDATE_OBJECT_RETIREMENT.** PR #12 merged at the approved head with zero tree delta. Portable ZIP 0.4.0 published; readback through versioned GitHub Contents base64, recomputed SHA-256, CRC 9/9 and manifest version verified. The direct binary blob readback was unavailable through the text-only surface; versioned path readback resolved this. The authorized private candidate uninstall returned not_installed; the owned candidate object still exists and no native deletion/archive action is exposed in the current management surface. Stable private 0.4.0 release unchanged. Do not retry blindly or claim deletion. This does not block stable use but leaves administrative cleanup incomplete. Independent-account activation, live Advanced, native integral scheduling, correlated events, permanent autonomy and directory approval remain unverified. No new runtime or private plugin release. / Integración y ZIP verificados, candidata no instalada; retirada del objeto privado pendiente de una acción nativa del propietario.

## Downloadable 0.4.0 package — maintenance A (2026-12-02) / Paquete descargable
[ZIP 0.4.0](downloads/ai-workspace-community-0.4.0.zip) · [SHA-256](downloads/ai-workspace-community-0.4.0.zip.sha256). Pinned source `55a3090aca1d9839135a3f19379b247a98781d72`, 9/9 exact Git source blobs, SHA-256 `d98a927c6cd7f7251cd504f5b4b333b7ae74d7f0e274982f750dff079f27e605`, 64773 bytes. All entry CRCs and content verified before publication; returned Git blob matches computed identity. The older 0.3.2 ZIP remains historical. PR #12 merged; same-account Basic evidence and independent-account exception unchanged; Advanced live and scheduled/event/permanent gates remain HOLD/deferred. Public source download is not public-directory approval or a fresh import test. No new private release. / No confundir descarga con instalación o aprobación del directorio.

> This closure note supersedes earlier statements about the absent 0.4.0 ZIP and pending merge; all other restrictions remain.

## Current technical readiness — 2026-12-02 / Estado vigente

**Community 0.4.0 source integrated and private stable plugin published.** The source continuity changes were merged through [PR #11](https://github.com/vmoralessa/ai-workspace-community/pull/11) into `ab3ff33aa404e5543e28ab8f2bde54b2186564d5`. The [publication record](https://github.com/vmoralessa/ai-workspace-community/pull/11#issuecomment-7328732873) documents native candidate bootstrap and bundled protocol loading plus Basic synthetic 3/3 in the same account. The owner expressly accepted private publication without a different-account test. This is not independent-account compatibility, directory approval, a security audit or live Advanced validation.

| Capability / gate | Current decision |
|---|---|
| Source/package correspondence | Private stable/candidate non-manifest text files 8/8 match the integrated source and each other in the consolidation readback; both host manifests declare 0.4.0. The portable source manifest is aligned from 0.3.2 to 0.4.0 as maintenance, not a new release. |
| Basic | Bounded same-account synthetic PASS; independent eligible account activation remains unverified. No mandatory repo, local host, Codex or integrations. |
| Continuity | Portable bounded contract; verified terminal → NO_WORK, uncertain lineage → HOLD without redispatch. Shared upstream evidence is not independent Community runtime execution. |
| Advanced | HOLD for live dispatch; keep disabled until independent authenticated runtime/profile, permissions, receipt, isolation and negative tests meet the applicable gate. Do not bypass RUN_NOT_VALIDATED. |
| Scheduled / event / permanent operation | Deferred; native integrated scheduled selection, event correlation/terminal receipt and permanent autonomy not established. Pinned documentary fallback remains bounded, not native scheduled loading. |
| Public download | Latest downloadable ZIP is [0.4.0](downloads/ai-workspace-community-0.4.0.zip) ([SHA-256](downloads/ai-workspace-community-0.4.0.zip.sha256)); 0.3.2 remains historical. No directory listing is asserted. |
| Distribution | Private 0.4.0 stable and isolated private candidate exist; no deletion, sharing or directory submission in this maintenance. Public source does not depend on private plugins, identity, repositories or infrastructure. |
| Public directory | HOLD: publisher/support/privacy/terms and applicable review/independent consumer gates are separate; see [PUBLICATION](PUBLICATION.md). |

Upstream bounded F-3.1/F-3.2/F-3.3 fixture/native checks are documented in [trust boundary](F31-TRUST-BOUNDARY.md), [Git recovery](F32-GIT-RECOVERY.md), [trust provenance](F33-TRUST-PROVENANCE.md) and [native limits](F33-NATIVE-LIMITS.md). They do not enable production dispatch. [Validation](VALIDATION.md) · [Roadmap](ROADMAP.md) · [Design](DESIGN-0.4.0.md).

**Resumen:** fuente 0.4.0 integrada y complemento privado estable publicado. Basic sintético 3/3 y carga candidata en la cuenta actual; ensayo en otra cuenta no realizado por excepción autorizada. Advanced real, aislamiento técnico independiente, ejecución programada integral, eventos y autonomía permanente siguen sin acreditar. El ZIP descargable vigente es 0.4.0; 0.3.2 queda como histórico. No es aprobación del directorio público. No se repiten pruebas ni se promueven capacidades mediante esta consolidación.


## Immutable history / Histórico inmutable
The full previous record remains in [the pinned previous revision](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md). Legacy headings are retained as navigation, not current instructions.

<details>
<summary>Historical section index / Índice histórico</summary>

## Historical runtime evidence matrix (0.1.2)
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#historical-runtime-evidence-matrix-012).

## Distribution decision
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#distribution-decision).

## Next decision gates
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#next-decision-gates).

## Resumen en español
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#resumen-en-español).

## Current 0.1.3 preview — distribution update
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#current-013-preview--distribution-update).

## Scheduled execution — 2026-12-01
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#scheduled-execution--2026-12-01).

## 0.3.0 distribution status
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#030-distribution-status).

## Governed goal closure and reconciliation / Cierre y reconciliación gobernados
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#governed-goal-closure-and-reconciliation--cierre-y-reconciliación-gobernados).

## 0.3.1 — shared Goal gate (source release)
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#031--shared-goal-gate-source-release).

## 0.3.2 — runtime identity preflight correction (source candidate)
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#032--runtime-identity-preflight-correction-source-candidate).

## Current status — 2026-12-01 (supersedes conflicting historical version statements)
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#current-status--2026-12-01-supersedes-conflicting-historical-version-statements).

## F-3.1 candidate
[Historical record / Registro histórico](https://github.com/vmoralessa/ai-workspace-community/blob/ab3ff33aa404e5543e28ab8f2bde54b2186564d5/READINESS.md#f-31-candidate).

</details>
