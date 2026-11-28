## MODIFIED Requirements

### Requirement: Project memory has one canonical location

Tibicen SHALL identify one supported project memory file, reuse suitable existing memory, and propose a new default only when needed. The selected hosts SHALL be able to read it and the agents maintaining it SHALL have a suitable write path, with material limits disclosed. The selected path, initial content changes and instruction pointers SHALL be part of the reviewed plan. Unsupported stores SHALL retain their content and an explicit limitation.

#### Scenario: Existing memory is sufficient

- **WHEN** the project already has useful memory at a supported path
- **THEN** Tibicen connects the selected agents to that file without creating a competing copy
- **AND** unrelated notes remain byte-for-byte unchanged

#### Scenario: New memory for Codex

- **WHEN** the user needs memory for Codex, no suitable store exists, and root `MEMORY.md` is a suitable new path
- **THEN** the plan proposes one root `MEMORY.md` with short applicable instruction pointers
- **AND** nothing is created before approval

#### Scenario: No project memory exists

- **WHEN** memory is requested for a non-Codex or unknown host, no suitable store exists, and no host evidence calls for a different choice
- **THEN** the plan proposes one `.agents/memory.md` file with short applicable instruction pointers when that path is suitable
- **AND** any material write-access uncertainty is disclosed without probing by writing before approval

### Requirement: Adopt preserves working memory and resolves actual conflicts

An adopt run SHALL inspect current permitted memory, retain useful notes and propose only justified changes. A changed memory body after a completed setup SHALL be normal user-owned state, not automatic evidence of broken installation. Conflicts SHALL follow the user's explicit decisions rather than file age or load order. A host with a known blocked memory write SHALL receive a relocation recommendation when a safe supported destination is available.

#### Scenario: An agent added a legitimate decision after setup

- **WHEN** adopt runs again after the memory file has changed
- **THEN** it uses the current body as input and preserves the added decision
- **AND** it does not restore the setup template or report a fixed-content mismatch solely for that addition

#### Scenario: Several candidate stores disagree

- **WHEN** two existing stores contain materially conflicting decisions and the intended current source is unknown
- **THEN** Tibicen exposes the conflict and follows the existing clarification or no-questions gap rules
- **AND** it does not silently merge them or discard the user's history

#### Scenario: The working host can read an existing store but cannot maintain it

- **WHEN** the selected working host is known to deny writes to the current readable store and a safe unused supported destination is available
- **THEN** adopt explains the write restriction and recommends a separately reviewed move that preserves the current notes and updates their pointers
- **AND** it leaves the live store and its registration in place during the recommendation
- **AND** the recommended end state has one working store, with any backup outside supported memory paths

#### Scenario: There is no safe migration target

- **WHEN** the current store cannot safely be read or the proposed destination is forbidden, unsafe, or occupied by another store
- **THEN** adopt reports the specific limitation or unresolved conflict and preserves the existing files
