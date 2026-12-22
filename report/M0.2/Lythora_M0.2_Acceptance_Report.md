# Lythora M0.2 — Acceptance Report

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · **Assignment:** M0.2 Original Source Recovery and Rights Clearance Investigation.

---

## 1. Work completed

- **Workstream A (recovery):** 16 recovery channels tested for `dim0/glint@ab23573` — GitHub API (repo, user, repos list, commit lookups in both known forks), HTTPS redirect check, repository name search, fork enumeration, Internet Archive CDX, Software Heritage (origin lookup + search + revision lookup), web searches, and local git forensics (`fsck --lost-found`, packed-refs, reflogs, all refs). Result: original unrecoverable; documented with per-channel evidence.
- **Workstream B (original licensing):** Established from the git object store that the baseline tree `e106802` contains **no license file, no headers, and a README stating "No license is set yet"**; MIT exists only from `0ae659e` onward. No archived license state exists to recover.
- **Workstream C (Adham):** Full contribution and authority analysis, including the "Lumen" predecessor-key evidence and the explicit refusal to infer ownership from commit counts or LICENSE authorship.
- **Workstream D (Agil / PR #25):** Complete PR record retrieved and read (body, 5 commits incl. Adham's direct push `12a67e1`, all 6 comments, timeline); CONTRIBUTING.md MIT terms verified as in force at `29f3584~1`; affected files confirmed present in Lythora.
- **Workstream E (file provenance):** All 261 Lythora files bucketed: 73 baseline-origin present, 3 baseline-origin excluded (sample assets, checksums recorded), ~185 post-baseline Adham files, Agil's 3-file modification layer, third-party inventory unchanged.
- **Workstream F (clearance):** Outcome 2 recommended with a three-branch decision tree keyed to Adham's answer; unsent permission-request draft prepared for owner review; explicit next-action list.
- **New corroborating finding:** the baseline code's `lumen.player.v1` legacy storage key indicates the imported code is a rename of an earlier "Lumen"-era project — strengthening the M0 conclusion that the baseline is not Adham's original composition. The predecessor repository was not identified.

## 2. Scope compliance

- ✅ No source code, config, license, or attribution file modified in either repository.
- ✅ No commits, branches, tags, remotes, pushes, or history operations. Lythora remains at `32a86f1` with no remote; Glint clone untouched (read-only git commands; `git fsck --lost-found` wrote nothing — no dangling objects found).
- ✅ No public distribution, releases, packages, or archives created.
- ✅ **No external contact.** No email, issue, PR comment, or message sent to Adham, Agil, dim0, or anyone. The permission request exists only as an unsent draft inside the clearance report.
- ✅ No inherited files deleted or replaced. No M1B/M1C work.
- ✅ Web research used only public, read-only channels (GitHub API reads, archive.org CDX, Software Heritage API, web search). No archival downloads were needed, so no temporary investigation copies or checksummed downloads were created.
- ✅ Deliverables written only to the designated directory `report/M0.2/` (5 files). Report directory policy followed (versioned names, no overwrites of earlier reports).
- ✅ No legal conclusions presented as professional legal advice; the clearance report carries an explicit caveat.

## 3. Validation performed

- Every git claim re-verified directly against the local clone during M0.2 (root commit hash/author/tree, LICENSE introduction commit, PR merge commit contents, per-file first-add authors, blob-hash comparison of baseline vs current icons, baseline-path diff against Lythora's tracked files). No prior-audit statement was carried forward without rechecking.
- Every GitHub API claim retrieved live on 2026-12-22 (repo 404s, PR #25 full record, forks, user records, commit 422s).
- Cross-checks: baseline file count (76) vs Lythora tracked files (261) vs exclusion list (3) reconciles exactly; Agil-touched files confirmed present in Lythora by content search; current icon blob confirmed identical between Glint main and Lythora and different from the baseline blob.
- Discrepancy vs earlier audit: M0 stated "70 commits"; `git rev-list --count main` confirms 70 on main (shortlog shows 76 Adham entries across all refs due to PR-side commits — not a contradiction, noted for accuracy).

## 4. Incomplete investigations and reasons

| Item | Reason |
|---|---|
| Ultimate authorship of baseline content | Original repository unrecoverable; only resolvable via Adham (or dim0) disclosure — outside this assignment's no-contact constraint |
| Identity of the "Lumen" predecessor project | No public trace found; same resolution path as above |
| Line-level (per-hunk) authorship inside heavily modified files | Not attempted; bucket-level provenance is the defensible granularity without the original history, and per-hunk analysis would not resolve the licensing question |
| Exhaustive 2,817-result repo-name search | First page of exact-name matches reviewed; targeted SHA/fork/archive channels already exclude the practical mirror scenarios |
| Crate license verification | Carried to M1C as previously planned; out of M0.2 scope |

## 5. Confirmation of no prohibited actions

Confirmed: no source modifications, no git history operations, no pushes, no external contact, no distribution, no deletions or replacements, in either `D:\Alien_Workspace\AGI Workspace\Lythora` or `D:\Alien_Workspace\AGI Workspace\Glint`. The only filesystem changes made by this assignment are the five new report files under `Lythora\report\M0.2\`, which are untracked and uncommitted.

## 6. Deliverables index

1. `Lythora_M0.2_Original_Source_Recovery.md` — recovery attempts, baseline identity, license recovery.
2. `Lythora_M0.2_Contributor_and_Rights_Assessment.md` — Adham, Agil, dim0, permission requirements.
3. `Lythora_M0.2_File_Level_Provenance.md` — file buckets, exclusions, third-party inventory, limits.
4. `Lythora_M0.2_Q1_Clearance_Decision.md` — Outcome 2 recommendation, unsent draft, owner actions, distribution status.
5. `Lythora_M0.2_Acceptance_Report.md` — this document.

**Handoff:** awaiting owner review and explicit authorization. No further action will be taken on Q1 without it.