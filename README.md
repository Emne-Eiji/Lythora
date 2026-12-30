# Lythora

A minimalist, elegant, and practical desktop video player.

**This repository is the Lythora application tree.** It is independently
implemented under a clean-room process: no code, assets, tests, or
fixtures are copied from the inherited Glint project. See
`docs/PROVENANCE.md` and `docs/DEPENDENCIES.md` for the controls.

## Status

**M0.6 shell preview.** A runnable Tauri 2 desktop window with a
working frontend/backend status round-trip. Playback, persistence,
library scanning, subtitles, YouTube, FFmpeg orchestration, and the
updater are **not implemented** in this preview. They arrive under
the M0.4 roadmap (M1–M11), each under its own assignment.

This is an unsigned development build. It is not a production release.

## Development

Prerequisites: Node 22+ and a pinned Rust 1.101.0 toolchain
(see `rust-toolchain.toml`). On Windows, the Microsoft C++ build tools
and the WebView2 runtime are required. On Linux, WebKitGTK 4.1
development packages are required (see `docs/BUILD.md`).

```sh
npm ci
npm run dev        # Tauri dev window
npm run build      # release build + installers/packages
```

## Identity

- Tauri identifier: `app.lythora.player`
- Rust crate: `lythora` (library `lythora_lib`)
- Product name: Lythora
- License: MIT

## Governance

The approved Authorization Boundary Addendum and the M0.6 Owner
Decision Record live on the documentation-only `review` branch of
this repository, not on this application branch.
