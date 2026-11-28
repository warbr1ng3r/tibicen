## Summary

- Keep working project memory on its current supported path.
- Prefer root `MEMORY.md` for new Codex memory when the selected hosts can use it.
- Explain blocked writes and recommend a separate move when a suitable path exists.

## Evidence

- On macOS Codex workspace-write denied opening `.agents/memory.md` for writing.
- A fresh session appended a decision to root `MEMORY.md` and preserved the original bytes.
- The local offline gate passed 1,224 tests with two expected skips. GitHub runs the checks for this exact candidate.

## Merge Danger

**Door:** Two-way. **Blast radius:** Memory setup guidance.
