# Proposal

## Why

Tibicen currently defaults to `.agents/memory.md`. On Codex CLI 0.157.0 on macOS, the normal workspace-write profile let a fresh session read that file but prevented updates. The same profile let a fresh session update a root `MEMORY.md`.

## What Changes

- Prefer root `MEMORY.md` when setting up new project memory for Codex and the path is suitable.
- Keep useful existing memory. When routine writes to it are known to fail, explain the access problem and recommend a separately reviewed move to a suitable supported path.
- Verify that a fresh Codex session can add a decision in workspace-write while preserving existing notes byte for byte.

## Capabilities

### Modified Capabilities

- `project-memory`: choose a compatible default and distinguish a blocked write from a broken memory file.

## Impact

Both skills use the shared memory guidance. The proposal schema and approval checks retain their existing behavior. The existing runtime requires a separate migration to replace a registered path.
