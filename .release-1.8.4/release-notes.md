# Tibicen 1.8.4

Tibicen chooses one project memory file that the selected agents can read and the agents maintaining it can update. For new Codex setups, it prefers root `MEMORY.md` when the path suits the project and the selected hosts. Existing working memory stays in place.

When a host refuses writes to a readable memory file, `tibicen-adopt` explains the restriction and can suggest a separately reviewed move. The ordinary apply flow preserves the registered path. The proposal format and installed runtime remain compatible.

On macOS, fresh Codex sessions exercised setup, write denial and routine memory updates. A successful append preserved the existing decisions byte for byte.

## Install or update

Use the complete archive below, or install both skills from the exact distribution commit:

```sh
npx --yes skills@1.7.4 add https://github.com/warbr1ng3r/tibicen/tree/0b72ed2ffe390ebbcae4feb3e4355fdbeb1e9060 --agent codex --skill tibicen-init tibicen-adopt -y
```

Verify `SHA256SUMS` for the archive and `distribution-SHA256SUMS` for the skill files.
