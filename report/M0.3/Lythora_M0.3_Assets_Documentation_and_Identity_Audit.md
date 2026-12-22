# Lythora M0.3 — Assets, Documentation and Identity Audit

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Read-only; nothing modified.

---

## 1. Visual assets (Verified)

| Asset group | Files | Provenance | Disposition |
|---|---|---|---|
| App icons (current set) | `src-tauri/icons/*` (16 raster/icon files) | Glint `f8f0b8f` (Adham, 2026-10-24); byte-identical in Lythora | **Remove; recreate independently.** No separate artwork licence grant was ever documented (M0 open question) |
| Icon SVG sources | `src-tauri/icons/source/glint.svg`, `glint-small.svg` | Glint artwork; `glint.svg` is also `public/favicon.svg` byte-for-byte | **Remove** (name and artwork are Glint's) |
| Favicon | `public/favicon.svg` | Same blob as `icons/source/glint.svg` | **Remove; create new** |
| Store assets | `src-tauri/store/Assets/*.png` (96) | 68 byte-identical to Glint blobs; 28 regenerated locally by Glint's `store-assets.py` from Glint's SVG | **Remove; regenerate** from Lythora's own icon after recreation |
| Screenshots/marketing | `docs/screenshot.png`, `home.png`, `social-preview.png`, `glint-promo.gif` | Glint UI captures / Glint-branded promo (Adham) | **Remove**; replace with Lythora's own captures post-build |
| Program badges | `docs/alternativeto-badge.svg`, `docs/ms-store-badge-dark.svg` | Third-party program marks | **Remove** or re-obtain per each program's badge guidelines; do not ship Glint's copies |
| Fonts | via `@fontsource/roboto` (no font files committed) | OFL-1.1, independent | **Retain** |
| Bundled media | none (`public/sample/*` already excluded in M1A) | — | Keep excluded |

## 2. Test fixtures (Verified)

`tests/fixtures/{audio,av1,h264,hevc,vp9}.init.mp4` (732–3,666 bytes each) — added in Glint `deed208` (2026-10-29). Whether generated or extracted is undocumented. **Do not copy; regenerate** in Lythora with recorded generation commands (e.g. ffmpeg from clean inputs).

## 3. Documentation (Verified)

| Document | Provenance | Disposition |
|---|---|---|
| `README.md` | Lythora-rewritten (430 differing lines vs Glint's; attribution paragraph by design) | **Retain**, update post-transition |
| `NOTICE`, `PROVENANCE.md` | Lythora-authored | **Retain**, rewrite for clean-room state |
| `LICENSE`, `LICENSES/MIT-Upstream.txt` | Standard MIT text | Retain per dependency report; upstream copy retires when no inherited material remains |
| `THIRD_PARTY_NOTICES.md` | Derived from Glint's notices ("carried forward with corrections") | **Rewrite fresh** after dependency re-resolution (facts reusable, text not) |
| `CHANGELOG.md` | Glint's, byte-identical | **Remove**; start a fresh Lythora changelog |
| `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CODE_SIGNING.md`, `PRIVACY.md` | Glint-authored (byte-identical); CoC is commonly the Contributor Covenant (verify its licence/terms before reuse) | **Rewrite or replace fresh**; do not copy Glint's text. CONTRIBUTING's MIT-contribution clause is a policy idea; Lythora should write its own |
| `src-tauri/store/README.md`, `src-tauri/licenses/FFmpeg-BUILD.txt` | Glint-authored (build facts reusable) | Rewrite fresh |
| `.github/ISSUE_TEMPLATE/*`, `PULL_REQUEST_TEMPLATE.md` | Glint-authored, byte-identical | Replace with Lythora's own templates |

## 4. Glint identity references (Verified; full inventory)

Every one of these must be replaced before any Lythora build or release. Nothing is changed by this audit.

| Identity surface | Current value | Evidence | Clean replacement |
|---|---|---|---|
| Tauri identifier | `app.glint.player` | `src-tauri/tauri.conf.json` | New reverse-DNS identifier, e.g. `app.lythora.player` (owner confirms) |
| Product name / window title | `Glint` / "Glint" | `tauri.conf.json` | `Lythora` |
| App version | `0.2.6` (tauri) vs `0.1.0` (npm/cargo) — already inconsistent | manifests | Fresh Lythora versioning, e.g. 0.1.0 everywhere |
| Publisher | "Adham Yasser" | `tauri.conf.json` | Lythora/owner identity |
| Rust crate + binary | `glint` / lib `glint_lib` | `Cargo.toml` | `lythora` / `lythora_lib` |
| npm package name | `glint` | `package.json` | `lythora` |
| Author fields | "Adham Yasser" | `package.json`, `Cargo.toml` | Lythora contributors |
| Feature/env var names | `GLINT_UPDATE_ENDPOINT`, `GLINT_STORE=1` | `src-tauri/src/updates.rs:22`, Cargo.toml comment, `store-msix.yml` | `LYTHORA_*` |
| Updater endpoint | `github.com/Adham-ELtawil/glint/releases/...` | `tauri.conf.json`, `updates.rs:26` | Lythora's own release channel (later milestone) |
| Updater signing key | Glint's minisign public key embedded in `tauri.conf.json` | verified present | **New Lythora keypair; Glint's key must never be reused** |
| Storage keys | `glint.player.v1` (+ legacy `lumen.player.v1` migration), `glint.history.v1`, `glint.home.v1`, tags/eq keys | `resume-store.ts`, `history-store.ts`, `prefs.ts` | New `lythora.*` keys; **no Glint/Lumen data migration** (owner decision) |
| Sidecar/binary discovery | ffmpeg/ffprobe path resolution in `src-tauri/src/ffmpeg/*` + `playback.rs` | grep | New discovery logic in fresh code |
| Store identity | `AdhamEltawil.GlintVideoPlayer`, publisher CN `63ED1683-…` | `src-tauri/store/AppxManifest.xml` | New Partner Center identity or skip Store initially |
| CI workflows | 3 workflows referencing Glint repo/updater/store | `.github/workflows/*` | Rewrite for Lythora repo |
| NSIS hooks | `src-tauri/windows/hooks.nsh` | tracked file | Rewrite |
| Marketing/brand | `docs/glint-promo.gif`, favicon, icons, "Glint" strings in 52 source files | grep across `src/`, `src-tauri/src/` | All removed with the clean-room rebuild |
| README attribution text | references Glint inheritance | README | Keep until transition completes, then restate as independent project |

The grep count is the honest scope signal: **52 source files contain the string "glint"** (case-sensitive) in `src/` and `src-tauri/src/` — identifiers, storage keys, comments, and UI strings. A rename-and-keep approach would be a cosmetic modification of Glint code, which the clean-room rules forbid; the inventory exists so the replacement is complete, not so the current code can be re-skinned.

## 5. Secrets scan (Verified)

No credentials, tokens, private keys, or passwords found in any tracked file. The minisign **public** key in `tauri.conf.json` is public by design — but it is Glint's, and must not be reused (see §4).

## 6. Items requiring owner decisions

1. New Tauri identifier and Store identity name (or skip Store initially).
2. `LICENSE` copyright line for the post-clean-room state.
3. Whether to keep a "rate us" prompt at all (subsystem 10 in the plan).
4. Confirmation that Microsoft Store distribution is deferred (it requires a new Partner Center identity and the MSIX workflow rebuild).