# Lythora M0.3 — Architecture and Subsystem Replacement Plan

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Read-only audit. Complexity ratings are engineering estimates, not commitments.

**Ground rules applied:** every subsystem below is currently 100% inherited Glint material (M0.3 inventory). "Retain functionality" means retain the *product behaviour* as a specification input; implementation must be written fresh from independently written specs, per the owner's clean-room decision. Third-party libraries with clean provenance (Tauri, serde, axum, etc.) are retained; only Lythora/Glint-owned implementation is replaced.

---

## 1. Frontend application shell

- **Files:** `index.html`, `src/main.ts`, `src/app.ts`, `src/vite-env.d.ts`, `vite.config.ts`, `tsconfig.json`, `eslint.config.js`, `.prettierrc.json`, `.npmrc`, `.gitignore`.
- **Dependencies:** Vite 8, TypeScript 6, npm toolchain; imports the player/home UI modules.
- **Retain functionality:** app bootstrap, dev-server workflow, browser fallback mode, lint/format/test toolchain.
- **Replace:** all of it (config files are Glint-authored, though toolchain *choices* are not copyrightable and can be re-derived).
- **Independent sources:** Tauri + Vite official templates/docs (Apache-2.0/MIT), TypeScript/Vite/ESLint docs.
- **Boundary:** fresh `index.html`, fresh `main.ts` entry, config regenerated from official templates.
- **Testing/acceptance:** `npm run dev`/`build`/`lint`/`test` all work from a clean checkout; no Glint identifiers.
- **Complexity: Low.**

## 2. Playback controller and media backends

- **Files:** `src/player/{backend,create-backend,controller,html5-backend,state,end,errors,rates,playlist,time}.ts` (baseline-origin, byte-identical), plus post-baseline `src/player/{fmp4,mse-feeder,tracks,seek-preview,equalizer,eq-store}.ts`.
- **Dependencies:** DOM `<video>`, MediaSource API; consumed by `src/ui/view.ts`; talks to the Rust media server via `src/platform/tauri.ts`.
- **Retain functionality:** backend-interface seam (HTML5 now, libmpv later), play/pause/seek/volume/rate, playlist-next, resume, error copy model.
- **Replace:** all controller/state/backend code. The *interface idea* (playback engine behind an abstraction) is a common architecture pattern, not protectable expression, but the implementation must be written from a fresh spec.
- **Independent sources:** MDN Media Source Extensions docs, W3E ME player APIs, HTMLMediaElement spec; mpv IPC docs if a second backend is ever specified.
- **Boundary:** `PlaybackBackend`-equivalent defined by Lythora spec; separate state machine module; no shared code with Glint.
- **Testing:** unit tests for state transitions, rate/seek clamping, playlist ordering — written against Lythora specs, not Glint tests.
- **Complexity: High** (this is the product's core; the MSE/fMP4 layer adds real difficulty).

## 3. Media server and media-source handling (Rust)

- **Files:** `src-tauri/src/{media_server,range,paths}.rs` (baseline-origin); `library.rs`, `commands.rs`, `main.rs`, `lib.rs` (baseline-origin, heavily extended later).
- **Dependencies:** axum 0.8, tokio, HTTP range semantics; consumed by the frontend for seeking; loopback token model.
- **Retain functionality:** local file playback with range-request seeking for large files, sidecar discovery, single-instance file forwarding, path handling.
- **Replace:** all of it. Range-serving and loopback media servers are standard patterns (documented in Tauri docs and axum examples — Apache-2.0/MIT).
- **Boundary:** Lythora-owned Rust crate with its own command surface; no reuse of Glint function names/bodies.
- **Testing:** Rust unit tests for range parsing, sidecar discovery, token lifecycle (fresh tests).
- **Complexity: Medium-High.**

## 4. FFmpeg integration

- **Files:** `src-tauri/src/ffmpeg/*` (6 files, post-baseline Adham), `scripts/fetch-ffmpeg.sh`, `src-tauri/licenses/FFmpeg-BUILD.txt` (fact document), `src-tauri/src/playback.rs` (probe integration).
- **Dependencies:** external FFmpeg/FFprobe 9.0.2 binaries (LGPL-2.1+), fetched at build time with SHA-256 pinning.
- **Retain functionality:** decode containers/codecs the webview cannot (MKV, AVI, etc.), subtitle extraction, metadata probing.
- **Replace:** the orchestration code. **Retain the FFmpeg binaries themselves** (independently sourced, LGPL, provenance documented) and **retain the factual build data** (URLs, checksums — facts, not expression), rewritten as a fresh Lythora build document. The build script's *approach* (pinned download + checksum) is standard practice; rewrite the script.
- **Independent sources:** FFmpeg official docs/build instructions; ffmpeg-based tooling patterns.
- **Testing:** integration tests decoding each target container; probe output parsing tests.
- **Complexity: Medium.**

## 5. Home screen, library, and OS integration

- **Files:** `src/home/*` (12, incl. Agil-layered `sections.ts`), `src/ui/home.ts`, `src-tauri/src/home/*` (4), `src-tauri/src/library.rs` extensions.
- **Retain functionality:** library folders, continue-watching, search, tags, subfolder grouping, hover previews, thumbnails.
- **Replace:** all. This is the largest single UI surface and includes the Agil-contribution layer — clean-room removes the question entirely.
- **Boundary:** library model + scanner (Rust) and home UI (TS) as separate modules with a documented command contract.
- **Testing:** scanner tests (fresh fixtures), layout/grouping logic tests.
- **Complexity: High.**

## 6. Subtitles, audio tracks, equalizer

- **Files:** `src/player/{subtitles,tracks,equalizer,eq-store}.ts`, `src-tauri/src/ffmpeg/subs.rs`.
- **Retain functionality:** sidecar SRT/VTT pickup, WebVTT conversion, track selection, embedded-subtitle extraction, EQ presets/persistence.
- **Replace:** all. SRT→VTT is a well-documented transformation (subtitles specification community docs); write fresh.
- **Complexity: Medium.**

## 7. Persistence and application data

- **Files:** `src/player/resume-store.ts`, `src/home/{history-store,prefs,tags}.ts` (localStorage-based).
- **Identity note:** current keys are `glint.player.v1` (with a `lumen.player.v1` legacy migration), `glint.history.v1`, `glint.home.v1`. Owner decision stands: **new Lythora data identity, no Glint/Lumen data migration.**
- **Retain functionality:** per-file resume/volume/rate, watch history, prefs, tags — all local, no telemetry.
- **Replace:** all stores with `lythora.*` keys and fresh schemas.
- **Complexity: Low-Medium.**

## 8. Keyboard shortcuts and input handling

- **Files:** `src/player/shortcuts.ts`, key handling in `src/ui/view.ts`.
- **Retain functionality:** the shortcut *set* (Space/K, J/L, arrows, M, F, C, digits, etc.) is functional behaviour, usable as a requirements input.
- **Replace:** the mapping/dispatch implementation.
- **Complexity: Low.**

## 9. Updater and signing infrastructure

- **Files:** `src-tauri/src/updates.rs`, `src/update/*` (4), `src/ui/update-toast.ts`, updater block in `tauri.conf.json` (Glint's endpoint + Glint's minisign public key).
- **Replace:** all. Lythora needs its own release channel, its own minisign keypair, and its own endpoint. **Glint's signing key and endpoint must not be reused.** Tauri's updater plugin and docs (MIT/Apache-2.0) are the independent source.
- **Complexity: Medium** (mostly configuration + a small Rust/TS layer).

## 10. Star prompt / "rate us" nudge

- **Files:** `src/star/*`, `src/ui/star-card.ts`.
- **Retain functionality (optional):** a store-review prompt is a product decision, not a requirement. Recommend deferring; if kept, specify and implement fresh.
- **Complexity: Low** (or drop).

## 11. Tests and fixtures

- **Files:** 49 `.test.ts` + 5 `tests/fixtures/*.init.mp4`.
- **Replace:** the entire suite. Glint tests must not be copied, adapted, or used as a reference for Lythora test code (they encode Glint implementation details). Lythora specs drive fresh tests; fixtures regenerated independently (e.g. via ffmpeg from clean inputs, with generation provenance recorded).
- **Complexity: Medium** (volume, not difficulty).

## 12. Build scripts, packaging, CI/CD

- **Files:** `.github/workflows/*` (3), `src-tauri/windows/hooks.nsh`, `src-tauri/store/*` (AppxManifest + 96 assets + README), `scripts/store-assets.py`, `rust-toolchain.toml`.
- **Retain functionality:** CI lint/test/build, Windows installers, optional Store packaging.
- **Replace:** all workflow files (they reference Glint's repo, updater, and Store identity `AdhamEltawil.GlintVideoPlayer` / publisher CN — none of which Lythora may use). Rewrite from GitHub Actions + tauri-action docs. Store identity requires a new Microsoft Partner Center identity (owner task, later milestone).
- **Complexity: Medium.**

## 13. Platform-specific code

- **Files:** `src/platform/{tauri,browser}.ts`, `tauri.windows.conf.json`, `src-tauri` cfg-gated code.
- **Retain:** platform priority Windows → Linux → macOS; the Linux WebKitGTK fMP4/MSE prototype remains a required compatibility gate (per owner decision — do not discard).
- **Replace:** implementation; use Tauri platform docs and WebKitGTK/MSE compatibility notes as independent sources.
- **Complexity: Medium; the Linux MSE gate is the risk item (High within Medium).**

## 14. Subsystem summary

| # | Subsystem | Complexity | Depends on |
|---|---|---|---|
| 1 | App shell/toolchain | Low | — |
| 7 | Persistence | Low-Med | 1 |
| 8 | Shortcuts | Low | 2 |
| 3 | Media server | Med-High | 1 |
| 2 | Playback core | High | 3 |
| 6 | Subtitles/tracks/EQ | Medium | 2, 4 |
| 4 | FFmpeg integration | Medium | 3 |
| 5 | Home/library | High | 3, 7 |
| 9 | Updater | Medium | 12 |
| 10 | Star prompt | Low (defer?) | 1 |
| 11 | Tests | Medium | all |
| 12 | CI/packaging | Medium | 1, 9 |
| 13 | Platform layers | Medium (Linux MSE gate High) | 2 |