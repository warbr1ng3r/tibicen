# Design

## Decision

Put the path decision in the shared memory guidance that both installed skills read. Use one supported store for the selected hosts. It must suit the agents that will read it or maintain it. Prefer root `MEMORY.md` when creating a new store for Codex and the path suits the selected hosts. Select an alternative supported location only with evidence that it suits the project and working hosts. Keep the existing default for other hosts and disclose unknown write access if relevant.

Use actual workspace evidence or a concrete report of a denied memory write to diagnose existing setups. A filename alone does not establish a denial. A host restriction does not invalidate recorded decisions. A migration recommendation identifies the source, a safe unoccupied destination, the exact instruction pointers to update and the need to preserve content, relative references and manifest history. Leave the current store in place during review. The completed move should leave a single working store, with any backup outside recognized memory paths. A blocked read, occupied destination, or pending session can prevent a safe move.

## Check

Use the built skill to prepare a Codex setup with one memory file. Verify the exact approved fixture and its pointers. Start a fresh Codex CLI session with the built-in workspace-write profile and a regular request to record a new decision. Compare the old and new bytes and check the tool trace. Also exercise adopt on a working store and on a legacy path with a locally observed write denial.
