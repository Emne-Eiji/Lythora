# Lythora M0.2 — File-Level Provenance

**Date:** 2026-12-22 · **Investigator:** Saffron (Perch operator) · **Status:** Investigation only; no files changed.

**Method:** baseline tree from `Adham-ELtawil/glint` commit `e106802` (76 tracked files) compared against Lythora's tracked tree (261 files at commit `32a86f1`). Post-baseline file history taken from `git log --diff-filter=A` and per-file `git log`.

**Honest limit up front:** with the original `dim0/glint` history unreachable (see the recovery report), file-level certainty stops at the reconstructed baseline. Every file present at `e106802` is "baseline-origin, pre-baseline authorship Unknown"; only the *shape* of provenance (which bucket each file falls in) is verifiable, not the ultimate authorship of baseline content.

## 1. Buckets

### Bucket 1 — Baseline-origin files (inherited from `dim0/glint@ab23573` via `e106802`): 73 of 76

All 76 baseline paths were compared against Lythora's tracked files. **73 baseline paths are tracked in Lythora; exactly 3 were excluded** (M1A decision A5):

- `public/sample/sample.mp4` (82,825 bytes, SHA-256 `5B1C52DA…337FE`)
- `public/sample/sample.srt` (SHA-256 `0B280188…A87`)
- `public/sample/sample.chapters.json` (SHA-256 `43B1AB38…691`)

These 3 remain **excluded from Lythora** and are the highest-uncertainty assets (origin entirely unknown; the .mp4 in particular cannot be assumed freely redistributable).

The 73 inherited-and-present baseline files include:

| Area | Files (at baseline) | Note |
|---|---|---|
| Player core (TS) | `src/app.ts`, `src/main.ts`, `src/model/media.ts`, `src/platform/browser.ts`, `src/platform/tauri.ts`, `src/player/*` (backend, chapters, controller, create-backend, end, errors, html5-backend, playlist, rates, resume-store, shortcuts, state, subtitles, time), `src/styles.css`, `src/ui/icons.ts`, `src/ui/view.ts`, `src/vite-env.d.ts` | Core inherited code. `resume-store.ts` carries the `lumen.player.v1` legacy key — evidence of a predecessor product |
| Rust backend | `src-tauri/src/commands.rs`, `lib.rs`, `library.rs`, `main.rs`, `media_server.rs`, `paths.rs`, `range.rs`, `Cargo.toml`, `Cargo.lock`, `build.rs`, `tauri.conf.json`, `tauri.windows.conf.json`, `.gitignore`, `capabilities/default.json` | Note: today's much larger `src-tauri/src` tree (ffmpeg/, home/, updates.rs, etc.) is **post-baseline Adham work**, not baseline |
| Tests | `tests/controller.test.ts`, `logic.test.ts`, `resume-store.test.ts`, `shortcuts.test.ts`, `subtitles.test.ts`, `time.test.ts` | Baseline-era tests |
| Config/meta | `.github/workflows/ci.yml`, `.gitignore`, `.npmrc`, `.prettierignore`, `.prettierrc.json`, `.vscode/extensions.json`, `README.md`, `eslint.config.js`, `index.html`, `package.json`, `package-lock.json`, `rust-toolchain.toml`, `tsconfig.json`, `vite.config.ts` | The baseline README (no-license statement) was later rewritten by Adham (`b3e253c`) |
| Icons (baseline set) | `src-tauri/icons/*.png/.ico/.icns` (baseline blobs) | **Superseded**: all current icons were replaced by Adham in `f8f0b8f`; the current icon blob (`9f4a1ad…`, identical in Glint main and Lythora) is **post-baseline Adham work**, not baseline. The baseline "YouTube-like" icons were not carried into Lythora |

Many baseline files have since been **heavily modified by Adham** in post-baseline commits (home screen, FFmpeg, tags, etc.). Where a file was later substantially rewritten, the inherited portion shrinks, but git-line-level attribution inside merged files was not attempted here — the bucket assignment above is by first appearance, which is the defensible granularity.

### Bucket 2 — Post-baseline files authored by Adham Yasser: 185 of the 188 non-baseline paths

Everything in Lythora that is not a baseline path (188 files) and not one of Agil's touched files was added post-baseline in commits authored by Adham Yasser. Verified additions include: the home screen (`src/home/*`, `src/ui/home.ts` originals), tags (`src/home/tags`, tag UI), FFmpeg integration (`src-tauri/src/ffmpeg/*`), equalizer, subtitles extraction, audio-track picker, updater, star prompt, current icon set + `src-tauri/icons/source/*.svg`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `PRIVACY.md`, `CODE_SIGNING.md`, `THIRD_PARTY_NOTICES.md` (original), release workflows, store manifest, `docs/` screenshots/badges/promo gif, `scripts/`.

Licensing: MIT per repository LICENSE + `CONTRIBUTING.md` ("By contributing, you agree that your contributions are licensed under the MIT License", in place since 2026-10-25). **Effective for Adham's own work, subject to Q1 only where his post-baseline commits themselves incorporated baseline content** (they did — e.g. home screen built on baseline resume-store patterns). The clean sub-case: files created wholly after the baseline with no baseline lineage are unconditionally covered by his MIT grant.

### Bucket 3 — Agil's contribution (PR #25): modifications inside 3 inherited files

- `src/home/sections.ts`, `src/ui/home.ts`, `tests/sections.test.ts` — these files **exist in Lythora** and contain Agil's merged logic (merge commit `29f3584`). They are otherwise baseline/Adham files; Agil's layer sits on top. `CHANGELOG.md` (his edit) is a Bucket-2 file.
- Terms: submitted under the repository's explicit MIT contribution policy (CONTRIBUTING.md, in force at the time). No DCO/CLA. See the contributor assessment report for the full analysis and residual risk.

### Bucket 4 — Excluded, provenance unknown: 3 files

The `public/sample/*` trio (above). Not in Lythora. Decision A5 already excludes them from the public repository; M0.2 confirms they should stay out unless origin + redistribution rights are established, and that any replacement asset be independently created or properly licensed.

### Bucket 5 — Third-party / vendored material (separate licenses, unchanged by Q1)

- **FFmpeg/FFprobe 9.0.2** — LGPL-2.1+, fetched at build time, not committed; provenance in `src-tauri/licenses/FFmpeg-BUILD.txt`. Documented in `THIRD_PARTY_NOTICES.md`.
- **Fonts** — Roboto via `@fontsource/roboto`, OFL-1.1.
- **npm runtime deps** — `@tauri-apps/api`, `@tauri-apps/plugin-dialog` (Apache-2.0 OR MIT / MIT OR Apache-2.0).
- **~280 Rust crates** — permissive set incl. 5 MPL-2.0 crates (weak copyleft; source-availability obligation documented). Crate-level verification remains pending M1C tooling (unchanged from M0).

## 2. Unknown / unresolved

| Item | Status | What would resolve it |
|---|---|---|
| Ultimate authorship of all 73 Bucket-1 files (and of the "Lumen" predecessor) | Unknown | Adham's disclosure of the `Origin` repository; or dim0's cooperation; or an archive that does not currently exist |
| Whether "dim0" and the Lumen predecessor are the same/related parties | Unknown | Same as above |
| Baseline-era icon artwork — not inherited (replaced), so no action | Resolved (not inherited) | — |
| `docs/` marketing images (screenshots, promo gif) | Present in Lythora; added post-baseline by Adham; contain UI + third-party store badges (Microsoft Store, AlternativeTo marks) | Treat badges as third-party program marks; exclude marketing images from releases or replace with Lythora's own |
| Crate license verification | Provisional (M0) | M1C automated verification |

## 3. Limitations

- Line-level provenance inside heavily modified files was not computed (would require per-hunk authorship analysis; the bucket model is the defensible level given the unreachable original history).
- The claim that `e106802` faithfully represents `ab23573` is **Unverified** (see recovery report §3); if it is not faithful, bucket membership could shift slightly, though the licensing conclusion is unaffected either way (both would be unlicensed-or-unknown at import).
- `git log --diff-filter=A` attribution for Bucket 2 reflects recorded git authorship, which is self-declared; no cryptographic authorship verification was performed (none of the commits are signed — checked: no signature information in the log).