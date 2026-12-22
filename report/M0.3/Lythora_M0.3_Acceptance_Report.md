# Lythora M0.3 — Acceptance Report

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Assignment: clean-room replacement inventory and provenance audit (read-only).

## 1. Work completed

All seven required reports delivered to `D:\Alien_Workspace\AGI Workspace\Lythora\report\M0.3\`:

1. `Lythora_M0.3_Repository_Baseline.md`
2. `Lythora_M0.3_File_Level_Replacement_Inventory.md`
3. `Lythora_M0.3_Architecture_and_Subsystem_Replacement_Plan.md`
4. `Lythora_M0.3_Dependency_and_Licence_Inventory.md`
5. `Lythora_M0.3_Assets_Documentation_and_Identity_Audit.md`
6. `Lythora_M0.3_Clean_Room_Implementation_Roadmap.md`
7. This acceptance report.

Headline findings:

- **261 tracked files, every one accounted for.** 224 are byte-identical to a blob in the Glint repository's history (verified by full blob-set comparison: 231 unique Lythora blobs vs 970 Glint objects). 34 more are inherited-or-derived but not byte-identical (regenerated store PNGs, edited manifests, badge variants, derived notices/README). 3 are Lythora-authored and absent from Glint history (`NOTICE`, `PROVENANCE.md`, `LICENSES/MIT-Upstream.txt`); `LICENSE` is standard MIT text with an owner-decision copyright line.
- **Clean-room scope is the whole application tree.** Genuinely Lythora-authored material: 5 files. First-add authorship across the tree: Adham Yasser 256, Agil 2 (`src/home/sections.ts`, `tests/sections.test.ts`), Lythora 3.
- **No GPL/AGPL** in either lockfile; five MPL-2.0 crates (cssparser, cssparser-macros, selectors, dtoa-short, option-ext) are the only weak-copyleft items, all transitive Tauri-stack dependencies with documented file-level obligations.
- **Glint identity is pervasive:** 52 source files contain "glint" (storage keys, env vars, updater endpoint/key, crate/package names, Tauri identifier, Store identity `AdhamEltawil.GlintVideoPlayer`).
- **Recommended strategy:** re-scaffold on the same toolchain with spec-first clean-room process, rather than surgical removal from the current tree.

## 2. Scope compliance

- No project source file was modified, deleted, renamed, overwritten, generated, or moved. All commands were reads: `git log/ls-tree/show/cat-file/rev-list/shortlog`, `Get-Content`, `Select-String`, `git grep`, `Get-FileHash`-free blob comparisons via git plumbing.
- No Git commits, branches, tags, remotes, or pushes were created or modified. Remote state untouched.
- No external contact; no web publication; no tools installed; no packages installed or fetched.
- Working artifacts were confined to `%TEMP%` (`glint_objs.txt`, `identical.txt`, `prov.txt`, `baseline_in_lythora.txt`).

**Disclosure:** after the M0.2 publication task the working tree was left on branch `review`; reaching the audit target required `git switch main`, which restored all 261 tracked files (verified: 261 tracked, clean status, HEAD `32a86f1`). This changed the checked-out branch only; no commit, ref change, or push occurred during M0.3, and `main` remains at `32a86f18d23444342f88f1e9207dfe02397309d6`.

## 3. Validation performed

- Blob-identity comparison reproduced with named commands; the 37 non-matching files were individually explained (inventory §4) — no unexplained file.
- Per-file first-add author scan re-run after a first attempt produced unreliable output; the re-run (256/2/3 split) is consistent with the blob evidence.
- Baseline cross-reference: 73 of the 76 baseline paths tracked in Lythora; the 3 missing (`public/sample/*`) were already excluded in M1A.
- Identity grep, storage-key scan, updater scan, lockfile GPL/AGPL scan, secrets scan: all executed and recorded with file:line evidence.
- Store-asset provenance traced to Glint `7a75616` (generator) and verified absent from every Glint ref (regenerated locally).

## 4. Incomplete items and reasons (declared)

- **Crate-level licence verification pending** — no Rust toolchain on this machine (carried from M0). Recorded in the dependency report with a recommended closing step.
- **npm licence audit pending** — no node_modules and installs out of scope.
- **Fixture generation provenance unknown** — Glint does not document how the `init.mp4` fixtures were produced; dispositioned as regenerate-independently.
- **Store PNG reproducibility unverified** — whether the 28 locally-regenerated PNGs are reproducible from committed inputs was not tested (out of scope; no builds run).
- Legal conclusions are engineering observations about licensing obligations, not legal advice.

## 5. Prohibited actions check

Confirmed: no implementation started, no files removed or replaced, no identity changed, no dependency or manifest changed, no tools/packages installed, no installers or binaries fetched, no licences or attribution files changed, no commits, branches, pushes, PRs, releases, or packages created, no contributor contacted, no M1B/M1C work begun.

## 6. Status

**M0.3 audit complete and ready for owner review.** Implementation awaits explicit authorization plus the four owner decisions listed in the roadmap (§6) and identity audit (§6).