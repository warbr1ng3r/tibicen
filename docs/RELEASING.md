# Preparing a release

## Maintainer's working Codex installation

An owner-authorized stable release also updates the maintainer's working Codex installation after public-asset verification. Install both `tibicen-init` and `tibicen-adopt` from the exact published distribution SHA. Before replacement, compare the existing files with their last recorded distribution and preserve local edits in a backup outside active skill directories. Verify both package versions, every distributed file hash and both self-tests; retain the distribution SHA and installation receipt outside the installed skills. Use `$CODEX_HOME/tibicen-installation.json` (default `~/.codex/tibicen-installation.json`) for working-installation provenance. This is an explicit release step, with no background updater or automatic project-infrastructure changes.

## 1.8.4 published — 2026-11-28

[1.8.4](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.4) was published at 2026-11-28T18:58:26Z. Source `0413848c7c189df881ca1c3c223b5f40b25e11df`, distribution `0b72ed2ffe390ebbcae4feb3e4355fdbeb1e9060`, annotated tag `cfda1332e002cae9b1be946dcd83ca0d2a8b588d`. The [release report](evals/results/2026-11-28-release-1.8.4/README.md) records checks, delivery and the Codex update.

## 1.8.3 published — 2026-11-28

[1.8.3](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.3) was published at 2026-11-28T03:34:22Z. Source bd8cdd3b80b6f43de3a934c913f099a8a758ca9d, distribution 1ab71cc59579bedee46cff0a83acddc328915260, annotated tag 1cb7b85e67e2b971fb5fd421dbadc95a7805c0f7. Published 1.8.2 is preserved. Exact checks, delivery and limits are retained in the [release report](evals/results/2026-11-28-release-1.8.3/README.md). Website metadata acceptance is tracked separately there.

Website acceptance is complete: CI, Cloudflare and legacy Pages passed for metadata `5805d1c55c6ef2b7aac3c57c43cdc80f394cee1f`; all 27 returned bodies match and both indexes preserve 20 earlier records. Exact run IDs and limits are in the release report.


## 1.8.2 published — 2026-11-27

[1.8.2](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.2) was published at 2026-11-27T02:12:04Z. Source 4e2257a5ceff9df62ce2709f0cdf0b86e0105cc2, distribution 2f151b9fb1b9a2a3553e374fbb0ba6ad5b02fbb5, annotated tag 8f29c64978b08241f85f1e20b8ef3665051ded1e. Published 1.8.1 is preserved. Exact checks, delivery and limits are retained in the [release report](evals/results/2026-11-27-release-1.8.2/README.md). Website metadata acceptance is tracked separately there.

Metadata source `274c020d694301a08f1b637d3d2cfc563653beb6` passed CI `45927608063`, Cloudflare `45927608043`
and legacy Pages `45928055645`. All 27 returned bodies match; both indexes preserve
19 earlier records and warnings. The later report-only closure does not redeploy.

## 1.8.1 published — 2026-11-26

[1.8.1](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.1) was published at 2026-11-26T03:35:49Z. Source bb5758d688c0cd61115c7f24c9d25006b1766651, distribution 3fab265ce311c8d2de9d8942da1b031f6aba49b3, annotated tag 540173673908f6d4ed825c26b3b1faa35e6465d8. Published 1.8.0 is preserved. Exact checks, delivery and limits are retained in the [release report](evals/results/2026-11-26-release-1.8.1/README.md). Metadata source `a5fba7f7c441c0def77883a259286ff633a0f560` passed CI, Cloudflare and legacy Pages. All 27 returned bodies match its exact build; both indexes preserve 18 earlier records and warnings. The release effort is closed.

## 1.8.0 published — 2026-11-20

[1.8.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.8.0) was published at 2026-11-20T04:15:05Z. Source ab509eccca659ac7a273540661974c882fb8908c, distribution a748ba3932e85f5194a3ea450c003f83bf8dcd9f, annotated tag 8c1d07daf16ad9b5f25bea707357cc7588b3040e. Published 1.7.1 is preserved. Exact checks, delivery and limits are retained in the [release report](evals/results/2026-11-20-release-1.8.0/README.md). Metadata source 0a8ba22375cea87ea12708f7f73ade46b34054f0 passed CI, Cloudflare and legacy Pages. All 27 returned bodies match its source-bound local build; both indexes contain 18 versions, preserving 17 earlier records and warnings. The release effort is closed.

## 1.7.1 published — 2026-11-19

[1.7.1](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.7.1) was published at 2026-11-19T00:41:12Z. Source 7896e21c8fc384a08a739bc3e7475f2a68e56406, distribution 9a5e1ef2eb837075bb79e2fb2db01f439343d28d, annotated tag e42cc8202bdebc39ded3ee829980ca57edca1394. Public CI, six platform cells, exact public lifecycle and three returned assets/115 archive files passed. Published 1.7.0 is preserved. [Report](evals/results/2026-11-19-release-1.7.1/README.md). Metadata source c763fb66a048335ef37a9abedf425b5c8f375f23 passed CI, Cloudflare and legacy Pages. All 27 returned bodies match the source-bound local build; both indexes contain 17 versions, preserving the previous 16 records and warnings. The release effort is closed.

## 1.7.0 published — 2026-11-18

[1.7.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.7.0) was published at `2026-11-18T15:35:26Z`. Source `6eef592d9638a063cb2b49c33fe4843e601956dd`, distribution `d881334f638ccffa74bcc032a392451f5d5b8f52`, annotated tag `5884e983a1a6f8ba1a0fa0becbe61b8c8950ad7e`. Public CI, all six platform cells and exact public lifecycle passed. Three returned assets and 115 archive files/modes match the candidate; 1.6.0 is preserved. [Report](evals/results/2026-11-18-release-1.7.0/README.md). Site metadata source `2e37489e96c3d4df73b71803d7efd4613d8f6cb1` passed CI, Cloudflare and legacy Pages; all 27 returned bodies matched. The report retains exact runs, first network timeout and limits.

## 1.6.0 published — 2026-11-17

[1.6.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.6.0) was published at `2026-11-17T03:54:57Z`. Source `b55123ca41d6c1fc4ef21e9a683b9c4686738e9d`, distribution `29ab6308811c50304d61456011d1b7ec17b96c76`, annotated tag `70fb8b61e58612e73d543d93c63a6bdf75f5f550`. CI, six platform cells and public install/update/recovery/removal passed. Three returned assets and 111 archive files/modes match candidate-02; 1.5.6 is preserved. [Release report](evals/results/2026-11-17-release-1.6.0/README.md). Metadata source `00a02a5063a5baf8c5f5e4ad1ce81e27e827ea97` passed CI, Cloudflare and legacy Pages deployment; eight returned bodies were checked. Both indexes and redirects match committed bytes; the release report records exact runs and limits.

## 1.5.6 published — 2026-11-16

[1.5.6](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.6) was published at `2026-11-16T00:15:51Z`. Source `1dc382d2f92a438ec69877134ecc5c821b20928c`, distribution `2c7cb6f50a36d5fc3ca29a127e83b194d1e2a169`, annotated tag `e657d3fd89cf6e23aa8b4ea0cc15983d875463dd`. CI, six platform cells and exact public install/update/recovery/removal passed. All three returned assets and 111 archive files match the candidate; 1.5.5 is preserved. [Release report](evals/results/2026-11-16-release-1.5.6/README.md). Metadata source `c84834d541f951c8fdb31723e9747556a3541d52` passed CI, Cloudflare and legacy Pages deployment; eight returned bodies were checked, and both indexes and redirects match committed bytes. Exact runs and limits are in the release report.

## 1.5.5 published — 15 November 2026

[1.5.5](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.5) was published at `2026-11-15T05:56:57Z`. Source `963e46102a1b39d6e8a64cb9995a949bc1dcc505`, distribution `6d4baea666fc2885c04ba0fa0fc60dbb8b4e6a74`, annotated tag `29637b354614a7e2c8ed43137c1a0aaee1d83eae`. CI, six platform cells and exact public install/update/recovery/removal passed. Three returned assets and all 111 archive files match the candidate; 1.5.4 is preserved. [Release report](evals/results/2026-11-15-release-1.5.5/README.md). Metadata source `9f029f4e27ef5f9204a860842f9ec7ed8df218be` passed CI, Cloudflare and legacy Pages deployment. Eight returned bodies passed scoped checks; both indexes and redirects match committed bytes. Exact deployment runs and scope are in the release report.

Current website hosting: [tibicen.pages.dev](https://tibicen.pages.dev/) deploys on main pushes. After committing a published release index update, separately run **Publish legacy redirects and checksum index** on main to refresh the existing GitHub Pages checksum endpoint. That artifact now contains four HTML redirects plus unchanged JSON, rather than a full landing build. Compare returned JSON to the committed index; retain the historical artifact audits below as dated evidence. See the [hosting guide](../landing/README.md).

## 1.5.4 published; Pages verified

[1.5.4](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.4), release ID `438721857`, was published at `2026-11-09T03:46:19Z`. Source `68a355e080b6323014837f8940ba79bcc3782b01` binds distribution `381c5d53972b53d60e9a134ec7f620bb7c35e6be` through annotated tag `2929a09381addca1052b969b8e2d57ab5f50ada2`. Source CI `42557275533`, all six platform cells `42557285442` and publication `42558175763` passed. Three returned assets and 111 archive files match the candidate; published 1.5.3 is preserved. The [release report](evals/results/2026-11-09-release-1.5.4/README.md) separates technical acceptance from bounded native observations. Metadata CI `42558903550`, [Pages](https://github.com/warbr1ng3r/tibicen/actions/runs/42559292001) and the [20-body audit](https://github.com/warbr1ng3r/tibicen/actions/runs/42559662662) passed for source `0d5eedbbfb61070c172eb5e86db05066fa394fd5`; deployment `7646663128` succeeded. All 20 returned bodies matched official artifact `13647709700`, SHA-256 `ce77a7dbbede80a88e838b21e0cf4dc5c889c1e70a654b3d4fe49cc9b94ac0ae`, without a local rebuild. Eleven previous records and warnings remain unchanged. Later documentation closure does not redeploy the site.

## 1.5.3 published; Pages verified

[1.5.3](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.3), release ID `438539507`, was published at `2026-11-08T21:38:42Z`. Source `a86026a5bbc6e4eb0831ac8b76be08faf1891647` binds distribution `b6fd86e8927c3640fe66be064da5a34e63ac366d` through annotated tag `253fbc5788434e434874f6950ba3fb218786ef2d`. Source CI `42525730144`, all six platform cells `42525741159` and publication `42526209338` passed. Three returned assets and 111 archive files match the candidate; published 1.5.2 is preserved. The [release report](evals/results/2026-11-09-release-1.5.3/README.md) retains checks and limits. Separate metadata CI `42526716255`, [Pages](https://github.com/warbr1ng3r/tibicen/actions/runs/42527154764) and [audit](https://github.com/warbr1ng3r/tibicen/actions/runs/42527484300) passed on source `64a27525e48aab956103d777aba5861799968df7`; deployment `7642350365` succeeded. All 20 returned bodies matched official artifact `13635273624`, SHA-256 `bb30338a5379e618d11af8b331484162dc1817f45f8352bc68ca4b7a988a2994`, without a local rebuild; ten previous index records and warnings remain unchanged. Later documentation closure does not redeploy the site.

This procedure covers publishing the Tibicen skills. The static landing page
can be deployed separately, with copy reflecting the current availability of
the skills. Security contacts, pilot results and full skill acceptance are not
technical prerequisites for GitHub Pages hosting.

Releases are manual. A normal commit, merge or successful CI run creates no tag
or release. The source version is `package.json`; product versions and persisted
schema versions are separate. The builder copies the product version into both
skills. Change a schema only for an actual schema change.

## Version and changelog policy

After 1.0, use [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html): compatible
fixes increment patch, compatible functionality increments minor, and incompatible
supported interfaces increment major. Describe compatibility and migration steps,
including opt-in persisted formats an older runtime cannot read. Examples from
the published 1.0.0:

| Change | Next version | Example title |
| --- | --- | --- |
| Compatible bug fix | 1.0.1 | `fix(report): retain the incomplete reason` |
| Compatible new capability | 1.1.0 | `feat(memory): configure project memory` |
| Incompatible supported contract | 2.0.0 | `feat(core)!: replace a supported proposal format` |
| First published prerelease for 1.1.0 | 1.1.0-rc.1 | `chore(release): prepare 1.1.0-rc.1` |
| Correction to that published prerelease | 1.1.0-rc.2 | `fix(core): preserve a local block` |

Use Conventional Commits (`feat`, `fix`, `docs`, `refactor`, `test`, `build`,
`ci`, `chore`); scope is optional. Mark incompatibility with `!` or a
`BREAKING CHANGE:` footer. Commit type alone does not publish or bump a version.
Keep completed user-visible changes under `Unreleased` in
[CHANGELOG.md](../CHANGELOG.md), using the relevant Added, Changed, Deprecated,
Removed, Fixed or Security categories from
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Plans and unchecked tasks
are not completed features. Change the root package version during candidate
preparation, then generate both skills from it. Move the completed entries under
the version and actual publication date when releasing; a prepared draft stays
clearly unpublished until then.

Use `-rc.N` only for an actual prerelease. An internal candidate may instead bind
the intended stable version to an immutable snapshot, build hash and attempt
identifier. Every correction after publication gets a new version. Published
tags, release assets and checksums retain their original bytes.

## Candidate procedure

1. Follow the current change and release tasks linked from the
   [development plan](DEVELOPMENT_PLAN.md). Confirm completed scope, compatibility,
   intended version and source identity. Update `package.json` for the candidate;
   keep internal schema changes separately justified. A working tree can be
   reviewed, but freeze its exact inventory/hash before candidate observations.
2. With the pinned Node/pnpm, run `pnpm install --frozen-lockfile`, `pnpm test`
   and `pnpm build`. Run separate browser checks for site changes. Preserve logs
   and the frozen source identity; tests do not replace candidate acceptance.
3. Copy the built tree and `dist/SHA256SUMS` into a new candidate directory.
   Check both generated skill versions/resources, the archive inventory and every
   checksum. Run both CLI `self-test` commands outside the checkout with Git
   absent from PATH. Retain the exact bytes; regenerating them creates a new
   candidate unless their identity is proved unchanged.
4. Obtain independent engineering review and the change's candidate-bound
   behavioral observations. Preserve failures and assistance. For project memory,
   separate file/pointer checks from actual fresh-session reading, use and updates;
   see [project memory](PROJECT_MEMORY.md). Changes to distributed bytes require
   refreshed affected checks and observations.
5. Check local exact-candidate installation, update between frozen distributions,
   recovery, removal and preservation of user data. Include memory added after
   setup when applicable. A local path or archive does not prove public delivery.
6. Link the candidate to applicable L1/PREF/SKILL/PROC evidence, source versions,
   the [independent engineering assessment](evals/ENGINEERING_ACCEPTANCE.md)
   and support limits. Under the 2026-11-03 policy, human calibration and the
   initial usefulness pilot have a separate voluntary postpublication schedule;
   their absence is disclosed. OpenSpec scenarios apply to requests selecting
   that component. Missing mandatory loading, application or other technical
   evidence remains an open gap; review cannot replace an absent observation.
7. Prepare a local release draft containing version, frozen source/distribution
   identities, intended `v<version>` tag, installation route, checksums, changelog,
   release notes, compatibility/migration, update/recovery/removal instructions and
   supported/unverified limits. Identify the public checks still pending. Obtain
   explicit owner authorization for commit, push and publication on that concrete
   packet. Reuse an existing explicit release-plan authorization within its stated
   scope; feature-plan approval alone does not authorize release actions.
8. After authorization, bind the public source commit and distribution SHA to the
   candidate. Pass normal public CI and the existing six macOS/Ubuntu/Windows ×
   Node 22.20/24.15 cells. Test installation from the actual public distribution
   repository at its full SHA with the pinned installer, including applicable
   update/removal and preservation checks. Record exact results and limits.
9. After successful gates, publish the new immutable SemVer tag, release assets
   and matching notes. Verify returned asset bytes and checksums. Update Pages
   metadata/checksum records only to describe the released bytes and separately
   verify that deployment. Report actual public URLs and remaining limitations.

Record corrections in a new candidate. Preserve failed attempts and old sums.
Published tags and bytes stay immutable; a published defect requires a new
version. There is no background update of installed Tibicen or project setup.

## Published 1.5.2; Pages verified

[1.5.2](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.2), release ID `437911222`, was published at `2026-11-07T23:27:53Z`. Source `f5bc0a416813c54d3ec21e50f3f5ede0b4be2bb8` binds distribution `df15ae7e0ae67aee2bd278f7e4f265e03437e672` through annotated tag `76c2ec9ab6136e177430c5fa440b1f22309833d2`. [Source CI](https://github.com/warbr1ng3r/tibicen/actions/runs/42424557875), [all six platform cells](https://github.com/warbr1ng3r/tibicen/actions/runs/42424565552) and [publication](https://github.com/warbr1ng3r/tibicen/actions/runs/42425341227) passed. Root accepted all three returned assets and 111 archive files/modes; stable 1.5.1 remains unchanged. Exact public update/recovery/removal and actual agent observations retain their limits in the [release report](evals/results/2026-11-08-release-1.5.2/README.md).

This compatible patch corrects first-setup routing after project-local Tibicen installation while preserving outer user-infrastructure ownership. Inventory, nonempty-project, consent and application-write protections, persisted schemas and dependencies are unchanged. The tenth checksum-index record preserves all nine earlier records, warnings and independence text. [Metadata CI](https://github.com/warbr1ng3r/tibicen/actions/runs/42426687073), [Pages](https://github.com/warbr1ng3r/tibicen/actions/runs/42427301398) and the [20-body audit](https://github.com/warbr1ng3r/tibicen/actions/runs/42427728184) passed for deployed source `2454eda623ad58d1d18e6037fa8aead4a629def2`; deployment `7628813571`, official artifact `13596395958` / SHA-256 `d14d73718e010bbaab659d40e30eb741601f9c82edd2dffbe9a4781c8057f4ed`. All 20 returned bodies matched that artifact without rebuilding. Later documentation-only closure changes neither the deployed source nor published skill assets. No automatic loading or measured human-benefit claim follows.

## Published 1.5.1; Pages verified

[1.5.1](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.1), release ID `437729870`, was published at `2026-11-07T17:33:16Z`. Source `210e786fdac4a7aa90b88cd34e223788f4f097dd` binds distribution `287ef7b22630482aca7996e5a0faad601cede778` through annotated tag `53125f3e60b1f22cc6da6121ac318b2800b0a921`. [Source CI](https://github.com/warbr1ng3r/tibicen/actions/runs/42395772435), [all six platform cells](https://github.com/warbr1ng3r/tibicen/actions/runs/42396159346) and [publication](https://github.com/warbr1ng3r/tibicen/actions/runs/42396865336) passed. Root accepted all three returned assets and 111 archive files/modes; stable 1.5.0 remains unchanged. Exact public update/recovery/removal and two explicitly assisted guidance sessions retain their limits in the [release report](evals/results/2026-11-07-release-1.5.1/README.md).

This compatible patch clarifies generated-service consent and corrects development evaluator file modes. Persisted schemas, approved project scope and the selected memory store are unchanged. The ninth checksum-index record preserves all eight earlier records and warnings. [Metadata CI](https://github.com/warbr1ng3r/tibicen/actions/runs/42397956915), [Pages deployment](https://github.com/warbr1ng3r/tibicen/actions/runs/42398163708) and the [20-body audit](https://github.com/warbr1ng3r/tibicen/actions/runs/42398637168) passed. Pages serves source `c1589cdbd26a5768847578a69d520212ccb04c03`; this later documentation-only closure does not claim a new deployment. No automatic loading or human-benefit claim follows.

## Published 1.5.0 — 7 November 2026 (Moscow)

[1.5.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.5.0), release ID
`437135839`, was published at `2026-11-06T22:43:22Z` (7 November Moscow).
Source `1d0f8a0e65ee966cb3fbddef1bc0c128ed54d441` binds distribution
`0706d7caf6a93b79a117379c1cd5f8cd95effb04` and candidate-02. Annotated tag object
`fb43c8969cc1d384dc6204b1faa68d992ae09323` points to that exact distribution.
The compatible minor adds optional instruction-source, memory-source and supplied
version-impact reports. Persisted schemas, approval/write boundaries and the
selected memory store remain compatible; no project migration is needed.

The 1035-test local gate/one existing skip, standalone 3/3, six platform cells and
three scoped fresh guidance observations passed; independent candidate and
public-delivery reviews: Ship. [Source CI](https://github.com/warbr1ng3r/tibicen/actions/runs/42305982054),
[platform matrix](https://github.com/warbr1ng3r/tibicen/actions/runs/42306168341) and
[publication](https://github.com/warbr1ng3r/tibicen/actions/runs/42306803755) passed
on their first attempts. Public full-SHA replacement/repeat, complete edited-backup
restoration/removal and both installed self-tests passed. All three returned
assets and 111 archive files/modes match candidate-02; root accepted those bytes,
and independent returned-asset review passed: Ship.
Published 1.4.1 stable metadata, assets and tag were preserved; mutable download
counters are outside the comparison.

The [release report](evals/results/2026-11-07-release-1.5/README.md) retains exact
checksums, candidate-01/preparation/grader failures and B3's missing-utility probe
with same-session recovery and stop-wording ambiguity. Fresh sessions explicitly
read the staged skill on one requested route; they do not establish implicit
loading, all-harness compatibility or measured human benefit. Separate Pages
metadata [CI](https://github.com/warbr1ng3r/tibicen/actions/runs/42308227689) and
[Pages](https://github.com/warbr1ng3r/tibicen/actions/runs/42308799044) passed on
`49b41f02fd2cbe8a8fadf2b23cafade97f99739f` (deployment `7612782384`). The
[separate audit](https://github.com/warbr1ng3r/tibicen/actions/runs/42309686805)
matched all 20 HTTP 200 bodies to official artifact `13547711254` without rebuilding.
Root retained the full structured summary; the raw ZIP/body bundle remains in
Actions. Seven locally retained direct bodies agree with the audit. Seven earlier
maintenance objects/warnings remain intact; exact collection/review limits are in
the release report.

## Published 1.4.1 — 2026-11-06 (Moscow)

[1.4.1](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.4.1), release ID
`436136601`, was published at `2026-11-06T05:37:35Z`.
Source `319845f1f1597817807c81579b42250a1f189e7d` binds distribution
`52c0769574e90d7d1a0438996df9da40621b0107` and `1.4.1-candidate-01`.
Verified annotated tag object `4c65b9d0fbb901598bcc7e88a974a54019e583a0`
points to that distribution. The compatible patch shows one changed proposal
region with up to three context lines; full approved bytes, existing approvals
and persisted schemas remain compatible, without migration.

The 930-pass versioned local gate (one default skip), separate standalone 3/3,
22-call affected CLI check, [public CI](https://github.com/warbr1ng3r/tibicen/actions/runs/42168629099) and
[six platform cells](https://github.com/warbr1ng3r/tibicen/actions/runs/42168790859) passed.
Public full-SHA replacement/repeat, complete actual-path edited-backup
restoration/removal and both installed self-tests passed. [Publication](https://github.com/warbr1ng3r/tibicen/actions/runs/42169510847)
passed; all three returned assets matched the frozen candidate: 101 archive
files/modes and 100 payload sums. Independent review: Ship. Published 1.4.0 is preserved.

The [report](evals/results/2026-11-06-release-1.4.1/README.md) retains exact hashes,
G01/A01 failures, corrective observations and synthetic-consent limits. Earlier
working-session cases remain bound to 1.4.0. [Metadata CI](https://github.com/warbr1ng3r/tibicen/actions/runs/42171623358)
and [Pages](https://github.com/warbr1ng3r/tibicen/actions/runs/42171937053) passed on
`afaceb93209bd3e2e6158f18df94cd0a933f1f47` (deployment `7593591037`). The separate
[A2 body audit](https://github.com/warbr1ng3r/tibicen/actions/runs/42174015591) matched all 20 HTTP 200 bodies to
official artifact `13482040631` without rebuilding; six old maintenance objects
and warnings were preserved. Root retained the exact original 10,563-byte structured
summary, not a local full bundle/body download. The report preserves Pages A1 and
its read-only diagnostic courier outcomes. Native/model/MCP behavior and human benefit remain unverified.

## Published 1.4.0 — 2026-11-06 (Moscow)

[1.4.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.4.0) was published at `2026-11-06T00:10:57Z`.
Source `dfc85d75698094d614ac66511c0b0c13fa54c0bf` binds distribution `7b3b08f58276034b1609e44ef393e5f7c0e01a1b` and candidate-01.
Task-aware init/adopt and format-independent local MCP diagnosis are compatible
additions; persisted schemas and existing write/approval boundaries are unchanged.
The 891-pass local gate, [public CI](https://github.com/warbr1ng3r/tibicen/actions/runs/42133771601) and
[six platform cells](https://github.com/warbr1ng3r/tibicen/actions/runs/42134245813) passed. Public universal installation/update/
backup restoration/removal and all three returned assets matched the candidate.
Fresh I1/A1 observations are read-only, source-assisted recommendations, not native
sessions or applied setup. Native activation/connection, model behavior and human
benefit remain unverified.

[Metadata CI](https://github.com/warbr1ng3r/tibicen/actions/runs/42136249664) passed on `e1487697d264eb9e14a03466550342f1ddd105dc`;
[Pages](https://github.com/warbr1ng3r/tibicen/actions/runs/42136931904) deployed the same source (deployment `7588966676`,
`2026-11-06T00:28:15Z`). The [separate audit](https://github.com/warbr1ng3r/tibicen/actions/runs/42137552667) matched all 18 HTTP 200 bodies to
official artifact `13465038486`; official artifact ZIP SHA-256 (78,852 bytes): `fc5f717f1278308aa7c08efa55a7b6990fc7d4c78872ad429b14b1623b36f6e4`.
The returned index SHA-256 is `fb835f18db1717ee3222fa7c6f6972b64e635bfba1040ed35c91e8113c5278e5`; five older records and warnings remain
unchanged. Exact deployment/byte scope is in [MAINTENANCE](MAINTENANCE.md);
identities, assets and limits are in the
[release report](evals/results/2026-11-06-release-1.4/README.md).

## Published 1.3.0 — 2026-11-05 (Moscow)

[1.3.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.3.0) was published at `2026-11-05T19:34:40Z`.
Source `797b96e5306da77e8acc54a28c8a6a8e85b3cfd7` binds distribution `b61a19583dc91ee9e3e795250d733d2cc99e6569` and accepted candidate-02.
Universal installation, explicit skill reading and uncatalogued hints are included;
a catalog entry does not establish native loading or compatibility with every model.

The 843/843 local gate, 42 affected browser scenarios,
[CI 42092841285](https://github.com/warbr1ng3r/tibicen/actions/runs/42092841285) and all six
macOS 15 / Ubuntu 24.04 / Windows 2022 × Node 22.20.0 / 24.15.0 cells of
[workflow 42094073753](https://github.com/warbr1ng3r/tibicen/actions/runs/42094073753) passed.
Public full-SHA universal delivery passed: 4 installer calls, 2 self-tests, 94 payloads;
1.2→1.3 replacement, repeat, complete edited-backup restoration into actual installed
paths and removal preserved the project, later memory, sibling skill and settings.
`skills update` and lock-byte stability were not checked. Trusted Git children had
ordinary OS permissions; child isolation is not claimed.

| Published asset | Bytes | SHA-256 |
| --- | ---: | --- |
| [tibicen-1.3.0.tar.gz](https://github.com/warbr1ng3r/tibicen/releases/download/v1.3.0/tibicen-1.3.0.tar.gz) | 237193 | `86862c77462896229fac1dffd1877953f591a5362e4724b95c41a7ad791ba194` |
| [distribution-SHA256SUMS](https://github.com/warbr1ng3r/tibicen/releases/download/v1.3.0/distribution-SHA256SUMS) | 9795 | `bf589996433f8eb46b83f87cd229fc6ead81af46f0ce50959e4c7c05525bee4d` |
| [SHA256SUMS](https://github.com/warbr1ng3r/tibicen/releases/download/v1.3.0/SHA256SUMS) | 177 | `561fc7e0192909dadbc919e02a2fdcec105cabb448b96d7c701c36cccd7f9c1f` |

All three returned release assets matched the frozen candidate.
[Pages 42096956053](https://github.com/warbr1ng3r/tibicen/actions/runs/42096956053) deployed metadata source `606f5b25f83831c3d9c5e29709d85c32ae0cf7a9`;
a [separate auditor](https://github.com/warbr1ng3r/tibicen/actions/runs/42097697236) matched all 18 actual HTTP 200 bodies to the official artifact.
The four older index objects and warnings were preserved. Exact bindings are in
[MAINTENANCE](MAINTENANCE.md) and the [release report](evals/results/2026-11-05-release-1.3/README.md).
All earlier releases, assets and observations below retain their original facts.

## Published 1.2.0 — 5 November 2026 UTC

[1.2.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.2.0) was published at
`2026-11-05T03:46:37Z` (release ID `434759670`); publication run: [41963669550](https://github.com/warbr1ng3r/tibicen/actions/runs/41963669550).
Frozen public source `fb80e78198e7fe12353fbe8f9319f84ac943f792` binds distribution
`0656f12e00ea83d84229180d331f3178bf253407`. The 804/804 offline gate passed without
skips, as did [frozen-source CI](https://github.com/warbr1ng3r/tibicen/actions/runs/41957289753).
The later metadata source `802c01ece6d7e3fd07f080263e2e19c7537e3a46` passed
[normal CI 41965074048](https://github.com/warbr1ng3r/tibicen/actions/runs/41965074048) before Pages deployment.
The [six platform cells](https://github.com/warbr1ng3r/tibicen/actions/runs/41952044767)
are reused through exact unchanged platform/build/runtime inputs, rather than
represented as a new run. Public full-SHA installation/update/backup restoration/
removal passed for Codex, Claude Code and Cursor, matching all 92 payload files
and preserving projects, later memory notes, sibling skills and external settings.
The initial strict-lock checker failure and corrected separate pass are retained.

Version-aware practice context, clearer adopt diagnosis and nested memory-pointer
recognition are compatible additions/fixes. No persisted-format migration is
introduced by 1.2. Supplied versions are context, not proof of compatibility.
D01/D02 passed independent review only for source-supplied generic reasoning.
Combined D03/D04 observations and final engineering verdict: actual subcriteria of stopped D03 and the separate D04 report accepted / Ship for the frozen candidate and exact publication packet.
D03 stopped on a root collector error after five CLI calls; its report command never ran.
The separate D04 read-only report was independently accepted, without repeating apply.
The original I01 failure, withheld A01 and unexecuted M03 keep their original status.
New native/implicit loading, broader harness support and measured benefit are not claimed.

| Release asset | Bytes | SHA256 |
| --- | --- | --- |
| [tibicen-1.2.0.tar.gz](https://github.com/warbr1ng3r/tibicen/releases/download/v1.2.0/tibicen-1.2.0.tar.gz) | 225604 | `fa33bdfbad280cba71b199671e280d71fcda1fc0b568b66130b0a1036aba47d9` |
| [distribution-SHA256SUMS](https://github.com/warbr1ng3r/tibicen/releases/download/v1.2.0/distribution-SHA256SUMS) | 9582 | `9c4853a038fec91a37ad430e50184ef3364e9ebb1f7569ff2010ba7a39cb70c5` |
| [SHA256SUMS](https://github.com/warbr1ng3r/tibicen/releases/download/v1.2.0/SHA256SUMS) | 177 | `b81625fc6b24efd63a5b655e0f7d58a3fc76e2168e3b43c176daac8d2e527772` |

Returned-byte verification: passed: all three downloaded files match the exact release notes, tag and frozen candidate; 93 archive files/modes and 92 payload checksums match.
Earlier tag/body/asset preservation: passed: the 1.1 tag/body and all three asset metadata/digests remain unchanged.
GitHub reports `immutable: false`; server-enforced immutability is not claimed.
The archive contains 93 regular files; the manifest covers 92 payload files.
Install using the full distribution SHA in [README](../README.md); back up local
skill edits before explicit replacement. Project updates remain separately approved.
See the [release report](evals/results/2026-11-05-release-1.2/README.md) for exact
bindings, assistance and failures. Pages deployment passed and all 18 returned bodies matched the official artifact, as recorded in
[MAINTENANCE](MAINTENANCE.md); project memory's original 1.1 observations remain historical.

## Published 1.1.0 — 4 November 2026 UTC

[1.1.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.1.0) was published at
`2026-11-04T21:02:42Z` (5 November in Moscow). Source
`3166be50a1a3979e600ea08b65694c9255dcb89a` binds the accepted distribution
`7bbd953a020ac4ac4c7dfb99efa59f6e4b195026`.
[Normal CI](https://github.com/warbr1ng3r/tibicen/actions/runs/41911531361) and the
[existing six platform cells](https://github.com/warbr1ng3r/tibicen/actions/runs/41911587517)
passed. Public full-SHA installation/update/backup restoration/removal passed for
Codex, Claude Code and Cursor, preserving registered projects and later memory
notes. All three downloaded release files and 90 payloads matched the frozen
candidate. The 1.0 tag/body/assets remain unchanged. These are observed bindings;
GitHub's release `immutable` flag is false, so server enforcement is not claimed.

Memory is opt-in, with schema compatibility and assisted fresh-session limits in
[project memory](PROJECT_MEMORY.md) and the
[candidate/report follow-up](evals/results/2026-11-04-project-memory/README.md).
Pages is a separate deployment recorded in [MAINTENANCE](MAINTENANCE.md).

## Published 1.0.0 — 4 November 2026

**Published 4 November 2026:** [1.0.0](https://github.com/warbr1ng3r/tibicen/releases/tag/v1.0.0) binds source `4c1be3ecc4126f1531030e51c4a8a56e9a292190` to distribution `e8532bba0582564c93e50de1f55174daaa9bbd34`. [Normal frozen-install CI](https://github.com/warbr1ng3r/tibicen/actions/runs/41779006751) passed; the [platform workflow](https://github.com/warbr1ng3r/tibicen/actions/runs/41779751678) passed all six macOS/Ubuntu/Windows × Node 22.20/24.15 cells. Public full-SHA installations for Codex, Claude Code and Cursor each matched all 86 payload files; 16 version/resource checks, pinned update, backup restoration and removal passed. All three release assets were received with matching hashes; the archive contains 87 regular files and all 86 payload hashes match. These are mechanical delivery checks, not native discovery/loading, application execution, whole-case grades or measured human benefit. Windows command launch remains unsupported; read-only operations are available. Pages deployment and returned-byte verification are complete within the scope recorded in [MAINTENANCE](MAINTENANCE.md).

## Recorded release checks and remaining limits

The owner confirmed [@warbr1ng3r](https://github.com/warbr1ng3r) as core/adapter maintainer and private security-report recipient on 31 October 2026. The private vulnerability reporting route is enabled; see [SECURITY](../SECURITY.md).

- Read-only accessibility of the scoped public project/private GitHub Support routes in the [CoC](../CODE_OF_CONDUCT.md) is recorded in [SECURITY](../SECURITY.md): public routes were reachable, private anonymous routes required sign-in, and the owner could access the form without submitting a report. The confirmed private vulnerability recipient is preserved; no general private conduct inbox or alternate is appointed. Notification delivery remains untested.
- Publication and returned-byte verification of the separate committed Pages advisory/checksum index passed, as recorded in [MAINTENANCE](MAINTENANCE.md). Its alpha and 1.0 records are preserved; GitHub administration is shared.
- The candidate-bound [engineering assessment](evals/ENGINEERING_ACCEPTANCE.md) records technical coverage and acceptance within the declared component, agent and platform scopes, including explicitly permitted unsupported/unverified outcomes and reasons. Native/application evidence and human usefulness retain their reported limits.

The [maintenance procedure](MAINTENANCE.md) and [latest source review](evals/results/2026-11-03-maintenance-review/README.md) cover the appointed maintainer, review cadence and documentation/CLI metadata. They do not establish notification delivery or widen the separately recorded native/application/human evidence. Actual Pages-index publication and returned bytes are separately verified in [MAINTENANCE](MAINTENANCE.md). The adopted [maintenance-channel contract](../openspec/changes/define-maintenance-reporting-and-checksum-channel/specs/maintenance-channels/spec.md) defines separate artifact/publication/origin independence; publication and byte checks under task 3.2 are complete within that recorded scope.

These maintenance/access limits remain after publication of 1.0.0. Maintenance is monthly and
after significant tool changes; changed recommendations need fresh init/adopt checks.

## Voluntary postpublication research

The initial real-work usefulness pilot and human rubric calibration are deferred,
not completed, under the adopted [evidence policy](../openspec/changes/separate-release-evidence-from-usefulness-pilot/specs/product-scope/spec.md).
No owner questionnaire or participant recruitment is a prerelease dependency.
Use the [pilot protocol](PILOT.md) if volunteers become available. Report human
benefit as unmeasured until observed; public discussions and model judgments
do not fill participant records. Human-calibrated studies retain their existing
calibration/cross-check rules and old evaluated outcomes.

Retain the 50 measured sessions / 8 weeks after publication checkpoint and
30-day reuse definitions. Insufficient data requires an explicit recruit,
extend or close decision; it neither proves benefit nor resets the clock.

## Published first alpha

[0.1.0-alpha.1](https://github.com/warbr1ng3r/tibicen/releases/tag/v0.1.0-alpha.1) was published on 27 October 2026 as a limited prerelease; the [configuration page](https://warbr1ng3r.github.io/tibicen/) is live.

- Source: `e0f59a55c7ce7581e402c3e270aa162fa1e0dc52`.
- Distribution: `db03ebc988af1e38ea9f62c02027945ba40660fc`; immutable tag `v0.1.0-alpha.1`.
- Clean-source local gate: 668/668 tests and build passed. [Main CI](https://github.com/warbr1ng3r/tibicen/actions/runs/40437643480) and [Pages](https://github.com/warbr1ng3r/tibicen/actions/runs/40438226284) succeeded.
- Public installation through both SHA and tag matched all 86 distribution files; approved session resume and removal checks passed. Observations cover macOS, Node 24 and Codex.

The public source snapshot omits local development history and private/raw records; the original repository is preserved locally. Ready-to-install skills live in the separate distribution branch. Pin skills 1.7.4 to the full GitHub tree SHA or immutable version tag and select only tibicen-init and tibicen-adopt. In this installer, owner/repo@name selects a skill rather than a Git ref. Release assets and Pages remain separate outputs.

Full technical MVP acceptance, broader component/agent/platform coverage and remaining support arrangements remain open. Human review/pilot is separate voluntary research after publication; no human benefit is claimed.
