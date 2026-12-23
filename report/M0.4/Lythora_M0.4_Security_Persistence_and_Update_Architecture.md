# Lythora M0.4 — Security, Persistence, and Update Architecture

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Documentation-only.

---

## 1. New Lythora identity (nothing inherited)

| Surface | Lythora value | Replaces (inherited, never reused) |
|---|---|---|
| Tauri identifier | `app.lythora.player` | `app.glint.player` |
| Product name / window title | `Lythora` | `Glint` |
| Rust crate / binary | `lythora` / lib `lythora_lib` | `glint` / `glint_lib` |
| npm package | `lythora` | `glint` |
| Env/feature vars | `LYTHORA_*` (e.g. `LYTHORA_UPDATE_ENDPOINT`) | `GLINT_UPDATE_ENDPOINT` |
| Storage keys | `lythora.settings.v1`, `lythora.library.v1`, `lythora.resume.v1`, … | `glint.*.v1`, legacy `lumen.player.v1` |
| Updater endpoint | Lythora's own release channel | Glint's GitHub release feed |
| Updater signing key | **Fresh minisign keypair generated at first release** | Glint's embedded public key |
| Sidecar discovery | Lythora resource-dir layout | Glint's discovery assumptions |

**No migration of Glint or Lumen user data** (owner decision): first launch starts empty. The old data is simply never read; no import path exists.

## 2. Data and configuration directory

- OS-appropriate app data dir via Tauri's path API (`%APPDATA%`-equivalent on Windows, XDG data/config on Linux, `~/Library/Application Support` later on macOS). Never hardcoded.
- Layout: `config/` (settings, library registry), `data/` (resume, history, tags), `cache/` (thumbnails, extracted subtitles — disposable), `logs/`.
- Everything under the app's own dir; no writes elsewhere.

## 3. Database choice and migrations

- **SQLite** (via a maintained Rust crate, e.g. rusqlite with bundled SQLite): one file per concern is overkill; one `lythora.db` with tables `settings`, `library_folders`, `resume_state`, `history`, `tags`, `subtitle_cache`.
- Rationale: single-file durability, atomic transactions, zero-service footprint — established practice for desktop app state; no ORM framework, plain SQL through a thin store layer.
- **Migrations:** forward-only, numbered, recorded in a `schema_version` table; each step idempotent; tested from every prior version. No down-migrations (corrupt-state recovery, §5, is the rollback story).

## 4. Settings persistence

- Settings are a typed record serialized into `settings` (key-value JSON per group); unknown keys from newer versions are preserved, not dropped (forward compatibility).
- Writes debounced and atomic (write-temp + rename); a crash mid-write cannot corrupt the store.

## 5. Recovery from corrupt or incompatible state

- **Corrupt DB:** on open failure, quarantine the file (`lythora.db.corrupt-<timestamp>`), start fresh, log once, show one non-blocking notice. Never crash-loop, never silently overwrite without quarantine.
- **Incompatible schema** (newer version than this build): open read-only with a "update the app" message rather than migrating backwards.
- **Reset:** a supported "reset application data" action (confirms, then quarantines everything and restarts empty) — the escape hatch for any state weirdness.
- **Backup:** no automatic cloud backup (no-telemetry direction). Optional local export of settings only, if ever requested; not in initial scope.

## 6. Updater architecture and signing-key lifecycle

- Tauri updater plugin against Lythora's own release channel; update manifest + artifacts signed with the **new** minisign keypair.
- **Key lifecycle:** keypair generated once at first release; private key held outside the repo (owner-managed, e.g. password-store/CI secret); public key embedded in the app; rotation procedure documented before first rotation is ever needed (new key published in a signed release before the old one expires).
- Update flow: check (user-initiated or periodic-with-notice) → verify signature + checksum → stage → apply on restart → verify post-apply. Failed verification never applies.
- **Glint's key and endpoint are never referenced by Lythora code or config.**

## 7. Managed-component downloads (yt-dlp, FFmpeg)

- All downloaded components: HTTPS only, from Lythora-controlled or officially upstream URLs; **checksum recorded in the app's release manifest; signature verification where the channel supports it**; version pinned; update applied only on user confirmation; previous version retained until the new one passes its health check (rollback = keep old).
- No automatic "download latest at startup" (owner-approved rule).
- Temp files: created in the app cache dir with random names, written then atomically renamed; never in world-writable locations; cleaned on failure.

## 8. Secure defaults (standing implementation rules)

1. **No shell-command interpolation.** Every process launch passes an argument array; user-derived strings are never concatenated into command lines.
2. **URL validation + SSRF protection.** The media server and any fetch path validate schemes (http/https/loopback only where intended), reject non-loopback addresses for local-server registration, and cap redirect chains. The yt-dlp resolver accepts only allowlisted URL hosts for the declared integrations.
3. **Media-server access restriction.** Loopback bind, ephemeral port, per-run random token, 404-not-403 on bad tokens, streams unregistered on close.
4. **Network timeouts and resource limits.** Every external call (resolve, probe, update check, download) has an explicit timeout; child processes have output-size caps and kill-on-timeout.
5. **Safe temp-file handling** as §7.
6. **Log hygiene.** Logs never contain user media contents, credentials, tokens, or full local paths beyond what localhost debugging requires; stderr tails from sidecars are truncated and sanitized.
7. **No telemetry of any kind** — not "anonymous", not opt-out-able: the code has no analytics path to disable.
8. **Dependency hygiene:** only approved dependencies (dependency policy report); lockfiles committed; CI runs the licence audit.

## 9. Packaging and release integrity

- Release artifacts published with SHA-256 checksums; update manifest references the same checksums.
- Reproducible-build intent (same inputs → same artifacts) documented; achieved practically by pinning toolchain versions in CI.
- CI builds from tagged commits only; release workflow refuses to publish if checks or licence audit fail.