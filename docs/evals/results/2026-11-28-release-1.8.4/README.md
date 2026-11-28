# Tibicen 1.8.4 release

[The release](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.4) was published at 2026-11-28T18:58:26Z. [PR #2](https://github.com/warbr1ng3r/tibicen/pull/2) merged as
`2b39cb556860612afc8f13060a391c205b7e9b18` with the same tree as source `0413848c7c189df881ca1c3c223b5f40b25e11df`. The distribution
commit is `0b72ed2ffe390ebbcae4feb3e4355fdbeb1e9060` and its tag object is `cfda1332e002cae9b1be946dcd83ca0d2a8b588d`.

- [PR CI](https://github.com/warbr1ng3r/tibicen/actions/runs/46178067997), [main CI](https://github.com/warbr1ng3r/tibicen/actions/runs/46178313850)
  and [all six platform jobs](https://github.com/warbr1ng3r/tibicen/actions/runs/46177533820) passed. The local gate
  recorded 1,224 passes and two expected skips.
- On macOS, fresh Codex CLI sessions chose root `MEMORY.md` for Codex setup and
  updated it under ordinary workspace-write, preserving 449 old bytes.
  Setup used controller approval on a test fixture and an explicit skill path.
- Exact public install, update, recovery and removal passed with unrelated files
  preserved. All three returned assets and 117 archive files matched the candidate.
- Both working Codex skills were updated from the public distribution and passed
  checksum verification and self-tests. The previous installation is backed up.
- The patch changes path-selection guidance. Ordinary adopt apply keeps the
  registered path.
