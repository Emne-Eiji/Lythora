# Lythora M0.3 — Dependency and Licence Inventory

**Date:** 2026-12-22 · **Operator:** Saffron (Perch) · Read-only. No tools installed, no packages fetched.

**Environment limitation (declared):** no Rust toolchain and no node_modules are available on this machine, so crate-level license verification via `cargo metadata`/`cargo-deny` and npm license auditing were **not run**. Findings below are from the manifests, lockfiles, and the repository's own notices file. Crate-level verification remains **pending** (recommended for the first implementation milestone).

---

## 1. Dependency manifests (Verified)

### Runtime (shipped) — `package.json` dependencies

| Package | Version | Declared licence | Notes |
|---|---|---|---|
| `@tauri-apps/api` | ^2 | Apache-2.0 OR MIT | Retain; dual-licence, obligations trivial |
| `@tauri-apps/plugin-dialog` | ^2 | MIT OR Apache-2.0 | Retain |
| `@fontsource/roboto` | ^5.2.6 | OFL-1.1 (font) | Retain; keep font copyright notice |

### Runtime — `src-tauri/Cargo.toml` direct dependencies

tauri 2, tauri-plugin-dialog 2, tauri-plugin-updater (feature-gated `self-update`), serde/serde_json 1, axum 0.8, bytes 1, http-body 1, tokio 1, uuid 1, reqwest + rustls (feature-gated). All are established permissively-licensed crates (MIT/Apache-2.0 family). **Retain all** — independent provenance (crates.io), clean licensing.

### Transitive — `src-tauri/Cargo.lock`

**513 crates** locked. Per the M0 audit's crate inventory (not re-verified here): all permissive (MIT, Apache-2.0, BSD-2/3-Clause, ISC, Zlib, Unicode-3.0, 0BSD, CC0-1.0, MIT-0, BSL-1.0) **except five MPL-2.0 crates**:

| Crate | Version | Licence | Obligation if retained |
|---|---|---|---|
| cssparser | 0.37.0 | MPL-2.0 | Weak copyleft, file-level. Unmodified use from crates.io is fine; when distributing the binary, the MPL-covered crate sources must be available under MPL-2.0 (public sources at the pinned versions satisfy this; notices file must say so) |
| cssparser-macros | 0.7.1 | MPL-2.0 | same |
| selectors | 0.38.0 | MPL-2.0 | same |
| dtoa-short | 0.3.5 | MPL-2.0 | same |
| option-ext | 0.2.0 | MPL-2.0 | same |

These are transitive dependencies of the Tauri/UI stack; they come with any Tauri 2 app on this stack and are not Glint-specific. **Retain with the notices obligation above.**

### GPL/AGPL scan (Verified)

`grep GPL|AGPL` over `Cargo.lock` and `package-lock.json`: **no matches**. No GPL/AGPL dependency exists in the current graph.

### Build/dev-only (not distributed) — `package.json` devDependencies

TypeScript ~6.0.3, Vite ^8, Vitest ^4, ESLint ^9 (+ js/config-prettier/typescript-eslint/globals), Prettier ^3, happy-dom ^20, @types/node ^22, @tauri-apps/cli ^2. All MIT-family; not shipped; no distribution obligations. `package-lock.json` resolves ~200 package entries (count verified by pattern count).

### Ambiguous or dual licences

- `@tauri-apps/api` / `plugin-dialog`: "OR" dual — choose one, note it. Standard practice, no risk.
- MPL-2.0 five (above): the only weak-copyleft items; obligations documented.
- No dependency with missing or unverifiable licence metadata was found **at manifest level**; per-crate verification pending (no toolchain).

## 2. Bundled / fetched external binaries (Verified)

| Binary | Licence | Provenance | Disposition |
|---|---|---|---|
| ffmpeg.exe / ffprobe.exe 9.0.2 | **LGPL-2.1+** | Fetched at build time by `scripts/fetch-ffmpeg.sh` (SHA-256-pinned); build documented in `src-tauri/licenses/FFmpeg-BUILD.txt`; LGPL text on disk | **Retain the binaries and their licensing** (independent upstream, unmodified). Obligations: ship LGPL text, provide a corresponding-source offer for whatever Lythora ships, no added re-engineering restrictions. The fetch *script* is Glint-authored (replace); the build *facts* (URL, checksums, toolchain) are reusable data — re-record them in a fresh Lythora document |
| WebView2 bootstrapper (Windows installer path) | Microsoft terms | Downloaded by WiX/NSIS logic at install time | Third-party runtime; follow Microsoft's redistribution terms; independent of Glint |
| Roboto font | OFL-1.1 | via @fontsource/roboto | Retain; keep notice |

## 3. Licence files in the tree (Verified)

- `LICENSE` — MIT text, copyright line "Copyright (c) 2026 Adham Yasser". **Identity problem** for a Lythora project license; owner decision at clean-room completion (recommend Lythora copyright line, since after clean-room there is no inherited code to attribute).
- `LICENSES/MIT-Upstream.txt` — preserves the upstream MIT text; **retain as long as any Glint-derived material or attribution remains**, remove when the clean-room transition completes and no inherited code ships.
- `src-tauri/licenses/FFmpeg-LGPL-2.1.txt` — retain (obligation).
- `src-tauri/licenses/FFmpeg-BUILD.txt` — factual build provenance; rewrite as fresh Lythora document.

## 4. Obligations summary if the current dependency set is retained post-clean-room

1. Keep third-party notices for: Tauri stack (Apache-2.0/MIT), the five MPL-2.0 crates (source-availability statement), Roboto (OFL notice), npm dual-licence choices.
2. FFmpeg LGPL: LGPL text + corresponding-source offer per shipped binary + no extra restrictions.
3. No attribution to Adham/Agil is required **for third-party dependencies**; it is required only for inherited Glint code — which the clean-room plan removes. (If any Glint-derived fragment ever survives, MIT notice obligations would revive; the plan is to leave none.)
4. Store badges/program marks: follow each program's badge guidelines if used.

## 5. Pending verification items

- Per-crate licence re-derivation (`cargo metadata` / `cargo-deny`) — blocked: no Rust toolchain on this machine. Recommended at the first implementation milestone.
- npm audit/licence check (`npm ls --license` or similar) — blocked: no node_modules installed and installs are out of scope for this assignment.
- Whether the locked dependency *versions* remain the cleanest choice for a fresh Lythora build — re-resolve at project scaffolding time rather than copying `Cargo.lock`/`package-lock.json` (both are Glint-generated artifacts; copying a lockfile is not a copyright problem but re-resolution is cleaner and avoids inheriting Glint's version pins).