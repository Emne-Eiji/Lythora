# Lythora M0.4 — Acceptance Report

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Assignment: Architecture and Implementation Readiness. Documentation and inspection only.

## 1. Work completed

All ten required reports delivered to `D:\Alien_Workspace\AGI Workspace\Lythora\report\M0.4\`:

1. `Lythora_M0.4_M0.3_Findings_and_Reconciliation.md`
2. `Lythora_M0.4_Clean_Room_Implementation_Governance.md`
3. `Lythora_M0.4_Dependency_and_Licence_Policy.md`
4. `Lythora_M0.4_Target_Architecture.md`
5. `Lythora_M0.4_Platform_and_Compatibility_Strategy.md`
6. `Lythora_M0.4_Product_Scope_and_Feature_Boundaries.md`
7. `Lythora_M0.4_Security_Persistence_and_Update_Architecture.md`
8. `Lythora_M0.4_Implementation_Roadmap.md`
9. `Lythora_M0.4_Git_and_Repository_Strategy.md`
10. This acceptance report.

## 2. Evidence inspected

- **M0.3 saved evidence re-measured this turn:** `%TEMP%\identical.txt` (224 blob matches confirmed), `%TEMP%\prov.txt` (256/2/3 first-add author split confirmed).
- **Fresh git checks:** Lythora `LICENSE` blob `0367dca4…` identical to Glint `main:LICENSE` and to `LICENSES/MIT-Upstream.txt` (all standard MIT text) — corrected M0.3's "Lythora-authored" misclassification.
- **Glint `FFmpeg-BUILD.txt`** read directly: LGPL-2.1-or-later, unmodified 9.0.2, `--disable-everything` allowlist build, no GPL components, source published with the release — inputs to the dependency policy's FFmpeg section.
- **Published M0.3 reports** (on `review` branch) used as the starting point per the assignment; their accounting error is documented and corrected in report 1.
- Existing M0.2 conclusions reused without re-investigation (origin unrecoverable; Q1 unresolved; owner chose independent implementation).

## 3. Decisions made using established engineering practice (not escalated)

- **SQLite** for persistence (single-file, transactional, zero-service desktop standard); forward-only migrations; quarantine-and-restart corruption recovery.
- **requestId-based stale-request dropping + AbortSignal cancellation** as the playback state model's concurrency design.
- **Loopback-only media server** with ephemeral port, per-run token, 404-not-403 semantics.
- **Argument-array process launches, no shell interpolation** as a standing security rule.
- **Fresh minisign keypair** at first release; Glint's key/endpoint never referenced.
- **NSIS/WiX default-first packaging decision deferred to implementation evidence**; code-signing certificate flagged as a cost decision at first release, not now.
- **NSIS-vs-WiX, deb/rpm-vs-AppImage** defaults chosen (Tauri bundler output first) with revisit-on-evidence notes.
- **Orphan `app` branch** strategy recommended for clean application history (presented for approval, not executed).
- **MSE failure fallback pre-decided** (FFmpeg transcode path) so the Linux gate cannot block the release unexpectedly.
- Hold-Space boost cap kept at 2× (existing owner decision, not reopened).

## 4. Remaining genuine owner decisions

1. Approve the orphan-`app` git strategy (and later, publication naming).
2. At first release: code-signing certificate budget (Windows) — cost decision.
3. At macOS milestone: Apple developer account — cost decision, well in the future.
4. Store packaging: remain deferred (no action needed now; recorded as deferred).

Everything else in M0.4 was resolved with documented engineering defaults per the efficiency policy.

## 5. Unresolved technical risks (carried, with owners)

- Linux WebKitGTK MSE compatibility: **unknown until prototype M1 runs**; fallback pre-decided; this is the schedule's main risk and it is scheduled first.
- Pre-baseline authorship of the 73 baseline files: Unknown (M0.2); disposition unaffected.
- Crate-level licence re-verification: pending toolchain (first implementation milestone task).
- yt-dlp licence/version verification at adoption time (policy requires it).

## 6. Integrity confirmations

- **No application source or configuration was changed.** All ten deliverables are new files under `report/M0.4/`; no existing file was modified.
- **No Git state was changed:** no commits, no branches created, no pushes, no remote changes, no history operations. The working tree remains on `main` at `32a86f18d23444342f88f1e9207dfe02397309d6`.
- **No dependencies installed, no scaffolding created, no migrations run, nothing published.**
- **No external contact** with any contributor or third party; no re-investigation of the Glint origin.
- Internal consistency: the ten reports share one identity table, one scope list, one milestone numbering (M0–M11 with M-L1 prototype), and the corrected 261-file partition (224+30+2+2+1+2).

**M0.4 complete. Stopped per assignment; awaiting owner review before any implementation.**