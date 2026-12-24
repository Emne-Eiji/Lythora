# Lythora M0.5.1 — Dependency and Distribution Compliance (Superseding)

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5/Lythora_M0.5_Dependency_Distribution_Compliance.md` in its entirety. The M0.5 file is preserved unmodified as a historical record. Documentation-only; no tools installed, no builds run, no exhaustive new audit.

Correction addressed: Workstream D — the Linux transcode fallback's encoder licensing, reconciled with the M0.4 remux-first decision.

---

## 1. The defect being corrected

M0.5's Linux fallback specified transcoding inputs to H.264/AAC MP4 without establishing which encoders an LGPL-permitted build can actually provide. FFmpeg's own licensing documentation (verified this milestone) establishes the constraints:

> "FFmpeg is licensed under the GNU Lesser General Public License (LGPL) version 2.1 or later. However, FFmpeg incorporates several optional parts and optimizations that are covered by the GNU General Public License (GPL) version 2 or later. If those parts get used the GPL applies to all of FFmpeg." — https://ffmpeg.org/legal.html

> Compliance checklist item: "Compile FFmpeg without `--enable-gpl` and without `--enable-nonfree`." — same page

> "Make sure your program is not using any GPL libraries (notably libx264)." — same page

And from FFmpeg's external-libraries documentation (verified): x264 is enabled via `--enable-libx264` and is a GPL library (FFmpeg's own checklist names it as the example GPL library to avoid); the OpenCORE/VisualOn/Fraunhofer AAC family (including `libfdk_aac`) requires `--enable-version3` (LGPLv3) because those libraries are Apache-2.0 — "The license of the Fraunhofer AAC library is incompatible with the GPL … To the best of our knowledge, it is compatible with the LGPL" — https://ffmpeg.org/general.html#External-libraries .

**Consequence:** the M0.5 fallback's "H.264/AAC MP4" output was under-specified. An LGPL-2.1-only build does **not** automatically provide libx264 (GPL) or libfdk_aac (needs LGPLv3). The fallback's encoder configuration must be chosen from what the approved build posture actually contains.

## 2. Encoder options evaluated (verified facts, with sources)

| Encoder | Licence posture | Enable flag | Verdict for Lythora |
|---|---|---|---|
| `libx264` (H.264) | **GPL** (named by FFmpeg as the example GPL library) | `--enable-libx264 --enable-gpl` | **Prohibited** without explicit owner approval (dependency policy Tier E) |
| `libopenh264` (H.264, constrained baseline only, encode) | External Cisco library; FFmpeg docs note Cisco's patent-portfolio binary license; not an FFmpeg-internal GPL component | `--enable-libopenh264` | **Candidate** — requires dependency-ledger approval of the OpenH264 library licence itself; encoding limited to constrained baseline profile (FFmpeg docs: "currently it only supports constrained baseline profile and CABAC") |
| `libvpx` (VP8/VP9) | BSD (WebM Project) — permissive, Tier A | `--enable-libvpx` | **Approved-direction candidate** — ledger-clean; WebM/VP9 is natively decodable by target webviews |
| Native FFmpeg `aac` encoder | Part of libavcodec → **LGPL** in an LGPL build | built-in | **Adopted** for audio in MP4 output (quality below libfdk_aac; licence-clean) |
| `libfdk_aac` | Apache-2.0 family → requires `--enable-version3` (LGPLv3) | `--enable-libfdk-aac --enable-version3` | **Not adopted** — changes licence tier; unnecessary given the native `aac` encoder |
| `h264_nvenc` / `h264_qsv` / `h264_amf` / `h264_v4l2m2m` | Vendor SDK/driver dependent | various | **Excluded** from the acceptance contract — not part of a portable pinned build; possible future optimization only |

**Adopted fallback configuration (two approved variants; build manifest records which is used):**

- **Variant A (MP4):** video `libopenh264` (constrained baseline) + audio native `aac`, muxed MP4 with `+faststart`. Requires OpenH264 ledger approval.
- **Variant B (WebM, licence-clean default):** video `libvpx` (VP9, or VP8 for speed) + audio Opus (FFmpeg native Opus support via libvpx/libopus path per build), muxed WebM. Ledger-clean under Tier A (BSD).

**Remux-first reconciliation (M0.4 decision restored explicitly):** for every fallback input, streamcopy/remux (`-c copy` into a webview-friendly container) is attempted **first**. Transcoding runs **only** when the input codec is not natively playable by the target webview. Remux is preferred: faster, lossless, encoder-free, and it keeps the LGPL surface untouched. Transcoding is strictly a compatibility fallback. This matches M0.4's original "remux-only initially, avoid GPL encoders" posture; M0.5's transcode fallback is the approved *compatibility* extension of it, now with a compliant encoder configuration.

## 3. Required FFmpeg capabilities for the fallback (exact)

Whatever variant is chosen, the build must contain:

- **Required (both variants):** demuxers `matroska, mov,mp4, mpegts, flv`; decoders for the input codecs in the supported-format spec (H.264, HEVC, VP8/VP9, AAC, Opus, MP2/AC3, PCM families per the existing allowlist approach); muxers `mp4, mov, webm, matroska`; filters `scale, format, fps, aformat, aresample, atrim, trim, setpts, asetpts` (the existing M0-era allowlist set); `--enable-swresample --enable-swscale`.
- **Variant A adds:** encoder `libopenh264`, encoder `aac` (native), `--enable-libopenh264` and the OpenH264 library dependency (ledger record required).
- **Variant B adds:** encoder `libvpx-vp9` (and/or `libvpx`), encoder `libopus` or native Opus path per build, `--enable-libvpx` (+ `--enable-libopus` if used), BSD-licensed dependency records.
- **Prohibited in all variants:** `--enable-gpl`, `--enable-nonfree`, `--enable-version3`, libx264, libx265, libfdk-aac, any GPL/non-free component. CI asserts the absence of these flags from the build manifest.

## 4. Build-manifest evidence and runtime verification (required per release)

1. **Configure line** recorded verbatim in the build manifest (committed with the release).
2. **Encoder list** captured at build time: `ffmpeg -hide_banner -encoders` output committed to the manifest.
3. **Licence banner** captured: `ffmpeg -hide_banner -license` (or `ffmpeg -L`) output committed.
4. **Source revision + checksum** of the FFmpeg source tarball used; patches listed if any.
5. **Corresponding source:** official FFmpeg source at the exact version + the build manifest satisfies the corresponding-source duty for unmodified builds; for modified builds, a written source offer per LGPL-2.1 §6 (mechanism recorded in the release checklist).
6. **Replacement rights:** binaries ship as separate executables discoverable via a documented resource path; users may substitute their own build (documented in release notes). Stated as Lythora's interpretation of the LGPL replacement right, supported by the separate-process architecture — not assumed to settle compliance by itself (M0.5 position retained).
7. **Runtime verification commands** (run in CI and recorded):
   ```
   ffmpeg -hide_banner -buildconf
   ffmpeg -hide_banner -encoders | grep -E "openh264|^ aac|vpx|opus"
   ffmpeg -i <fixture> -c:v <chosen> -c:a <chosen> -movflags +faststart /tmp/out.mp4 && ffprobe /tmp/out.mp4
   ```
   Expected output properties: playable by the target webview; duration within ±0.5 s of input; `moov` atom before `mdat` (faststart); no GPL-licensed encoder invoked.
8. **Component audit:** CI fails the build if `--enable-gpl`, `--enable-nonfree`, or `--enable-version3` appear in the manifest, or if any prohibited encoder is present.

## 5. Release-blocking condition (explicit)

If the required compliant encoder configuration **cannot be produced on both Ubuntu 24.04 and Fedora** — i.e. the ledger rejects OpenH264 **and** Variant B (WebM) is not accepted as the fallback output, or the build fails on either target — then Track 2 cannot pass and **the Linux release for the affected formats is blocked pending an owner decision on encoder licensing.** No encoder or dependency is approved merely by appearing in this document; actual approval happens in the dependency ledger (M0.5 §4 record format, retained).

## 6. yt-dlp verification requirements (unchanged from M0.5, restated for completeness)

- Exact version and source revision; pinned release tag's licence file read directly (Unlicense expected — verify, do not assume).
- Distribution method: application-managed **standalone executable** (users must not install Python/yt-dlp manually — owner-approved architecture).
- **Bundled dependency inventory:** every dependency inside the bundle gets its own licence check under the tier policy; any GPL/AGPL member blocks adoption pending owner approval; unknown licences block until resolved. The top-level Unlicense alone is insufficient.
- Update integrity: checksum-verified downloads from a controlled channel, user-confirmed application, previous version retained until health check passes; no auto-download at startup.
- Platform-specific binary provenance: bundles built by Lythora's own CI from pinned upstream source; build manifest per release.

## 7. General dependency adoption record (retained from M0.5 §4, unchanged)

Eight-field record per new dependency (name/version/source/purpose; direct/transitive; licence identifier + authoritative source; bundled/runtime-distributed; notices/source obligations; security/maintenance; approval outcome + reviewer). No dependency enters a manifest or bundle without a completed record; CI licence audit gates releases.

## 8. Fresh-verification list (retained, extended)

Needs fresh verification before implementation: the five MPL-2.0 crates; the chosen Tauri plugin set; yt-dlp pinned version + bundle inventory; **FFmpeg build manifest including the chosen fallback encoder variant and its dependency records (new)**; SQLite binding crate. Does not need re-audit: the permissive Rust ecosystem crates already inventoried; npm dev tooling; Roboto (OFL).

## 9. References (verified this milestone)

- FFmpeg License and Legal Considerations (LGPL base; GPL parts; compliance checklist; libx264 warning): https://ffmpeg.org/legal.html
- FFmpeg General Documentation — External libraries (x264 via `--enable-libx264`; OpenCORE/VisualOn/Fraunhofer AAC require `--enable-version3`; OpenH264 via `--enable-libopenh264`, constrained baseline; libvpx via `--enable-libvpx`): https://ffmpeg.org/general.html#External-libraries
- FFmpeg main documentation (streamcopy `-c copy`; transcoding guidance "only transcode when you need to"): https://ffmpeg.org/ffmpeg.html
- LGPL-2.1 text: retained in the tree per the licence disposition report (https://www.gnu.org/licenses/old-licenses/lgpl-2.1-standalone.html )

## 10. Supersession map

- Supersedes M0.5 Dependency/Distribution Compliance §4 (FFmpeg, rewritten around the encoder-configuration analysis and the two approved variants), §5 (yt-dlp, restated unchanged), §6 (release checks, extended with the encoder blocking condition). §1–3 (tiers, procedure, re-audit economy) unchanged and retained by reference.
- Unchanged binding decisions: no GPL/AGPL without owner approval; separate-process FFmpeg; own builds, no inherited binaries; ledger-gated adoption.