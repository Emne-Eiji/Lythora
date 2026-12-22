# Lythora M0.2 — Original Source Recovery (dim0/glint)

**Date:** 2026-12-22 · **Investigator:** Saffron (Perch operator) · **Status:** Investigation only. No source, license, git, or remote changes in either repository. No external contact made.

Evidence labels used throughout: **Verified** (direct, reliable evidence), **Corroborated** (multiple independent sources, not conclusive), **Unverified**, **Unknown**, **Contradicted**.

---

## 1. Objective

Recover the original `dim0/glint` repository and its baseline commit `ab23573047550a73f926dccbfa86576574b31c36`, referenced by the reconstructed baseline commit `e106802` in the inherited Glint repository, in order to establish the licensing state of the pre-baseline material (Q1).

## 2. Recovery attempts (all performed 2026-12-22)

| # | Channel | Target | Result | Label |
|---|---------|--------|--------|-------|
| 1 | GitHub API `GET /repos/dim0/glint` (`gh api`) | repository | **404 Not Found** | Verified |
| 2 | Direct HTTPS `https://github.com/dim0/glint` | page | **404, no redirect** (a rename would redirect; it does not) | Verified |
| 3 | GitHub API `GET /users/dim0` | user | User **exists**: login `dim0`, display name **Dimitri Vanoverbeke**, account created 2011-02-10 | Verified |
| 4 | `GET /users/dim0/repos` | dim0's repos | 13 repositories, **none named glint**; all infrastructure/DevOps-themed (ansible, puppet, k8s, vagrant) | Verified |
| 5 | GitHub repo search `q=glint+user:dim0` | search | 0 results | Verified |
| 6 | GitHub commit lookup `ab235730…` in `Adham-ELtawil/glint` | commit | **422 "No commit found"** | Verified |
| 7 | GitHub commit lookup `ab235730…` in the only other fork `26730195/glint` | commit | **422 "No commit found"** | Verified |
| 8 | GitHub search: all repos named `glint` (2,817 total, first 62 exact-name matches reviewed) | mirrors | **No repository owned by `dim0`**; no fork of a `dim0/glint` found among exact-name matches | Corroborated (page-1 review; 2,817 total includes case/substring matches) |
| 9 | Forks of `Adham-ELtawil/glint` (`GET /forks`) | forks | 2 forks: `Phanisment0/glint` (Agil's, created 2026-12-03) and `26730195/glint` (created 2026-12-09). Both forked **after** the reconstructed baseline; neither contains `ab23573` | Verified |
| 10 | Internet Archive CDX (`web.archive.org/cdx` for `github.com/dim0/glint*`) | snapshots | **No captures** returned | Corroborated (query returned empty; archive coverage is not exhaustive) |
| 11 | Internet Archive CDX for `github.com/Adham-ELtawil/glint*` | snapshots | No captures returned either — the absence is consistent with the CDX query behaving uninterestingly for github.com URLs, so this row is weak evidence; rows 1–8 carry the weight | Weak/Corroborated |
| 12 | Software Heritage API: origin `https://github.com/dim0/glint` | archive | **404 — origin never archived** | Verified |
| 13 | Software Heritage origin search `glint` | archive | 31 results, **none is `dim0/glint`** or an obvious predecessor video-player repo | Verified |
| 14 | Software Heritage revision lookup for `e106802d…` and origin `Adham-ELtawil/glint` | archive | Both **404** — the successor repo is also unarchived, so no independent snapshot exists of the reconstructed baseline either | Verified |
| 15 | Web search (`"dim0/glint"`, `"ab23573"`, related terms) | public references | **No references** to a `dim0/glint` repository found | Corroborated (absence of evidence) |
| 16 | Local Glint clone git forensics: `git fsck --lost-found`, packed-refs, all refs | local objects | Clean clone from `Adham-ELtawil/glint`; **no unreachable objects, no reflog entries predating the clone, no `dim0` remote ever configured** | Verified |

**Conclusion of Workstream A:** The original `dim0/glint` repository and commit `ab23573` are **not recoverable** from any channel available on 2026-12-22. The `dim0` GitHub account exists (Dimitri Vanoverbeke) but hosts no glint repository; the repository was deleted, made private, or the reference is to something that no longer exists anywhere public. **Label: Unknown** as to what happened; **Verified** as to unrecoverability today.

## 3. Baseline identity: `dim0/glint@ab23573` vs reconstructed `e106802`

Facts established from the local clone (all **Verified**):

- `e106802d8d6bfb49b8c451acea8d209622618d55` is the **parentless root commit** of `Adham-ELtawil/glint`, authored and committed by Adham Yasser, 2026-10-24 01:07:00 +0300. Tree `3af409d1…`, 76 tracked files.
- Its message: `Baseline: dim0/glint@ab23573047550a73f926dccbfa86576574b31c36 (reconstructed from Origin)`.
- The GitHub repository `Adham-ELtawil/glint` was created 2026-10-24T15:05:19Z (API metadata) — i.e. roughly **14 hours after** the baseline commit was authored, consistent with a local-first history imported wholesale.
- Because `ab23573` is unreachable on GitHub, **the identity of `e106802`'s tree with `ab23573`'s tree cannot be independently verified**. The claimed relationship rests entirely on the baseline commit message written by Adham Yasser. **Label: Unverified** (plausible, self-consistent, but not independently corroborated).

### Internal corroboration that the baseline is a genuine import of earlier work

Although `ab23573` itself cannot be checked, the baseline tree contains strong internal evidence that it is **not** an original composition by Adham Yasser but a snapshot of an earlier, differently-named project:

1. **`lumen.player.v1` legacy storage key** — present at `e106802` in `src/player/resume-store.ts` (`LEGACY_RESUME_STORAGE_KEY = "lumen.player.v1"`, with migration code and tests). A freshly written project would not ship a migration path for a predecessor product's storage key. This indicates the imported code was renamed from a product called **"Lumen"**. (Verified, with Corroborated interpretation.)
2. **The baseline README states in its License section: "No license is set yet. Add one before distributing installers."** (Verified — quoted directly from `git show e106802:README.md`.)
3. The baseline imports a "YouTube-like brand mark" icon that Adham later replaced (`f8f0b8f`, 2026-10-24) — the baseline icon blob (`8b1c465…`) differs from the current one (`9f4a1ad…`), confirming the current icons are **not** inherited from the baseline. (Verified.)

A web search for a predecessor "Lumen" Tauri video player repo produced no results; the predecessor repository was not identified. **Unknown.**

## 4. Historical license recovery

Attempted for the original repository; result: **nothing recoverable.**

- No LICENSE file exists at `e106802` (verified: `git show e106802:LICENSE` → path does not exist).
- No license file, license statement, per-file SPDX header, or copyright header exists anywhere in the baseline tree (76 files; M0 audit's grep for `Copyright (c)`/`SPDX-License` across the repository found attribution only at repository level, and nothing at baseline level).
- The baseline README explicitly says **no license is set** (see §3).
- No archived copy of `dim0/glint` exists to check (Workstream A).

**Licensing state of the pre-baseline material: Unknown.** The only defensible statement is: the code entered `Adham-ELtawil/glint` in a commit whose own README declared no license, from a source repository that is gone, with no verifiable license evidence at any point before `0ae659e`. This matches the M0/M0.1 audit finding; M0.2 attempted to close the gap and **could not**.

## 5. What would change the conclusion

Any one of: (a) `dim0` restoring or handing over the repository (or an archive of it); (b) Adham Yasser producing the `Origin` remote/repo he reconstructed from, with its history and any license state visible; (c) a third-party archive (SWH has none today; a private backup by either party would be the realistic source). None of these is currently in evidence.

## 6. Evidence limitations

- The GitHub repo-name search reviewed the first page of exact-name matches out of 2,817 loose results; a renamed or heavily-obscured mirror cannot be fully ruled out, though every targeted channel (commit SHA lookups, forks, archives) came up empty.
- Internet Archive CDX queries returned nothing even for the live repository, so archive.org coverage of GitHub pages is effectively untested here; treat row 11 as weak.
- "dim0" as an identity: the GitHub account (Dimitri Vanoverbeke, active since 2011, DevOps repos) is the only candidate. Whether he authored the pre-baseline Glint code, and whether he is the same person as any "Lumen" author, is **Unknown**. No contact was made or attempted.