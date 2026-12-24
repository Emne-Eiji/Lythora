# Lythora M0.5 — Acceptance Report

**Date:** 2026-12-23 · **Operator:** Saffron (Perch) · Assignment: Implementation Contract Corrections. Documentation-only.

## 1. Deliverable inventory

Eight required documents in `report/M0.5/`, all complete and non-empty:

1. `Lythora_M0.5_Playback_Rate_Contract.md` — three-field rate model, ten-case contract, transition and test rules.
2. `Lythora_M0.5_Remote_Stream_and_Media_Server_Contract.md` — proxy architecture, auth, SSRF-validated redirects, expiry refresh, lifecycle, typed errors, test list.
3. `Lythora_M0.5_Linux_M-L1_Acceptance_Contract.md` — two testable tracks, measurable thresholds, test media, explicit release rule.
4. `Lythora_M0.5_Dependency_Distribution_Compliance.md` — FFmpeg four-situation regime, yt-dlp verification, adoption record, release gates.
5. `Lythora_M0.5_Licence_and_Notice_Disposition.md` — final-tree disposition of LICENSE / MIT-Upstream / NOTICE / PROVENANCE.
6. `Lythora_M0.5_Clean_Room_Implementation_Boundary.md` — prospective boundary, mandatory provenance gates, honest historical statement.
7. `Lythora_M0.5_Decision_Record.md` — consolidated decisions classified OWNER / TECH / RECOMMEND / DEFERRED.
8. `Lythora_M0.5_Acceptance_Report.md` — this document.

Plus one bridging document: `M0.4_Corrections_Addendum.md` (cross-reference table; M0.4 files themselves untouched).

## 2. M0.4 issues resolved

- **Workstream A:** rate/boost conflation resolved with an exact calculation and per-case contract; the 2× cap preserved; `selectedRate` never overwritten by boost.
- **Workstream B:** remote delivery architecture decided (loopback proxy), with header auth, per-hop redirect validation, expiry refresh, registration cleanup, and a typed error model.
- **Workstream C:** M-L1 made two-track and measurable; release rule made explicit; per-format-per-target claim discipline defined.
- **Workstream D:** FFmpeg and yt-dlp verification requirements specified; separate-process execution no longer assumed to settle LGPL compliance; adoption record expanded.
- **Workstream E:** `LICENSES/MIT-Upstream.txt` disposition decided (remove at completion; no legitimate remaining function); licence/notice structure defined.
- **Workstream F:** boundary clarified with mandatory pre-acceptance provenance checks and accurate historical wording.
- **Git strategy:** orphan `app` branch approval recorded (owner decision), branch not created.

## 3. M0.4 issues left unresolved (deliberately)

- Crate-level licence re-verification (needs toolchain; first implementation milestone).
- Pre-baseline authorship of baseline files (Unknown; disposition unaffected).
- Copyright-holder string for `LICENSE` (owner input at completion).
- Code-signing budget, Apple account, Store packaging (deferred to their milestones; not blockers).

## 4. Traceability to owner-approved decisions

Every M0.5 document traces to the binding decisions listed in the assignment §1 and recorded in the Decision Record §1: independent implementation (governance + boundary reports), MIT for Lythora code (licence disposition), platform order and Linux MSE gate (M-L1 contract), no telemetry (remote-stream and security contracts), rate range and 2× cap (rate contract), no data migration (unchanged from M0.4 security report), new identity/key (unchanged), licence tiers (compliance report), documentation-only `review` (this assignment), no inherited history on the app branch (decision record §2).

## 5. Technical references consulted

- OWASP SSRF Prevention Cheat Sheet; MDN Range requests, CORS, Media Source Extensions; RFC 9110/9111; Tauri 2 documentation (updater, capabilities); yt-dlp project documentation (licence and extraction behaviour, to be re-verified at the pinned version during adoption). Cited inline in the remote-stream report §9; no protocol guarantee is asserted beyond these sources.

## 6. Scope confirmations

- **No application implementation was performed.** All work is documentation under `report/M0.5/`.
- **No source or configuration files were modified.** No application-tree file was edited, created, moved, or deleted; M0.4 reports are preserved unmodified (verified: only new files under `report/M0.5/` exist).
- **No Git history or branch changes were made.** No commits, no branch creation (including the approved `app` branch), no pushes, no remote changes. Working tree verified on `main` at `32a86f18d23444342f88f1e9207dfe02397309d6` before and after.
- **No dependencies installed, no tools installed, no builds run, no third parties contacted.**

## 7. Remaining risks

1. Linux MSE viability is still unknown until M-L1 runs (scheduled early by design; fallback pre-specified).
2. yt-dlp's bundled-dependency licence inventory could surface a Tier-E member; the compliance report's blocking rule handles it, but it is a genuine adoption risk.
3. Remote-stream contract assumes resolver-provided expiry metadata exists for the chosen yt-dlp output formats; if a format lacks it, the refresh path degrades to fail-and-retry (documented in the contract §5).

## 8. Recommended next milestone

Owner review of M0.5, then authorization of **M0 (repository + toolchain bootstrap)** on the approved orphan `app` branch, with **M-L1 (Linux MSE/fallback prototype)** scheduled to start immediately after M0 lands — it is the schedule's critical knowledge item.

**M0.5 complete. Stopped per assignment; no implementation begun.**