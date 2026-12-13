# Codex Evidence Pack · Public release

[Repository](https://github.com/isar-durganand/ProofPatch) · [Actions](https://github.com/isar-durganand/ProofPatch/actions/workflows/check.yml)

## 13 December 2026
The [first Linux Actions run](https://github.com/isar-durganand/ProofPatch/actions/runs/49132208106/job/151137703612) passed the Node tests and failed at the evidence tab. The test read visibility immediately after the hash change. The fix waits for the visible view using a retrying Playwright assertion and keeps the original condition. The same guard covers return navigation from history.

The owner authorized public release, Actions and a first human-approved PR for the reviewed PP-001 release change. The local rehearsal is documented in [Phase 5](phase-5.md). It is not a hosted review. The public copy uses GitHub's no-reply address for author and committer privacy. All 14 development commits retain their messages, timestamps and parent order. Local paths and browser build details were removed, two environment-specific previews were omitted and the evidence checksum was refreshed. Commit IDs therefore differ from earlier local logs. Historical review IDs are not reusable.

| Original local ID | Public commit |
|---|---|
| cb9426e | [3e72f61](https://github.com/isar-durganand/ProofPatch/commit/3e72f61a3080a926ec618c1dc453b5db6606cdbd) |
| 574c4ec | [37ba5da](https://github.com/isar-durganand/ProofPatch/commit/37ba5daffba7dbded8398101e8674f7f652526d3) |
| 1aa5e96 | [1dadc32](https://github.com/isar-durganand/ProofPatch/commit/1dadc3249f51f639f348eb841798c4c2cd8f2fe8) |
| aa284ed | [6f6d01e](https://github.com/isar-durganand/ProofPatch/commit/6f6d01eb568941d46fdfd5d5c0c49119e13583ab) |
| bcf5529 | [bcf8282](https://github.com/isar-durganand/ProofPatch/commit/bcf8282b961d7a1ccafbd65f41b3f8dba1433247) |
| 498967c | [325bd1a](https://github.com/isar-durganand/ProofPatch/commit/325bd1a323c23bcb483b574cdc648550b31d6b97) |
| 823e440 | [601bd6a](https://github.com/isar-durganand/ProofPatch/commit/601bd6ada17e9acd2b7fa833c1086a1df5233d9d) |
| a534c2b | [c7efc61](https://github.com/isar-durganand/ProofPatch/commit/c7efc613ed73f841d86441f34990dd418ece9dc3) |
| 2bbe612 | [378e490](https://github.com/isar-durganand/ProofPatch/commit/378e49063df4f6b04673bf3535b92d8089e9b8ae) |
| 7d4d790 | [3aef75f](https://github.com/isar-durganand/ProofPatch/commit/3aef75f55c4c41568ee380b0736c7621f3e730d3) |
| 23d7815 | [6e4a294](https://github.com/isar-durganand/ProofPatch/commit/6e4a2940283445a34e3a89d3aa1f214c3429d499) |
| 438db1d | [81942d1](https://github.com/isar-durganand/ProofPatch/commit/81942d163c7fa61bec913d276b73162ab2fa8280) |
| fa09cfb | [2b2d4dc](https://github.com/isar-durganand/ProofPatch/commit/2b2d4dcd51042616b77c7742e460e3a3266b269c) |
| 06a5c03 | [fbd02c3](https://github.com/isar-durganand/ProofPatch/commit/fbd02c3b810d301ef515d7bfd26cdd8afca4a49b) |
