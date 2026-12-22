# Lythora M0.3 — Repository Baseline

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · **Assignment:** Clean-room replacement inventory and provenance audit (read-only).

Labels: **Verified** (direct evidence) / **Corroborated** / **Unverified** / **Unknown**.

---

## 1. Repository state at audit time (Verified)

| Item | Value |
|---|---|
| Local repository | `D:\Alien_Workspace\AGI Workspace\Lythora` |
| Branch at audit start | `review` (left over from the M0.2 publication task) |
| **Action taken** | `git switch main` — required to audit the application tree; **branch switch only**, no content change. Disclosed here and in the acceptance report. |
| Branch during audit | `main` |
| HEAD commit | `32a86f18d23444342f88f1e9207dfe02397309d6` ("Initial Lythora repository…") — unchanged, matches the accepted M1A commit |
| Remotes | `origin` → `https://github.com/Emne-Eiji/Lythora.git` (fetch+push; configured during the authorized M0.2 publication) |
| Tags | none |
| Local branches | `main`, `review` (orphan, M0.2 reports only) |
| Working tree | clean except untracked `.perch/` (agent config) and `report/` (audit output). No modified or staged files. |
| Tracked files | **261** |
| Commits on main | 1 (parentless) |

## 2. Untracked material (Verified)

- `.perch/` — `mcp.json`, `PERCH.md` (agent configuration; never commit).
- `report/Lythora_M1A_Acceptance_Report.md`, `Lythora_M1A_Implementation_Report.md`, `Lythora_M1A_Provenance_and_License_Validation.md` — M1A audit reports (uncommitted by design).
- `report/M0.2.zip`, `report/M0.2/*.md` — M0.2 outputs (published to `review`; the zip is a local convenience copy).
- `report/M0.3/` — this audit's own reports (created after the initial status check).

None of the untracked material is application code.

## 3. Application version and package identity (Verified)

- `package.json`: **name `glint`**, version `0.1.0`, `"author": "Adham Yasser"`, `"license": "MIT"`, description "A fast desktop video player with a YouTube-style interface".
- `src-tauri/Cargo.toml`: crate **`glint`** / lib `glint_lib`, version `0.1.0`, authors `["Adham Yasser"]`, license MIT.
- `src-tauri/tauri.conf.json`: **productName `Glint`**, version `0.2.6`, **identifier `app.glint.player`**, publisher "Adham Yasser", window title "Glint", updater endpoint `https://github.com/Adham-ELtawil/glint/releases/latest/download/latest.json` with Glint's minisign public key and `requireSignedVersion: true`.
- The manifests declare `license: MIT` — this is Glint's declaration inherited verbatim; per the assignment, it is **not** treated as proof that inherited content is MIT-licensed (see M0.2).

## 4. Change since the accepted M1A commit (Verified)

None. HEAD is still `32a86f1`; no commits, no tracked-file changes, no branch creation, no remotes changed, no pushes during this audit. The only Git operations were the read-only status checks and the `main` branch switch described in §1.

## 5. Remote state (Verified via GitHub API / ls-remote, 2026-12-22)

- `Emne-Eiji/Lythora` exists, public, default branch pointer currently resolves to `review` (because the repository was empty before the M0.2 push).
- Remote refs: `refs/heads/review` → `ef98c819…` only. No remote `main`. Nothing was pushed or changed during M0.3.
- Owner note: the default-branch pointer should be reset once a `main` is eventually pushed post-Q1.