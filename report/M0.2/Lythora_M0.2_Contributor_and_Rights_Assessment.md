# Lythora M0.2 — Contributor and Rights Assessment

**Date:** 2026-12-22 · **Investigator:** Saffron (Perch operator) · **Status:** Investigation only; no external contact, no repository changes.

Evidence labels: **Verified / Corroborated / Unverified / Unknown / Contradicted** (as defined in the recovery report).

---

## 1. Rights holders identified

| Party | Role | Evidence |
|---|---|---|
| **Adham Yasser** (GitHub `Adham-ELtawil`, user id 107622044) | Author of 69 of 70 commits in `Adham-ELtawil/glint`; repository owner; added the MIT license (`0ae659e`); named copyright holder in `LICENSE` ("Copyright (c) 2026 Adham Yasser") | Verified (git log, GitHub API) |
| **Agil** (GitHub `Phanisment0`, user id 221709525; commit email `phanisment@gmail.com`) | Author of 1 commit (`29f3584`, merged via PR #25, 2026-12-06) | Verified (git log, PR API) |
| **"dim0" / Dimitri Vanoverbeke** (GitHub `dim0`, user id unknown-to-us; account created 2011) | Referenced as the author of the pre-baseline repository `dim0/glint@ab23573`; repository now gone; identity, contact, and authorship of the pre-baseline code all unverified | Verified (account exists); Unknown (everything substantive) |
| Possible **"Lumen" predecessor author(s)** | The baseline code contains a migration path from a `lumen.player.v1` storage key, implying an earlier product name; author identity unknown | Corroborated (code evidence), Unknown (identity) |

## 2. Adham Yasser — contributions and licensing authority

### Contributions (Verified)

- 69 of 70 commits on `main` (git shortlog: Adham 75 across all refs including merge sides, Agil 1). All commits after the reconstructed baseline are authored by Adham.
- Every one of the 76 files in the baseline tree `e106802` shows "first added by Adham Yasser" **only because the baseline commit is the tree's entry point**; this is not evidence of his authorship of that content. The baseline commit message itself attributes the content to `dim0/glint`.
- Post-baseline work includes substantial original features: home screen, tags, FFmpeg integration (0.2.0+), equalizer, embedded subtitles, updater, store support, README, CONTRIBUTING, CI, and the current app icon set (`f8f0b8f`).

### Licensing authority — assessment

- **Verified:** Adham is the repository owner and maintainer of `Adham-ELtawil/glint`, and he is the copyright holder named in the repository's MIT license. For code **he wrote** (all post-baseline commits) and for **material he can show he owned or was authorized to license**, his MIT grant is effective going forward.
- **Unknown — the critical gap:** nothing in the available evidence establishes that Adham owned or was authorized to license the **pre-baseline content** imported at `e106802`. He did not author the baseline commit message's referenced source, did not add a license to it before importing (the imported README said "No license is set yet"), and no document shows a license or transfer from `dim0` to him. A repository owner's MIT declaration covers *their own* contributions; it does not, by itself, convey rights to third-party material they incorporated.
- **Do not infer ownership from commit counts, admin rights, or the act of adding LICENSE** — per the assignment's constraint and as a matter of principle. The M0.1 correction stands: written confirmation from Adham is useful **only to the extent his own rights over the relevant material are established**.
- One nuance in Adham's favor (**Corroborated, not proof**): he states the baseline was "reconstructed from Origin," implying he had a working relationship with or possession of the original repository (possibly as a collaborator, or the original may have been his own earlier project — the `lumen` key hints at a rename, and "dim0" may or may not be a distinct third party). If the original `dim0/glint` was in fact **his own earlier project under another account**, the chain-of-title problem largely dissolves. This is a plausible and testable hypothesis, but **no evidence for it exists publicly**, and it must not be assumed.

## 3. Agil — PR #25 contribution assessment

### The contribution (Verified, from git + GitHub PR API)

- PR #25 "Group Home-screen playlist by their first-level subfolders", opened 2026-12-03 by `Phanisment0` (Agil), merged 2026-12-06 by Adham as merge commit `29f3584`.
- PR commits: 4 by Phanisment0 (`0b8fdcc`, `b4e1f4e`, `f749d36`, `67af530`) and 1 by Adham Yasser (`12a67e1`, "Keep empty-folder shelf and first-level subfolder grouping") pushed directly onto the PR branch — i.e. the merged content is **partly Agil's, partly Adham's**.
- Files changed: `src/home/sections.ts` (+36), `src/ui/home.ts` (+38/−8 region), `tests/sections.test.ts` (+60), `CHANGELOG.md`. All three code/test files **exist in Lythora today** and contain the contributed logic (e.g. subfolder-first-segment grouping in `sections.ts`). These files pre-date Agil (they were touched by earlier Adham commits `ee2f5ee`, `0b69206`, etc.), so the contribution is **modifications to existing files**, not new files.
- PR comments show normal review flow (Adham review, Agil revisions); **no license declaration, DCO sign-off, or contribution-terms statement appears in the PR body or comments** (Verified — full PR body and all 6 comments read).

### Contribution terms at the time (Verified)

- `CONTRIBUTING.md` existed before the PR (added 2026-10-25, commit `6126900`) and states: **"By contributing, you agree that your contributions are licensed under the MIT License."** This was in place at `29f3584~1` (checked directly).
- No CLA, no DCO enforcement, no signed-off-by lines in commit messages.
- The merged commit carries `Co-authored-by: Adham Yasser`, acknowledging his direct push to the PR branch.

### Assessment

- **Corroborated (best available):** Agil's contribution was submitted into a repository whose public contribution policy explicitly declared MIT licensing of contributions, after the repository's MIT LICENSE had been in place for ~6 weeks. Under standard open-source practice this constitutes an effective MIT grant for his contribution, but it is a policy statement, not a signed grant, and GitHub does not enforce it.
- **Unverified/Unknown:** Agil's own authorship rights over everything he touched is presumed (he wrote the new logic himself), but his legal identity and willingness to confirm cannot be established from the record. The pre-existing lines of `home.ts`/`sections.ts` he modified remain under the baseline/Adham question, not his.
- **Practical residual risk: low.** The contribution is small (≈130 lines across 3 files), its authorship is cleanly documented in git and the PR, and a confirmatory note from Agil (GitHub `Phanisment0`) would close it. If permission cannot be obtained, replacement is straightforward (the feature is self-contained and could be re-implemented).

## 4. Outstanding permission requirements

1. **Adham Yasser — required for Q1 as a whole.** Two distinct things must be established (see the clearance decision report):
   a. The origin and licensing of the pre-baseline material (`dim0/glint@ab23573`): was it his own earlier work (possibly under the "dim0" account or as "Lumen"), a collaborator's work, or third-party code he incorporated without a license?
   b. If it was third-party: that party's permission (express MIT use/modify/redistribute), or exclusion/replacement of the affected material.
2. **Agil — optional but cheap.** A one-line confirmation that PR #25 was submitted under the repository's MIT contribution terms. Not strictly required if the owner accepts the CONTRIBUTING.md policy as sufficient.
3. **dim0 / Dimitri Vanoverbeke — only if needed.** If the pre-baseline code turns out not to be Adham's, contacting the dim0 account is the remaining channel. Contact information beyond the public GitHub profile is not known and none was sought.

No permission requests have been sent. Draft questions for owner review are in the clearance decision report (§5 of that document).