# Building Lythora (M0.6 shell preview)

## Toolchain pins

| Tool            | Version                      | Where pinned                               |
| --------------- | ---------------------------- | ------------------------------------------ |
| Node.js         | 22+ (engines)                | `package.json`, `.npmrc` (`engine-strict`) |
| Rust            | 1.101.0 (stable, 2026-12-24) | `rust-toolchain.toml`                      |
| Tauri (crate)   | 2.13.1 (stable v2 line)      | `src-tauri/Cargo.toml`                     |
| @tauri-apps/cli | 2.13.1                       | `package.json`                             |
| @tauri-apps/api | 2.13.0                       | `package.json`                             |

Tauri 3 is still alpha at the time of this milestone; the stable
line is v2, and this shell targets it deliberately.

## Windows

- Visual Studio Build Tools with the Desktop C++ workload (MSVC linker).
- Microsoft Edge WebView2 runtime (evergreen; installed on current
  Windows by default).
- `npm ci && npm run build` produces an NSIS installer under
  `src-tauri/target/release/bundle/nsis/`.

## Linux (Ubuntu 24.04 initial path)

```sh
sudo apt-get install -y libwebkit2gtk-4.1-dev libgtk-3-dev \
  libayatana-appindicator3-dev librsvg2-dev patchelf libsoup-3.0-dev
npm ci && npm run build
```

Produces a `.deb` under `src-tauri/target/release/bundle/deb/`.
Fedora compatibility is not claimed from an Ubuntu-only build; the
M0.4 matrix is Ubuntu 24.04 and Fedora, and the M1 WebKitGTK MSE
gate must be executed on both.

## Checks

```sh
npm run typecheck
npm run lint
npm run format:check
cargo fmt --check --manifest-path src-tauri/Cargo.toml
cargo clippy --manifest-path src-tauri/Cargo.toml --all-targets -- -D warnings
cargo test --manifest-path src-tauri/Cargo.toml
```
