# Changelog

Version 1.8.4 is public. See [release details](docs/RELEASING.md) for
immutable source/distribution references, checks and remaining scope limits.

## Unreleased

## [1.8.4](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.4) — 2026-11-28

See the [release report](docs/evals/results/2026-11-28-release-1.8.4/README.md).

### Guidance

- Prefer root `MEMORY.md` for new Codex memory. Keep working memory in place and recommend a separately reviewed move when routine writes are blocked.

## [1.8.3](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.3) — 2026-11-28

See the [release report](docs/evals/results/2026-11-28-release-1.8.3/README.md).

### Guidance

- Preserve the owner's stated input/output domain when drafting project memory. Keep unspecified details separate from accepted rules instead of adding an unsupported standing clarification requirement. This clarifies the existing memory/interview contract; no runtime or schema change.

### Tests

- Cover restricted Windows helper policies without changing the runtime. Actual Windows acceptance remains a separate platform CI check.

### Documentation

- Record the qualified mechanical, agent follow-up and memory-guidance assessments. Preserve original grades, assistance, missing observations and accounting limits; the new memory-guidance observation does not regrade earlier failures or establish causal or human benefit.

## [1.8.2](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.2) — 2026-11-27

See the [release report](docs/evals/results/2026-11-27-release-1.8.2/README.md).

### Fixed

- Classify an unsafe change path before other per-change refusals in proposal/apply, preserving plan-level consent/tamper checks. Previously rejected traversal forms still cause no writes; this corrects the refusal code.
- Share secret-key and complete-placeholder rules across raw infrastructure content and structured MCP inspection. Refuse spaced/suffixed literals, AUTHORIZATION/CREDENTIALS and escaped or duplicate JSON secret keys before proposal output or approved writes; preserve complete encoded placeholders and unrelated file/consent boundaries.

### Documentation

- Assess the selected [185-case follow-up](docs/evals/results/2026-11-27-coverage-followup-assessment/README.md), preserving its incoming grades, provider-admission limits, unblinded grading and incomplete final request ledger.

- Record the qualified [288-case coverage assessment](docs/evals/results/2026-11-26-coverage-assessment/README.md), retaining original grades, assisted instrumentation, missing agent/native coverage and accounting limits.

## [1.8.1](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.1) — 2026-11-26

See the [release report](docs/evals/results/2026-11-26-release-1.8.1/README.md).

### Fixed

- Ask the single first-proposal approval in plain language: the setup summary now leads with what changes and what does not (application code untouched when true) and the affected file list, the digest stays a binding reference rather than the user-facing headline, a prior "use defaults" is completed with one explicit approval question, and silence is never treated as approval.
- Compare unchanged failing pytest runs correctly: the complete framed summary timing record (`=+ <counts or "no tests ran"> in Ts =+`) now normalizes timing, optional timedelta clocks and variable frame padding like Node spec/TAP and Python unittest records, so timing-only drift no longer reports `changed-failure`. Summary counts, test names, assertion values, non-clock annotations and unframed phrases remain strict differences.

### Documentation

- Clarify valid CLI results with exit 1 and separate structure-only verification from project tests.
- Separate the current roadmap from byte-preserved history and record the [qualified first-use assessment](docs/evals/results/2026-11-20-first-use-assessment/README.md), preserving original outcomes and evidence limits. That assessment did not change runtime or the published 1.8.0.
- State the controlled-check environment boundaries precisely: interpreter pinning records the absolute path only, script binding covers the single approved entrypoint file, and project directories named `.venv`/`venv` are not copied or reproduced. Package availability depends on the pinned interpreter and approved environment; `environmentReady` is a checked-readiness attestation, not import isolation or environment reproduction.

## [1.8.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.0) — 2026-11-20

See the [release report](docs/evals/results/2026-11-20-release-1.8.0/README.md).

### Added

- Retain source-bound approval receipts for `apply`/`resume`: the consumed digest, the digest presented on the approval channel, the operation, the channel (`cli --approve` or `programmatic`), the project root, the session id and a timestamp, surfaced in the apply result, `status`, `report` and the manifest session summary. Refused consent returns the same structured record (presented versus required digest) in the `consent-required` error envelope and never writes the project. Receipts are evidence of content identity and channel; they do not authenticate an external approver. Saved sessions and manifests from before this change load unchanged.

### Fixed

- Scan no longer treats a skill directory named `tibicen-init` or `tibicen-adopt` as an installed canonical Tibicen skill by name alone. Canonical presence now requires the distribution identity marker the builds have always carried (`package.json` inside the skill directory with the canonical name and a nonempty version). A name-only lookalike counts as foreign infrastructure and retains the improve/unknown-provenance hint; genuine canonical installs of every published version keep the previous init routing. Markers are scoped to their complete project-relative directory, so a root, nested or sibling install cannot identify a separate lookalike.

## [1.7.1](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.7.1) — 2026-11-19

### Fixed

- Compare existing failures after normalizing recognized Node spec/TAP and Python unittest timing records, while preserving meaningful assertion values and requiring the same nonzero exit code. Unknown output formats keep strict comparison.
- Put proposed command trust and observed environment readiness into the first exact check proposal using the actual supported profile. Clarify that an executor-generated/default questionnaire answer or tool permission is not external approval; digest matching still does not authenticate the approver.

## [1.7.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.7.0) — 2026-11-18

### Added

- Implement controlled Windows project commands using a fixed system PowerShell helper and a kill-on-close Job Object. Preserve literal native arguments; accept only the documented conservative batch subset. Both built skills passed native execution and portable CLI acceptance on Windows Server 2022 with Node 22 and 24.

### Changed

- Give one copyable first-task request with the actual working directory, applicable reviewed instruction paths and optional selected memory. Existing native/custom entrypoints remain usable without creating another AGENTS.md; explicit reading does not claim automatic discovery.

## [1.6.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.6.0) — 2026-11-17

### Added

- Run approved checks for existing Python, Bash and documentation projects on independent baseline/final copies. Pin interpreter paths without running them before consent; keep missing checks and unavailable execution explicit.
- Bind script checks to reviewed bytes and explicit `./` file arguments, refuse absolute project executables that would run the original, and preserve web's shell restrictions. Dependency installation and Python environment reproduction are outside this extension.

### Fixed

- Refuse inline interpreter spellings (`-p`, `--eval=…`, clustered flags such as `-Ic`) in the controlled profiles: pinned interpreters accept only a bound `./` script argument or an installed `-m` module.
- Scope script bindings to the controlled non-web profiles and reject a bound file argument riding a non-interpreter executable, so a reviewed hash never certifies bytes that are not executed.
- Validate `checks.profile` at proposal time; unknown profile names fail before any plan or session exists instead of after apply.
- Show the reviewed script binding in the consent summary, and keep a damaged local usage counter from failing an approved apply while preserving the file for manual repair.

## [1.5.6](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.6) — 2026-11-16

### Fixed

- Clarify surviving project-memory policies: owner-approved meaning and scope remain authoritative; a conflicting implementation is recorded separately. Retain strict memory-only admission and the earlier failed observation. A [separate ZCode follow-up](docs/evals/results/2026-11-16-zcode-memory-authority/README.md) observed the intended behavior with an explicit timing-protocol deviation.

## [1.5.5](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.5) — 2026-11-15

### Fixed

- Clarify owner-authorized maintenance of generated instructions and memory without installed Tibicen; init is first-time setup and adopt reviews existing infrastructure.
- Optionally retain bounded private CLI and executor errors, including matched stderr before cancellation, with credential redaction and frozen storage policy. Gaps withhold text; public projections stay unchanged and historical causes remain unknown.
- Explain missing project-memory connections in incomplete apply results and fresh report diagnosis, preserving approved removal and newly approved same-session repair.
- Keep evaluation output within UTF-8 byte caps and fail closed on observer errors; bound pipe draining after stop without claiming containment of escaped descendants.
- Bound explicitly selected CLI input and Codex MCP config files with one nonblocking file handle; refuse special or oversized inputs and stop growth at the byte limit, including path-replacement races.

### Changed

- Add controller-only generated-memory controls and paired observation guides; record [fresh use, correction and reuse](docs/evals/results/2026-11-15-generated-memory-task-followup/README.md) separately from the stopped native apply and successful controller application.
- Separate autonomous interview defaults, tool access and exact-plan consent; disclose digest identity limits and bind controlled synthetic approvals to one reviewed native phase.
- Keep owner decisions outside replaceable setup blocks and make the selected memory's applicable entrypoint or explicit-read fallback clear, including host-native memory limitations.
- Export compact identity-bound native-run evidence summaries with explicit missing evidence and unknown timing/cost dimensions; collection remains model-free and does not authorize paid work.
- Make tibicen.pages.dev the primary site and replace the four legacy GitHub Pages routes with static redirects while preserving the checksum endpoint and release records.
- Publish the existing bilingual landing at [tibicen.pages.dev](https://tibicen.pages.dev/) through Cloudflare Pages Direct Upload; record [delivery checks and manual update instructions](docs/deployments/2026-11-09-cloudflare-pages/README.md).
- Clarify first-file reading, root-relative shared `AGENTS.md` and proposal compilation before presentation, including a conditional temporary-file-free POSIX pipe. The [diagnostic follow-up](docs/evals/results/2026-11-09-proposal-handoff/README.md) retains failures and unverified native effectiveness; runtime and schema are unchanged.
- Put the first action before release history in the paired README guides, preserve complete earlier records and keep one concise current roadmap. Add a [bounded first-use report](docs/evals/results/2026-11-09-first-use-1.5.4/README.md) with actual native application and fresh-task results, including assistance and coverage limits.
- Add localized canonical and social-preview metadata with a PNG image, preserving the landing design and installation pin.
- Limit full-suite test file workers to four without changing assertions, deadlines or distributed runtime files.

## [1.5.4](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.4) — 2026-11-09

### Changed

- Clarify project-memory policies to retain supplied operation names and exception boundaries, apply matching accepted exceptions and clarify genuine same-scope conflicts. No memory schema or automatic alias inference is added.
- At instruction authoring, explicitly route conflicting project documentation, implementation and tests to the existing clarification/gap rules before codifying a behavior claim; preserve application scope and accepted owner decisions.

### Fixed

- Development-only native diagnostics retain allowlisted clues per error event and recognize four pinned terminal-message forms without raw error text. Aggregate precedence, failure stopping and historical outcomes remain unchanged; no live recovery is established.

## [1.5.3](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.3) — 2026-11-09

### Changed

- Compose the bilingual landing from the approved static setup tree, short workflow conversation and separate scope diagram. Keep optional components explicit and complete init/adopt examples in a native disclosure; installation, presets and published 1.5.2 skills are unchanged.

### Fixed

- Recognize links to a registered memory file with Markdown fragments during structural checks, retaining exact path and safe-read boundaries.
- Accept explicit per-operation forbidden paths on read-only project commands, including recovery and report/MCP evidence; combine them with unfinished-plan exclusions without persisting a project ACL.
- Clarify that mandatory manual actions are external steps the agent cannot perform. Available instruction reading stays with the agent; deferred behavior checks remain unverified. Finalization, approval and existing pending plans are unchanged; a fresh proposal kept future reading and task checks as limitations, with no mandatory human action. This single observation does not establish general model compliance.

## [1.5.2](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.2) — 2026-11-07

### Fixed

- Keep first-time setup routing when the only project infrastructure is canonical installed Tibicen skill folders. Preserve the complete inventory, existing user-setup detection and all nonempty-project/approval/write guards; folder recognition does not establish provenance or trust.

## [1.5.1](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.1) — 2026-11-07

### Fixed

- Clarify approval of generated service records separately from exact user-file diffs, with explicit clarification when future journal bytes are required. The unchanged CLI plan still gates application.
- Preserve declared ordinary file permissions through contained evaluation staging, input freezes, setup continuations and independent checks; omitted modes retain the 0644 default. This development-tool correction does not regrade earlier observations.

## [1.5.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.0) — 2026-11-06

### Added

- Optional [project-context evidence](docs/PROJECT_CONTEXT_REVIEW.md) in the existing read-only report: caller-selected instruction hashes, explicit remembered-fact source comparisons and supplied version-impact assessments. Current permitted bytes are separate from caller claims, note truth and native loading; no new store or automatic update is introduced. Candidate-bound checks, assisted fresh-session observations, public delivery and independent review passed; see the 1.5.0 release report for exact scope and limits.

### Changed

- Simplify the bilingual landing footer to GitHub, documentation and MIT; retain third-party notices in the static build. Use clearer first-time setup and existing-setup example labels.

- Clarify optional memory/skills/tools, variable instruction paths and conditional setup history in the landing's six-row project illustration; the implementation is not a new skill release.
- Refresh the capability inventory for published 1.4.1 and record the completed strategy study and assisted repair comparison, including equal task outcomes and unmeasured human benefit. Skill payloads and version are unchanged.
- Restore the fuller project preview on the bilingual landing with memory, optional MCP and setup history; remove the redundant caption and keep the mobile layout compact.

### Fixed

- Point current portability and capability guides to published 1.4.1 while preserving dated release observations and the installed skill's Node requirement.
- Preserve bounded, hashed request/process correlation in development-only executor failure diagnostics without reconstructing command text or the underlying cause, or regrading earlier native outcomes.
- Forward ordinary executor command results, including nonzero exits, unchanged to Codex so the session can recover. Explicit sandbox denials, malformed exits and evaluator faults remain terminal; containment is unchanged. [Local validation](docs/evals/results/2026-11-06-native-memory-followup/README.md) includes a model-free red→green owner-socket regression; earlier native outcomes remain unchanged.
- Preserve ordinary completed command results through the native CLI event handler as well, including failed commands with concrete exit codes. The [full-caller regression](docs/evals/results/2026-11-06-native-memory-recovery/README.md) keeps terminal faults and cleanup intact without claiming native task acceptance.

## [1.4.1](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.4.1) — 2026-11-06

### Changed

- Simplify the bilingual landing to one recommended installation command and two first-request choices, one native-switchable illustrative case, and a separate local-only preset builder. Skill version and pinned distribution stayed at 1.4.0 for that separate landing deployment.

### Fixed

- Show a one-line proposal edit with three surrounding context lines instead of removing and adding the whole file; retain exact approved content, permissions and line endings, including existing approved plans.

## [1.4.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.4.0) — 2026-11-06

### Added

- Accept optional selected-harness, version, working-directory and task-path context in the read-only report, with lexical instruction relationships and explicit applicability/loading limits.
- Diagnose a selected local MCP server across up to four bounded project sources through metadata-only input: any valid harness can select a known format or provide hash-bound redacted stdio observations; native readers include ZCode native/shared JSON, current Kimi Code JSON and bounded Mistral Vibe TOML alongside existing contracts.

### Changed

- Carry the same task context through init/adopt recommendations, verification and first-task handoff; preserve existing minimal setup and project-memory behavior.
- Explain MCP source/disable/launch uncertainty and the exact supported repair or native follow-up in both entry flows, preserving secret boundaries and existing writer/approval scope.
- Separate caller-selected format, parsed or observed configuration and unverified native activation from harness identity and model/provider choice; reader selection grants no new writer.

## [1.3.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.3.0) — 2026-11-05

### Added

- Accept well-formed uncatalogued harness hints in core and the local browser form through shared validation, with at most sixteen distinct IDs.
- Document explicit skill-file loading, one common project instruction/memory route and complete manual archive installation for file/Node-capable hosts with user-selected models/providers.
- Add a dated catalog covering 13 harness profiles and read-only `harnesses` command with explicit unknown and legacy outcomes.
- Share descriptive identities across core/browser preset hints and recognize native instruction candidates and structural memory references without expanding automatic writes or native compatibility claims.

### Changed

- Use the pinned installer's explicit universal target as the default installation route; keep native discovery and optional behavior checks separate from structural setup.
- Select practices across catalog identities with at most sixteen selections, two sources per profile and six total HTTP attempts; report withheld sources and accept selected unknown-version context without fetching an invented source.
- Keep installation, checked MCP/process adapters and native evaluation permissions separate from descriptive profiles; keep every earlier published release artifact unchanged.

## [1.2.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.2.0) — 2026-11-05

### Added

- Accept optional agent-version JSON for read-only `practices` through stdin or
  an existing file, retaining unknown-version gaps and source applicability limits.
- Add a fresh read-only diagnosis to the existing report: current structural
  findings, instruction candidates with their directories, coverage gaps and
  explicit unverified loading, separate from recorded session outcomes.
- Add four illustrative EN/RU adopt flows showing the starting project,
  ordinary request, necessary actions, minimal change or no-change result,
  checks and next step.

### Changed

- Explain adopt findings and handoff in plain language while preserving useful
  decisions, intentional instruction scopes and approval of the exact plan;
  explain keep/change/unknown with version observations and dated source limits.

### Fixed

- Recognize permitted existing nested Cursor/Claude rule memory pointers during
  structural checks, avoiding false `missing-memory-connection` results without
  expanding write permissions or claiming native loading.

## [1.1.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.1.0) — 2026-11-04

### Changed

- Clarify the landing's two-skill workflow with illustrative init/adopt examples,
  ordered installation, first-session help and a shorter mobile hero in EN/RU.
- Document post-1.0 SemVer, completed-work changelog entries, candidate version
  preparation, immutable published artifacts and separate publication authorization.

### Added

- Configure optional project memory through one explicitly approved path and
  concise agent rules for reading, retaining and correcting decisions. Preserve
  later notes while keeping initial writes, recovery and legacy migration exact;
  use opt-in versioned records that older runtimes refuse before writes.
- Add an EN/RU project-memory guide covering the 1.1.0 workflow,
  supported locations, preservation, correction, migration and evidence limits.

## [1.0.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.0.0) — 2026-11-04

- Publish 1.0.0 with installer/site metadata pinned to the full standalone
  distribution commit; CI, six platform cells and public asset hashes passed.
- Keep a current-reply preference inferred and correctable until the user explicitly
  chooses a permanent project rule; a later explicit project correction replaces
  the earlier inference without transferring application consent.

- Refuse resume before writes when its remaining plan omits a required pending
  manual action from the original session; keep explicit completion and optional
  steps visible.
- Include MCP command/argument environment references in availability results;
  distinguish quoted Codex server names from nested dotted TOML tables.

- Clarify that uncertainty about a mandatory project stage requires a question
  before proposing to remove, combine or change it, when questions are allowed.
  Keep the existing stage while awaiting the answer.

- Use observable writable permissions for new first-party Windows text files;
  reject unsupported exact modes before writes and preserve repeated snapshots.
  POSIX mode bits do not establish Windows ACL privacy.

- Repeating an already-applied component merge produces a read-only empty plan
  when source identity, installed bytes and permissions still match. New
  revisions, drift and unknown records retain explicit merge checks.
- Add an opt-in standalone lifecycle test and manual platform workflow without
  adding runtime-matrix work to ordinary PR checks.
- Clarify how to finish a pending manual step through a newly approved `resume`
  plan while retaining the original integration session.
- Preserve recorded command outcomes when an approved manual-session resume
  continues without state; append new checks while ordinary apply stays separate.
- Clarify that `forbiddenPaths` covers project-resource operations, while internal
  state/passport writes are disclosed separately; explicit user bans remain binding.

## [0.1.0-alpha.1](https://github.com/warbr1ng3r/tibicen/releases/tag/v0.1.0-alpha.1) — 2026-10-27

- Two entry points: initial agent setup and review/update of existing setup.
- Read-only discovery and exact proposals before approval; preservation of
  application code, existing package manifests, CI and user decisions.
- Provenance, manifest/history, resumable integration, separate verification
  results and a final report, including incomplete and manual outcomes.
- Presets, a static configuration page, MCP stdio configuration and compatibility
  probes with explicit execution and platform limits.
- An optional bounded OpenSpec adapter, selected per project request. External
  OpenSpec tooling is installed separately and is not bundled with Tibicen.
- Published standalone skill distributions and checksums. Public SHA/tag
  installation matched all 86 files; approved resume and removal checks passed.
- A clean-source local gate passed 668/668 tests, and the first Ubuntu CI and
  GitHub Pages runs succeeded.

The [release](https://github.com/warbr1ng3r/tibicen/releases/tag/v0.1.0-alpha.1) and [configuration page](https://warbr1ng3r.github.io/tibicen/) were published on 27 October 2026. Full MVP component coverage, human review/pilot, additional agent/platform acceptance and support contacts remain open; this release is a limited alpha.
