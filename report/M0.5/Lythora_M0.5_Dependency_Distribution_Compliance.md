# Lythora M0.5 — Dependency and Distribution Compliance

**Date:** 2026-12-23 · **Operator:** Saffron (Perch) · Extends M0.4 Dependency and Licence Policy. Documentation-only; no tools installed, no exhaustive new audit performed.

## 1. FFmpeg: four distribution situations, four compliance postures

M0.4 treated FFmpeg under one heading. It is four distinct situations under LGPL-2.1-or-later, with different obligations:

| Situation | What LGPL-2.1 requires | Lythora posture |
|---|---|---|
| **A. Separate unmodified executable, invoked as a process** (Lythora's plan) | The work shipped must be the program itself (not a wrapper that is "a work based on" it in the linking sense); users must be able to **replace** it with a modified version and have it still work with the program | **Adopted.** Compliance evidence: see §2. Separate-process invocation supports replaceability (discoverable path, no ABI coupling), but per the assignment this alone does not settle compliance — the evidence list below must be complete |
| **B. Linking application code against LGPL libraries** | Relinking/reverse-engineering rights for modified versions; dynamic linking preferred, static linking requires providing object files or equivalent relink means | **Not planned.** If ever considered, it needs its own review; static linking of LGPL libs into the Rust binary is avoided by design |
| **C. Modified or custom-built FFmpeg binaries** | Modified versions are derivative works: licence texts, modification notices, and the same replacement rights apply to the modified build | **Allowed only with full evidence:** patches listed, modification notices shipped, source offer for the modified tree |
| **D. Builds enabling GPL or non-free components** | Would relicense the combined work under GPL terms | **Prohibited without explicit owner approval** (dependency policy Tier E). Build configs must be auditable: an allowlist configure line, checked at build time, not assumed |

### 2. Compliance evidence required for Lythora's FFmpeg distribution (Situation A/C)

For every FFmpeg/FFprobe binary Lythora ships:

1. **Exact version and source revision:** e.g. "FFmpeg 9.0.2, official release tarball + its GPG signature, checksum recorded". If a patch is applied, the patch file and the patched-tree commit.
2. **Build configuration:** the full configure line, toolchain identity and version, target triplet, and the list of enabled components (the allowlist). Generated at build time into a build-manifest file, committed with the release.
3. **Licence and notice files:** LGPL-2.1 text shipped with the distribution; FFmpeg trademark attribution (Fabrice Bellard) with no-endorsement wording.
4. **Corresponding source:** for unmodified builds, a pointer to the official source at the exact version + the build manifest satisfies the corresponding-source duty in practice; for modified builds (Situation C), the modified source or a written source offer per LGPL-2.1 §6. The mechanism is recorded in the release checklist, not left to improvisation.
5. **Build instructions and patches:** reproducible build script + any patches, published with the release.
6. **Distribution method and replacement implications:** binaries shipped as separate executables next to the app; the app discovers them via a documented resource path; users can substitute their own build (documented in release notes). This is the "user can replace the library" right, satisfied architecturally — stated as our interpretation, with the evidence above.
7. **Component audit:** a build-time check that the configured components contain no GPL (`--enable-gpl`/`--enable-nonfree` absent from the configure line; optionally a post-build `ffmpeg -L` / license-report inspection). The check is part of CI, and its output is attached to the release.

**Not assumed:** that separate-process execution alone resolves LGPL obligations. It resolves the *linking* questions; the notice, source-availability, and replacement obligations still require items 3, 4, and 6.

**Provenance rule (clean-room):** Lythora does **not** inherit Glint's FFmpeg binaries, build scripts, or release artifacts. Lythora produces its own builds under this evidence regime. The inherited build doc's *facts* (version, allowlist approach) informed the design; the artifacts and text are not reused.

## 3. yt-dlp: verification requirements

The top-level licence (Unlicense) is necessary but **not sufficient** for a bundled executable's complete licensing position. Required verification at adoption:

1. **Exact version and source revision:** pinned version recorded; source tarball/checksum captured; the pinned release tag's licence file read directly.
2. **Distribution method decision (recorded choice):** standalone executable (PyInstaller-style bundle) vs Python script + user Python. Lythora's plan: **application-managed standalone executable**, version-pinned, because users must not install Python or yt-dlp manually (owner-approved architecture).
3. **Bundled dependency inventory:** the standalone bundle includes yt-dlp's declared dependencies (e.g. brotli, mutagen, pycryptodomex, websockets, requests, etc. — the actual list is read from the pinned release, not guessed). **Each bundled dependency gets its own licence check** under the dependency policy tiers; any GPL/AGPL member blocks adoption pending owner approval; any unknown-licence member blocks adoption until resolved.
4. **Notices and source availability:** Unlicense/public-domain statement shipped; bundled-dependency notices shipped; for any copyleft member that slips through review, its source obligations are met before shipping.
5. **Update integrity and pinning:** updates follow the M0.4 security report: checksum-verified downloads from a controlled channel, user-confirmed application, previous version retained until health check passes; **no auto-download of latest at startup**.
6. **Platform-specific binary provenance:** each platform's bundle is built by Lythora's own CI from the pinned source (not a third-party repack), with the build manifest recorded. Provenance = "built by Lythora from pinned upstream source", documented per release.

## 4. General dependency adoption record (replaces M0.4 §2 template with the fuller fields)

One record per new dependency, stored in `report/dependency-approvals/`, fields:

| Field | Content |
|---|---|
| Name, version, source | Exact identity; registry/URL; resolved version from lockfile |
| Purpose | Why Lythora needs it; which subsystem uses it |
| Direct / transitive | Status + pulling dependency if transitive |
| Licence identifier + authoritative source | SPDX id; where the licence text was read (repo file at the version tag / registry metadata), not a search snippet |
| Bundled or runtime-distributed | Shipped in installer / fetched at runtime / build-only (not distributed) |
| Notices / source obligations | What ships in THIRD_PARTY_NOTICES; source-offer needs |
| Security & maintenance | Last-release recency, maintainers, known CVE posture at adoption, update cadence |
| Approval outcome + reviewer | Approved / Approved-with-conditions / Rejected; date; reviewer |

**Process rule:** no dependency enters a manifest or a bundle without a completed record. CI runs the licence audit on every build; an unapproved licence fails the build.

## 5. What needs fresh verification (and what does not)

**Needs fresh verification before implementation:**
- The five MPL-2.0 crates (cssparser, cssparser-macros, selectors, dtoa-short, option-ext): confirm they still enter the re-resolved graph; record source-availability statements.
- The chosen Tauri plugin set (updater, dialog, + any added): per-plugin licence + capability review.
- yt-dlp pinned version + its bundled dependency inventory (§3 in full).
- FFmpeg build manifest for Lythora's own builds (§2 in full).
- SQLite binding crate (rusqlite or chosen alternative): licence + bundled-SQLite licensing confirmation.

**Does NOT need re-audit (M0.4 evidence adequate):**
- The permissive Rust ecosystem crates already inventoried (no GPL/AGPL found in either lockfile at M0.3).
- npm dev tooling (MIT-family, not distributed).
- Roboto via @fontsource (OFL-1.1, standard notice path).

Rationale: re-auditing stable, well-evidenced ecosystems wastes the milestone; the verification budget goes to version-specific and bundle-specific risks (§5 list), which is where licence problems actually hide.

## 6. Release checks (gate items)

Before any release: (1) dependency approval ledger complete for every shipped component; (2) FFmpeg build manifest + component audit attached; (3) yt-dlp bundle inventory + notices attached; (4) THIRD_PARTY_NOTICES regenerated from the ledger; (5) licence audit CI green. Missing any of these blocks the release, independent of feature status.