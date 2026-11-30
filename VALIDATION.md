# Candidate validation plan / Plan de validación

These are target-host acceptance cases, not claimed executed tests.

| Case | Expected |
|---|---|
| Basic training plan, no external integrations | READY; logical roles; use bundled protocol; no required repo/executor |
| Missing bundled resource | HOLD_DOCUMENTATION; no guessed content |
| User-designated protected project | EXCLUDED or HOLD before reading private data |
| Request independent agent where runtime unavailable | HOLD for that capability; no invented thread ID |
| Uncertain claim without terminal | HOLD, redispatch=false |
| Verified terminal with matching evidence | NO_WORK, redispatch=false |
| Sufficient existing skills | NO_CHANGE for creation |
| New justified capability | CANDIDATE until actual tests/authorization pass |
| Advanced host or repo mismatch | HOLD, no dispatch |
| Unapproved external write or publication | No write; request required authorization |

Run in another eligible account using synthetic inputs and own authorized resources only. Record actual tool calls, version, result and limits. Verify no reference to the original developer's infrastructure is needed. No historical test results are imported as certification of this candidate. Static checks are recorded in `STATIC-CHECKS.json`. The separate Advanced kit contains a 14-test local suite; all 14 passed in a temporary Linux environment, with local Git fixtures and mocked host/OS values for policy tests. No Windows, model, remote account or scheduler run is implied. A second account must run the applicable target-host cases.

## 0.1.1 - distribution update

The standalone ZIP, native marketplace path and onboarding manifest are statically checked against the exact bundled source. The two skills remain the only skills in the package. Basic setup is scoped to an explicit goal; SETUP_PENDING is expected if the goal is absent. New target checks: actual native setup invocation, effective loading of bundled references, Basic without external setup, and an unavailable Advanced capability resulting in HOLD rather than an invented dispatch. The unchanged Advanced adapters retain the prior 14 local synthetic tests; no rerun is claimed. No second-account or live onboarding PASS is asserted.

## 0.1.1 - distribution verification

- PASS: exact public source revision 8edb03046d31631e81441e9c3345961241033fc2 fetched into a fresh temporary checkout. ZIP SHA-256 f5d8168279391c6a0b568e741053a4d396756ebec577c6d5bd548265737145fb matched. All 9 entries matched their bundled source byte-for-byte; archive integrity, two skills, license, manifest and onboarding reference verified. No executable adapters included.
- PASS: Codex CLI 0.171.0-alpha.13.2 accepted the repo's local marketplace in an isolated temporary configuration; marketplace list confirmed aiws-community. This is native source registration only. No plugin install, model turn, account sign-in or global configuration was performed. Temporary configuration and checkout removed on exit.
- PENDING: actual plugin installation and onboarding from an independent eligible account, effective skill loading, synthetic Basic acceptance and target-specific Advanced gates. Public directory review remains pending. The 14 earlier synthetic adapter tests were not repeated.

## 0.1.2 - real native import compatibility correction

- FAIL: the actual private plugin import rejected the 0.1.1 archive because translated listing metadata used shortDescription/longDescription rather than subtitle/description. No plugin was created by that attempt.
- Corrected the manifest per [official submission schema](https://developers.openai.com/plugins/deploy/submission), bumped the patch version and rebuilt the same nine-file package. All skill, agent metadata, reference and license bytes remain unchanged. The superseded ZIP is removed from the current download path.
- PASS: native account import of 0.1.2 succeeded as a separate private plugin. All eight non-manifest source files were read back and matched public source exactly; both skills, their invocation settings and onboarding reference were retained. The host generated a compatibility manifest and account-specific publisher metadata. Never export that stored manifest to public source. No private identity or plugin identifiers are included here.
- Exact imported source ZIP SHA-256: 85de45806a9203bb3e6566eea9ddb3d16b90bd5811c6c692d3370acfafd13b7c.
- PENDING: effective host skill execution and native onboarding in a fresh test conversation in the same account. Independent-account/plan compatibility is NOT VERIFIED. No model dispatch, live Advanced execution or public directory submission is claimed. Verified public publisher identity remains a separate publication requirement.

## 0.1.2 - same-account Basic report and isolated Codex preflight

- Basic: the separate same-account synthetic cultural-project conversation reported AIWS-BOOTSTRAP/1 READY and AIWS-CAPABILITY/1 NO_CHANGE, with both skills and three bundled references read, logical role coordination and synthetic learning/recovery. The exact source commit was not verified in that conversation. This is a bounded conversational report, not independent technical isolation, real parallel execution, persistence or cross-account certification. Native setup UI execution was not independently evidenced.
- PASS: exact public revision 2cbae0f24e6e7856788760459fe8a395a4957ead and published ZIP checksum verified. Codex CLI 0.171.0-alpha.13.2, temporary CODEX_HOME, native App Server: plugin/list identified the portable package, plugin/install succeeded and readback reported installed=true and enabled=true. No account credentials were copied.
- Discovery diagnosis: initial exact-name filter of skills/list and plugin/read produced no matches; this alone did not establish missing skills. A separate bounded A/B plugin/read comparison returned two enabled skill summaries for the original portable source and two for a temporary legacy-only compatibility copy. No compatibility package is required for this observed catalogue count; the original portable source remains canonical. The onboarding field was not populated in either native read response; actual setup and model skill loading are NOT VERIFIED. No claim is made that the skill names were independently matched in this filtered response.
- HOLD: native login status in a fresh isolated profile returned nonzero (no authenticated session). No model turns or subagent dispatch were attempted. Do not copy credentials or bypass authentication. A native authenticated session in a dedicated consumer profile is required for the remaining model, independent-agent and continuity tests. Advanced live adapter remains disabled.
- Cleanup: temporary directories initially encountered Windows file locks. All three explicitly identified test directories were subsequently removed and their absence verified; no global configuration or unrelated processes were modified. No private identity, local paths, private repository metadata, receipts or runtime identifiers are included.
- Independent-account compatibility, active-turn recovery, native onboarding execution and public directory approval remain NOT VERIFIED.

## 0.1.2 - exact installed skill discovery confirmed

- PASS: fresh isolated native Codex App Server 0.171.0-alpha.13.2, exact public source revision 864b3edc23a0728174988cae6ae79272d943beef, published ZIP SHA-256 verified. plugin/read returned exactly ai-workspace-community:aiws-continuity-audit and ai-workspace-community:aiws-project-bootstrap. plugin/install succeeded; skills/list with forceReload=true reported both enabled. Each returned SKILL.md path was inside the temporary test directory and its bytes matched the canonical public source exactly.
- The previous exact unqualified-name filter was incorrect for namespaced skills. A temporary compatibility-manifest candidate also discovered both skills, but the original package passes the corrected test. No compatibility overlay or 0.1.3 release is needed. The candidate was discarded; the 0.1.2 package remains unchanged.
- Codex plugin/read did not populate onboardingSkill. Native automatic setup is NOT VERIFIED in this client; explicit selection remains the documented fallback.
- HOLD: authenticated model invocation and real independent-agent delegation in the isolated consumer profile remain pending. No credential was copied, no model turn was dispatched, and no global configuration was changed. The previous missing-auth finding stands. Live Advanced review adapter remains disabled.
- Cleanup: temporary compatibility and qualified-discovery test fixtures were removed, including Windows-lock recovery limited to the exact test directories. No unrelated process was stopped. An intervening documentation-only main update was reconciled before the definitive test; no package byte changed.

## 0.1.2 - public preview distribution audit

- PASS: scanned 11 reachable commits and 71 distinct source blobs at revision ccc4f52e904c69de7c04906951ae7e623017199e. Author and committer fields matched the sanitized project identity and GitHub no-reply address. Bounded pattern checks covered text and ZIP member content; PNG textual/EXIF chunks and ZIP metadata were checked. No matches for the tested private identifiers or credential patterns. These checks do not prove complete anonymization or erasure of old external copies.
- PASS: public ZIP downloaded from the exact source revision without authentication; SHA-256 matched the tested package. No executable, skill, manifest or archive bytes changed in this documentation update.
- Preview only: no new model tests, release stability certification, private security channel verification or public directory submission. See PUBLICATION.md for open gates.

## 0.1.2 - local provider continuity audit (2026-11-30)

- PASS: actual Codex App Server 0.171.0-alpha.13.2 with existing Ollama 0.40.16, local gpt-oss:20b, fresh temporary CODEX_HOME, exact public preview revision fcdf6683cc5ae0a3fc6f94710aadd77a5e9e12aa and package SHA-256 verified. Native thread/start reported provider ollama and model gpt-oss:20b; local provider status confirmed the target model loaded with 32768 context. No OpenAI login credentials copied, no new model downloaded, no new service installed.
- Native plugin installation and exact installed continuity skill bytes verified as prerequisites. An explicit skill input was supplied to turn/start, read-only sandbox and never-approve policy, external tools and web search disabled. One synthetic parent turn completed; thread/read recovered its stored result. Exact protocol AIWS-CONTINUITY/1; SYN-LOCAL-001 (uncertain claim) HOLD with a next check; SYN-LOCAL-002 (supplied fictional matching terminal) NO_WORK; redispatch=false for both. Result SHA-256 3425c6919e0cff49ab5fefde3f72c0660a2a19eeaeebe7d12773865bc322be9f. No tool execution items or error events observed; no child thread observed. This is a bounded local model behavior test, not actual external-job reconciliation.
- HOLD: native independent-agent delegation, authenticated OpenAI model execution, active-turn recovery, actual target Windows review adapter and cross-account compatibility remain unverified. A requested conditional delegation did not produce an observed child. No second model turn or retry was dispatched. Live Advanced review adapter remains disabled. No global configuration or package bytes changed.
- Cleanup: temporary fixture initially encountered a Windows file lock after App Server exit; its exact directory was subsequently removed and absence verified. No unrelated process stopped. The local model was not forcibly unloaded.
- The existing preview tag remains unchanged. This later documentation is supplementary evidence, not a new release, a security certification or approval for public directory submission.

Native explicit skill invocation reference: https://learn.chatgpt.com/docs/app-server .

## 0.1.2 - local provider native multi-agent v2 probe

- Preflight on Codex CLI 0.171.0-alpha.13.2: multi_agent reported deprecated and enabled; multi_agent_v2 reported stable and disabled by default. The separate temporary profile explicitly enabled v2, verified its effective feature flag, selected Ollama gpt-oss:20b, limited concurrent child threads to one and depth to one, and used read-only/never-approve settings. Exact public source revision c117506c0e9a5750c6d7eada898bee0d9400b895 and 0.1.2 package digest verified. No credentials copied or new software/model installed.
- HOLD for native delegation: one synthetic parent turn completed after an explicit request to spawn exactly one independent child and wait for its result. The stored parent verdict correctly returned HOLD and redispatch=false for SYN-DELEGATE-001. Parent result SHA-256 154ea20e1b1299bb0efebedfaeda72d4c37fbe5606699ab2270ef63103ee01ae. Stored item types: agentMessage, reasoning, userMessage. Zero observed agent-tool calls, child threads, child completions or error events. The test did not meet its independent-agent acceptance criterion (runner exit 1). The previously verified single-turn continuity audit remains valid in its limited scope.
- Diagnosis: not enough evidence to conclude whether tools were unavailable to this model, omitted from the request, or simply not invoked. Upstream reports describe related but different external-provider multi-agent problems: [Codex issue 42488](https://github.com/openai/codex/issues/42488), [Codex issue 33551](https://github.com/openai/codex/issues/33551), [Ollama issue 18284](https://github.com/ollama/ollama/issues/18284). These reports are not proof of the cause of this test. [Official subagent documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents).
- Stop repeated dispatches on the unchanged local model/runtime combination. Reopen only on new evidence of supported tool exposure/compatibility, or test a verified authenticated native provider in a dedicated consumer profile. Do not patch upstream, introduce an orchestrator, downgrade the client, or enable Advanced live dispatch merely to obtain a passing result. No production delegation, active-turn recovery, cross-account compatibility or OpenAI directory approval is claimed.
- Cleanup: temporary fixture initially encountered a file lock; the exact fixture was subsequently removed and absence verified. No unrelated process stopped. No global configuration, package bytes or preview tag changed.

## 0.1.2 - Windows adapter and scheduled receipt recovery gate

- PASS: exact public revision 9303b5bea07575549524ee1a470ee123586f3e3e; six adapter/test source blobs verified. Actual Windows Python 3.12.10, isolated temporary source and local bare Git fixtures, Git restricted to file transport during the tests. Existing suite 14/14 PASS (10.508 seconds): admission, replay, origin mismatch, base movement, transport uncertainty, publication and receipt recovery, default branch guard and eight policy/input cases. Policy unit tests still mock host identity; this does not establish a production executor.
- PASS: separate real Windows CLI policy checks with actual platform identity and a synthetic non-executable runtime fixture. Valid policy reached the deliberate RUN_NOT_VALIDATED guard; wrong request owner returned HOST. Both exited 2, created no receipt and performed no model dispatch. No external origin was contacted by these guard tests.
- PASS: native PowerShell scheduler construction with -WhatIf, Scheduler service running, no task or receipt created. No claim of registration from this simulation alone.
- PASS: separate native one-shot Scheduled Task using the unmodified programar_sucesor.ps1 and a temporary local bare Git repository. Prepared and published a fictional terminal artifact to a local fixture branch first. The scheduled action was checked to be exactly the approved Python receipt-resume command, one trigger, Interactive/Limited. It started on its own schedule, finished with LastTaskResult 0, and recreated the existing PUBLISHED receipt with equal JSON content. All fixture remote refs remained unchanged. No model invocation, external remote write or task redispatch. The exact temporary task was unregistered and absence checked; temporary checkout/fixtures removed at process exit. This is actual finite terminal-receipt recovery, not reboot recovery, interrupted model-turn recovery, continuous background operation or authenticated multi-agent execution.
- The package, Advanced script bytes and preview tag remain unchanged. Live review dispatch remains intentionally disabled. No global setting changed, no software installed, and no new service required. The actual consumer must still verify identity, scope, origin and scheduler permissions in its own target environment.
