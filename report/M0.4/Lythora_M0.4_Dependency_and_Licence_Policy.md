# Lythora M0.4 — Dependency and Licence Policy

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Documentation-only.

`THIRD_PARTY_NOTICES.md` (Glint's, used as a research reference) is **not** treated as proof of Lythora's obligations. Every dependency Lythora actually ships gets its own verified entry. The owner's position: established third-party licences are acceptable when obligations are properly met; permissive-only is not a requirement.

---

## 1. Licence acceptance tiers

| Tier | Licences | Policy |
|---|---|---|
| **A — Permissive** | MIT, Apache-2.0 (v2 only for new adoption), BSD-2/BSD-3-Clause, ISC, Zlib, 0BSD, CC0-1.0, MIT-0, BSL-1.0, Unicode-3.0, Python-2.0 | **Accept after verification.** Obligation: retain copyright/licence notice in distribution. Apache-2.0: retain NOTICE and state modification if modified. |
| **B — Font exception** | SIL OFL-1.1 | **Accept for fonts.** Obligation: retain font copyright notice + licence text; renamed-version rule only applies if the font is modified (we don't modify fonts). |
| **C — Weak copyleft** | MPL-2.0 | **Accept with review.** File-level copyleft: unmodified use from a package registry is fine; when distributing binaries, the MPL-covered file sources must be available under MPL-2.0 at the shipped version. Obligation: notices + source-availability statement naming the exact crates/versions. |
| **D — Strong-ish copyleft for libraries** | LGPL-2.1-or-later | **Accept with review, case by case.** Key questions per component: distribution method (separate process vs linked library), relinking/replacement rights, corresponding-source availability, notice text. |
| **E — Restricted** | GPL-2.0/3.0, AGPL-3.0, SSPL, any "source-available" non-OSI licence | **Require explicit owner approval before adoption.** AGPL network provisions are incompatible with a no-telemetry desktop app's simplicity claims; GPL in a linked library would impose source-release duties on the whole. |
| **F — Unknown/inadequate** | No licence, unclear dual licence, unverifiable metadata, custom terms | **Do not adopt until resolved.** |

Dual licences ("MIT OR Apache-2.0"): accept, record the chosen variant. Copyleft OR commercial: evaluate the copyleft branch as if chosen.

## 2. Dependency approval procedure

No dependency enters a Lythora manifest without a completed entry. Template (one row per dependency, stored in `report/dependency-approvals/`):

1. **Exact identity:** name + resolved version (from lockfile, not a range).
2. **Direct or transitive:** if transitive, the direct dependency that pulls it in.
3. **Licence identifier:** SPDX, from the package's own metadata (cargo `license` field / npm `license` field), cross-checked against the repository LICENSE file at that version's tag.
4. **Authoritative evidence:** registry URL + version tag + where the licence text was read.
5. **Distribution and linking method:** compiled into the binary / separate process / font asset / web asset; dynamically or statically linked.
6. **Required notices and source availability:** what ships in `THIRD_PARTY_NOTICES.md`, and any source-offer mechanism needed.
7. **Obligations and compliance evidence:** checklist completed (notices included, sources offered where required, no field-of-use restrictions violated).
8. **Approval status:** Approved / Approved-with-conditions / Rejected, with date and approver.

Verification method at implementation time (tooling becomes available then): `cargo metadata` / `cargo-deny` licences check for Rust, `npm ls --license` / licence-audit tooling for npm. M0.3 deferred these because no toolchain existed on the audit machine; the first implementation milestone installs the toolchain and runs the audit as its first task.

## 3. Re-audit economy

Do **not** re-audit what is already adequately evidenced:

- **Already adequate (from M0.3, no GPL/AGPL found):** the permissive Tauri/Rust ecosystem crates (tauri, serde, tokio, axum family, etc.) and npm dev tooling (Vite, TypeScript, ESLint, Vitest, Prettier — all MIT-family, not distributed). Version *pins* will be re-resolved at scaffolding; licence status of these ecosystems is stable and well-known.
- **Needs fresh verification (version- or build-specific):**
  - The five MPL-2.0 crates (cssparser, cssparser-macros, selectors, dtoa-short, option-ext) — confirm they still enter the graph at the re-resolved versions and record source-availability statements.
  - The chosen Tauri plugin set (updater, dialog, any new ones) — per-plugin licence and capability review.
  - **yt-dlp** (see §5) — new dependency class, full approval entry required.
  - Any new dependency introduced during implementation — full procedure, no exceptions.

## 4. FFmpeg — verified configuration and obligations (Verified from Glint's build doc)

The inherited build doc (`FFmpeg-BUILD.txt`, byte-identical in both repos) documents: unmodified FFmpeg 9.0.2 release tarball, LGPL-2.1-or-later, built with llvm-mingw static/UCRT, **`--disable-everything` with an explicit allowlist**: `--enable-protocol=file,pipe`, `--disable-network`, no GPL or nonfree components enabled, demuxers/decoders limited to common containers/codecs plus extra audio decoders. Source tarball and build script published with the release (tag `ffmpeg-9.0.2-glint2`).

What Lythora must do with this:

1. **Do not inherit Glint's binaries or build script.** They are Glint-distributed artifacts under a Glint release. Lythora builds or obtains its own FFmpeg builds.
2. **LGPL-2.1 obligations are real and must be met even for separate executables.** Shipping an unmodified LGPL program as a separate process that the app invokes is the standard compliant pattern, but "separate executable" alone does not discharge everything:
   - Ship the LGPL-2.1 text with the distribution (retain `FFmpeg-LGPL-2.1.txt`).
   - Provide corresponding source: for an unmodified build, pointing at the official FFmpeg 9.0.2 source + the exact build configuration used is the accepted mechanism. Lythora publishes its own build configuration/script with the release.
   - **User replacement right:** the binaries must be replaceable by the user with a modified build (separate-process invocation with a discoverable path supports this; document it).
   - No GPL components in the build (the allowlist approach guarantees this; verify at build time, don't assume).
3. **Build configuration is a Lythora decision.** Lythora specifies its own allowlist (starting point: file/pipe protocols, no network in ffmpeg itself — network goes through yt-dlp; codecs per the supported-format spec).
4. **Attribution:** FFmpeg is a trademark of Fabrice Bellard; notices must not imply endorsement.
5. **Linux:** distro-provided ffmpeg or a Flatpak-bundled build would shift obligations; since Flatpak is deferred, Linux releases bundle/obtain builds under the same policy.

## 5. yt-dlp (planned dependency)

- **Licence:** Unlicense (public-domain equivalent) — Tier A equivalent; verify at adoption time against the release tag.
- **Form:** application-managed, version-pinned sidecar (owner-approved architecture). Obligations: retain the Unlicense/public-domain statement in notices.
- **Risks to record:** yt-dlp's own update cadence vs YouTube changes (handled by its independent update lifecycle); legal/ToS considerations of YouTube downloading are the owner's accepted architecture per the approved direction — implementation scope excludes DRM circumvention, cookie extraction, and credential handling.
- **Verification needed before adoption:** licence check at pinned version, binary distribution channel decision (own release assets vs bundled), signature/checksum verification design (covered in the security report).

## 6. What ships in notices (summary for later)

At first release, `THIRD_PARTY_NOTICES.md` is regenerated from the approval ledger: permissive notices, OFL font notice, MPL source-availability statement, LGPL text + source offer for FFmpeg, yt-dlp statement. Nothing is copied from Glint's notices file; the ledger is the source of truth.