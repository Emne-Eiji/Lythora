# Dependency and licence ledger (M0.6 shell preview)

Verified 2026-12-30 against crates.io version endpoints and npm
metadata. Policy: M0.4 Dependency and Licence Policy. No dependency
with unknown, GPL/AGPL, or unapproved licensing is admitted.

## Direct dependencies

| Package                                                                                       | Version                         | Licence                                                                         | Source of licence evidence                                                                |
| --------------------------------------------------------------------------------------------- | ------------------------------- | ------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| tauri                                                                                         | 2.13.1                          | Apache-2.0 OR MIT                                                               | crates.io version endpoint, 2026-12-30                                                    |
| tauri-build                                                                                   | 2.x (via tauri)                 | Apache-2.0 OR MIT                                                               | crates.io (same crate family)                                                             |
| tauri-plugin-opener                                                                           | 2.7.3                           | Apache-2.0 OR MIT                                                               | crates.io version endpoint, 2026-12-30                                                    |
| serde                                                                                         | 1.0.230                         | MIT OR Apache-2.0                                                               | crates.io version endpoint, 2026-12-30                                                    |
| serde_json                                                                                    | 1.x                             | MIT OR Apache-2.0                                                               | crates.io (serde_json metadata)                                                           |
| @tauri-apps/api                                                                               | 2.13.0                          | MIT OR Apache-2.0                                                               | npm registry metadata                                                                     |
| @tauri-apps/cli                                                                               | 2.13.1                          | Apache-2.0 OR MIT                                                               | npm registry metadata                                                                     |
| vite                                                                                          | 8.4.6                           | MIT                                                                             | npm registry metadata                                                                     |
| typescript                                                                                    | 5.9.3                           | Apache-2.0                                                                      | npm registry metadata; pinned to 5.x because typescript-eslint 8 peers TypeScript < 6.1.0 |
| eslint, typescript-eslint, prettier, globals, @eslint/js, eslint-config-prettier, @types/node | current 9/8/3/16/9/10/22 series | MIT-family (verified at lockfile generation by `npm ls --license` in CI checks) | npm registry metadata                                                                     |

## Notes

- Tauri 3 is alpha (3.0.0-alpha.7 at verification time); the stable
  line is v2, hence the deliberate v2 pins.
- Transitive dependencies are pinned by `Cargo.lock` and
  `package-lock.json`, which are committed. Full transitive licence
  re-verification with `cargo-deny` runs as a first task of the next
  implementation milestone; the shell's direct surface is permissive
  only.
- No FFmpeg, yt-dlp, database, updater, or playback infrastructure
  is included in this milestone.
