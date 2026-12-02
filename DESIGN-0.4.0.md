# 0.4.0 — Bounded block continuity design / Diseño de continuidad por bloques

## Integration status — 2026-12-02
Portable 0.4.0 continuity source is integrated and private stable plugin published. This design and its planned acceptance matrix do not establish all runtime gates; only the bounded Basic same-account activation/3 checks are reported for the candidate. Keep Advanced disabled and do not infer always-on, failover or independent-account support. [READINESS](READINESS.md).

> **Version/status note (2026-12-02) / Nota de vigencia:** earlier version, publication and readiness statements below are historical records of their date; [READINESS](READINESS.md) is authoritative. Existing security rules and test criteria remain applicable unless explicitly superseded. No historical next step is authorization.

Status: DESIGN CANDIDATE, 2026-12-01. Documentation only, not a released package, running executor or new authorization.

## Problem and scope
Instructions alone do not ensure that an interactive conversation continues. Transfer a complete eligible bounded block to a native executor with durable intent, independently verifiable acceptance criteria and an authorized publication target. A conversation ending before confirmed dispatch is not successful handoff. Distinguish handoff independence from executor recovery, automatic chat rotation, multi-host failover and always-on service; these are separate claims.

Basic remains usable without Git, a developer host or Codex. Choose Chat or Work and logical roles when sufficient. Advanced is optional, uses the consumer's independently authorized runtime and persistence, and remains disabled until its specific gates pass. No installation, paid API, new service, permanent scheduler, global profile, database or extra agent by default.

## Proposed portable contract (AIWS-BLOCK/1)
Strict, versioned data contract, not executable model text. Exact consumer/project and job ID, authorized repository/ref/base when applicable, runtime capability/version and host/profile identity, objective and scoped inputs, independent acceptance predicates and expected outputs, authorization reference, allowed effects and destinations, explicit finite time/turn/token/repair bounds, checkpoint/claim/terminal locators, component integrity and rollback. Persist exact immutable request bytes and hash before claim. Reject unknown schema, missing bounds, unsafe paths or authorization mismatch. A permissions field is not proof of authorization. The trusted host supplies enforcement and independently verifies permissions; the model cannot expand them.

State transitions: REQUESTED -> PREFLIGHT -> READY -> CLAIMED -> DISPATCHING -> RUNNING -> VALIDATING -> PUBLISHING -> COMPLETED. RECOVERING only for known reversible failures within bounds; HOLD preserves uncertainty, FAIL means confirmed functional failure, NO_WORK means verified existing terminal. Separate execution state from functional verdict. Persist intent before effects and native IDs as soon as observed. One logical writer, exclusive claim, no automatic expiry/reassignment or redispatch. Separate read-only inspection from mutation. No automatic retry of an uncertain dispatch.

## Integration candidate
Reuse native Goal/App Server for eligible persistent local work; CLI for independently validated single-turn work; native cloud/Work only when capability and permissions are actually established. Use existing admission, receipt, publication/reconciliation and closure modules within their tested contracts. Historical scripts are references only; never execute fixed historical jobs or template-substitute code into a production runner. New orchestration glue only for missing handoff and validation; evaluate SDK compatibility before adopting any dependency. Optional one-shot native scheduling may activate an admitted finite block when separately validated. Do not promise work without confirmed activation.

Preflight: authorized host and absolute binary/version, dedicated profile, same explicit runtime environment for authentication and execution, positive native exit status, timeout and sanitized output. Exact origin (read/write), authorized immutable revision, bounded fetch if absent, isolated clean worktree, preserve user checkout. Shallow history is not proof of divergence: verify ancestry through an authorized source or bounded history retrieval; real divergence or uncertainty remains HOLD. Recheck base/ref and claim before effects. Validate path containment, symlinks/reparse points, component hashes and effective sandbox. Do not install or widen permissions to fix preflight.

Acceptance: evaluate deterministic predicates independently of model claims. Persist accepted output hashes and native lineage. Existing closure gate supports only its exact trusted contract (fixed ordered turn IDs and output hashes, one agent message per completed turn, idle thread, objective hash, ownership, paused/budgetLimited or verified complete); it is not a generic semantic validator or unfinished-work resumer. Do not derive expected hashes from unvalidated model output. Verify budget/consumption before and after reconciliation; no implicit budget increase. Recover unfinished work on same native thread only if explicitly authorized and proven safe within remaining limits; otherwise HOLD. Model-reported complete is not functional PASS.

Publication: prepare durable receipt, verify authorized target and unchanged identity, publish only permitted evidence, independently read back lineage/hash; reconcile ambiguous publication before any retry. Verified terminal repeat is NO_WORK with zero new turns/effects. No secrets or consumer-private receipts in public source.

## Acceptance matrix — planned, not executed
1. Runtime discovery and exact identity.
2. Dedicated-profile authentication and negative profile/exit checks.
3. Exact Git revision from stale/shallow checkout; preserve original and reject divergence.
4. Competing claims: at most one admitted dispatch.
5. Native real multi-turn execution with independent criteria.
6. Whole-block completion without a user continuation message.
7. Confirmed activation followed by loss of initiating client/chat; independent terminal publication.
8. Same-thread recovery with correct lineage; uncertain claim stays HOLD.
9. Actual unfinished-work recovery within authorized residual bounds, or explicitly HOLD if unavailable.
10. Wrong/incomplete/altered output rejected even when native complete.
11. Repeated verified terminal NO_WORK, zero new turns or effects.
12. Lost publication confirmation, reconcile exact receipt.
13. Protected scope, permissions, path and sandbox negative checks.
14. Time/turn/resource limits and owned-process stop; token budget is not assumed a strict within-turn cap.
15. Basic nontechnical project without repo/local runtime; independent Advanced target proof.
16. Preserve previous bounded capabilities, package and invocation policy; test only affected deltas.

## Roadmap and rollout
F-3.1 reusable admission/preflight; F-3.2 exact Git/worktree reconciliation; F-3.3 full native Goal handoff; F-3.4 recovery and publication; F-3.5 interruption/negative gates; F-3.6 integration, release and independent activation. Gate each functional block, no unnecessary repeated historical tests. Start with read-only synthetic work; no production writes by default. Keep existing Basic route and prior packages. Disable candidate Advanced path on failure and preserve all claims/receipts; reissue previous behavior at a higher version only if an already-published release needs rollback. No 0.4.0 release until acceptance, security, source equivalence, package integrity, explicit publication scope and independent effective loading pass. Do not advertise a guarantee of universal Chat continuity.

## Español
Diseño candidato: delegar el bloque autorizado completo a un ejecutor nativo persistente, no cada microoperación. Basic sigue independiente de Git y Codex; Advanced opcional exige pruebas propias del entorno. Contrato AIWS-BLOCK/1 propuesto con objetivo, identidad, revisión, permisos reales, límites finitos, aceptación independiente y checkpoint. Reutilizar admisión, recibos, reconciliación y gate de cierre en sus alcances acreditados; no ejecutar scripts históricos. Ante incertidumbre, HOLD sin duplicar; ante terminal verificada, NO_WORK. La recuperación de trabajo incompleto, independencia del chat y seguridad requieren pruebas reales separadas. No nuevo servicio, permiso, instalación ni publicación en esta fase. El roadmap F-3.1–F-3.6 y los 16 controles anteriores son plan, no evidencia de ejecución.

References: [Codex App Server](https://github.com/openai/codex/tree/main/codex-rs/app-server), [Codex SDK](https://github.com/openai/codex/tree/main/sdk/typescript), [Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex), [Git worktree](https://git-scm.com/docs/git-worktree). See [MAINTENANCE](MAINTENANCE.md), [READINESS](READINESS.md), [VALIDATION](VALIDATION.md).

## F-3.1 trust boundary (candidate)
See [F-3.1 review](F31-TRUST-BOUNDARY.md). Admission-only subset validated upstream in bounded fixtures; production and independent Community gates remain HOLD. F-3.2 isolated development does not lift these gates.

F-3.2 bounded local-fixture Git recovery: upstream 14/14; [evidence and limits](F32-GIT-RECOVERY.md). Production integration remains HOLD.

F-3.3.b/c: [native permission provenance and startup integrity](F33-TRUST-PROVENANCE.md). Bounded upstream evidence PASS; independent production authorization and runtime gates HOLD.

F-3.3.d/e: [bounded command and process termination evidence](F33-NATIVE-LIMITS.md). Production integration remains HOLD.
