# Lythora M0.5.2 — FFmpeg Encoder and Opus Feasibility (Superseding)

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.1/Lythora_M0.5.1_Dependency_Distribution_Compliance.md` §2–§5 (encoder options, variants, blocking condition) and the encoder portions of `Lythora_M0.5.1_Linux_M-L1_Acceptance_Contract.md` §3.0. M0.5.1 files preserved unmodified. Documentation-only; no builds run, no runtime claims, no dependency approvals granted (the ledger grants those).

This contract is complete and independently readable.

---

## 1. The defect being corrected

M0.5.1 designated Variant B as "libvpx VP9/VP8 + Opus in WebM, ledger-clean default" without distinguishing the **native FFmpeg `opus` encoder** from the **external `libopus` wrapper**, and without establishing whether either is production-suitable. FFmpeg's own documentation (verified this milestone, quoted verbatim) settles it:

> "8.5 opus — Opus encoder. This is a native FFmpeg encoder for the Opus format. **Currently, it's in development and only implements the CELT part of the codec. Its quality is usually worse and at best is equal to the libopus encoder.**"
> — https://ffmpeg.org/ffmpeg-codecs.html §8.5

The native Opus encoder is therefore **not designated as the production audio path**. Per the assignment: "If the native FFmpeg Opus encoder is not suitable for production output, do not designate it as the default merely because it exists." It is recorded as unsuitable and excluded from candidate configurations (retained only as a last-resort diagnostic option, clearly labelled experimental).

## 2. Required technical distinctions (verified)

| Component | What it is | Licence posture | Verdict |
|---|---|---|---|
| **FFmpeg native `opus` encoder** | In-development CELT-only encoder inside libavcodec | LGPL (part of FFmpeg) but **documented as in development, quality "usually worse"** | **Excluded** from production output (unsuitable) |
| **FFmpeg native `aac` encoder** | Production AAC encoder in libavcodec (profile options aac_low/main/eld) | LGPL (part of FFmpeg) | **Adopted** for Variant A audio |
| **External `libopus` wrapper** (`--enable-libopus`) | Wrapper around the Xiph libopus library | libopus is **BSD-3-Clause** (Xiph.Org); enabling requires the library present at build time; FFmpeg docs list it as an external library (§8.11, §1.20 family) | **Candidate** for Variant B audio, conditional on ledger entry |
| **Opus decoder** | FFmpeg native Opus decoder exists and is production-quality (used for decoding, not encoding) | LGPL | Available for decode-side needs (e.g. probe); not an encoder substitute |
| **WebM muxer** | FFmpeg `webm` muxer (Matroska-based) | LGPL (FFmpeg) | Available; standard container for VP8/VP9+Opus |
| **VP8/VP9 encoding via `libvpx`** | External libvpx wrapper (`--enable-libvpx`) | libvpx is **BSD-3-Clause** (WebM Project/Alliance for Open Media); FFmpeg docs §1.17, §9.16 | **Adopted** for Variant B video, conditional on ledger entry |
| **WebView playback of WebM (VP8/VP9+Opus)** | Target-webview decode support | — | **Not verified for the specific WebKitGTK builds on Ubuntu 24.04/Fedora in this milestone.** M-L1 Track 2 must test it explicitly (see §6). No claim is made here that WebKitGTK decodes VP9/Opus in WebM |

**Transitive dependency inventory for Variant B (to be completed as a ledger entry, not asserted here):** `libvpx` (BSD-3), `libopus` (BSD-3) plus their own build requirements; any SIMD/asm toolchain requirements of each. No GPL, AGPL, non-free, or unknown component is introduced by these two libraries per their upstream licences — **but the ledger entry, not this document, records the approval**, including verification of the exact versions pinned at build time.

## 3. Candidate configurations (complete records)

### Variant A — MP4 (H.264 constrained baseline + AAC)

| Field | Value |
|---|---|
| Video encoder | `libopenh264` (external; Cisco OpenH264) |
| Audio encoder | `aac` (FFmpeg native, LGPL) |
| Container | MP4 with `+faststart` (moov before mdat) |
| Configure flags (additions) | `--enable-libopenh264` (plus the base allowlist from M0.5.1 §3) |
| External library dependencies | OpenH264 (licence: Cisco BSD-style binary licence + OpenH264 source licence — **must be read and recorded in the ledger at the pinned version; not assumed here**) |
| Licence identifiers | OpenH264: per its BINARY_LICENSE/source licence (ledger item); FFmpeg build stays LGPL-2.1+ (no `--enable-gpl`, no `--enable-version3`) |
| Known limitations | **Constrained baseline profile only** (FFmpeg docs §1.21: "currently it only supports constrained baseline profile and CABAC"; no B-frames); lower encoding efficiency than x264; acceptable for a compatibility fallback, not a quality path |
| Expected output | `out.mp4`, H.264 CBP + AAC-LC, playable by target webviews (H.264/AAC in MP4 is the baseline webview pair — still gated by M-L1 Track 2 test on each target) |
| Build verification | `ffmpeg -hide_banner -encoders \| grep -E "openh264\|^ aac"`; `ffmpeg -buildconf`; functional encode of fixture T6 + `ffprobe` |
| Runtime verification | M-L1 Track 2 criteria 2.1–2.12 on Ubuntu 24.04 and Fedora |
| Dependency-ledger status | **Not approved.** OpenH264 licence review + version pinning required before any use |
| Outstanding approvals | Ledger entry for OpenH264 (licence + version + bundled status) |

### Variant B — WebM (VP9/VP8 + Opus via libopus)

| Field | Value |
|---|---|
| Video encoder | `libvpx` (VP9 preferred; VP8 as a faster option — recorded per build) |
| Audio encoder | `libopus` (external wrapper; **not** the native `opus` encoder, which is excluded per §1) |
| Container | WebM |
| Configure flags (additions) | `--enable-libvpx --enable-libopus` |
| External library dependencies | libvpx (BSD-3-Clause), libopus (BSD-3-Clause) + transitive build requirements (inventoried in the ledger entry) |
| Licence identifiers | libvpx: BSD-3-Clause; libopus: BSD-3-Clause (Xiph.Org); FFmpeg build stays LGPL-2.1+ |
| Known limitations | VP9 encoding is slow on the reference class (Track 2 thresholds account for this); WebM/Opus webview decode support on the target WebKitGTK builds **unverified here** (§2) |
| Expected output | `out.webm`, VP9 + Opus in WebM |
| Build verification | `ffmpeg -hide_banner -encoders \| grep -E "libvpx|libopus"`; `ffmpeg -buildconf`; functional encode + `ffprobe` |
| Runtime verification | M-L1 Track 2 on both targets, **including an explicit WebM/VP9/Opus playback check** (new test 2.13, see §6) |
| Dependency-ledger status | **Not approved.** libvpx + libopus entries required (licence, version, transitive deps) before any use |
| Outstanding approvals | Two ledger entries; WebM playback verification on both targets |

**Neither variant is approved by this document.** Both are **candidate configurations** until the dependency ledger records approval. The native `opus` encoder is excluded from production use (§1).

## 4. Remux-first policy (M0.4 decision retained, restated)

1. **Attempt remux/streamcopy first** (`-c copy` into a webview-friendly container) for every fallback input.
2. **Transcode only if the target WebView cannot play the input representation** (capability module verdict).
3. **Never invoke a prohibited encoder** (no `libx264`, no `--enable-gpl`/`--enable-nonfree`/`--enable-version3`, no native `opus` in production).
4. **Never silently change output codec/container without recording the selected path** — the build manifest and a runtime path record (`remux | transcode-A | transcode-B`) are committed with the release.
5. **Record the actual build configuration and runtime encoder list** (`-buildconf` + `-encoders` output) in the release manifest.

## 5. LGPL posture (unchanged, restated for completeness)

FFmpeg base licence LGPL-2.1-or-later; GPL parts apply only if GPL components are used (FFmpeg legal page: "If those parts get used the GPL applies to all of FFmpeg" — https://ffmpeg.org/legal.html ). Both candidate variants avoid GPL/non-free/version3 flags. External BSD libraries (libvpx, libopus, OpenH264-per-its-licence) do not impose GPL on the FFmpeg build. Compliance evidence regime (build manifest, source availability, replacement rights, component audit) unchanged from M0.5.1 §4.

## 6. Release gate (explicit, not weakened)

- If **neither** candidate configuration can be built **and** verified on **both** Ubuntu 24.04 and Fedora (including the WebM playback check for Variant B and the MP4/H.264-CBP playback check for Variant A), then **the affected format support remains blocked** pending an owner decision on encoder licensing (e.g. whether to approve a GPL encoder, which is currently prohibited without explicit approval).
- **No nominal Linux release is obtained by weakening this gate.**
- **No candidate is "approved" until the dependency ledger actually records approval.**

New M-L1 Track 2 test (addition to the M0.5.1 contract, recorded here as the governing addition):

| # | Criterion | Measurement | Threshold |
|---|---|---|---|
| 2.13 | WebM/VP9/Opus playback (Variant B) or MP4/H.264-CBP/AAC playback (Variant A), per the selected build | Play the transcoded output in the actual Tauri webview on the target | Plays ≥60 s; seek recovery per 2.3; recorded WebKitGTK/GStreamer versions |

## 7. References (verified this milestone)

- FFmpeg Codecs Documentation §8.5 (native `opus` encoder: in development, CELT-only, quality statement), §8.1 (`aac`), §8.11 (`libopus` wrapper), §9.16 (`libvpx`), §1.17/§1.21 (libvpx, OpenH264 external libraries): https://ffmpeg.org/ffmpeg-codecs.html , https://ffmpeg.org/general.html#External-libraries
- FFmpeg License and Legal Considerations (LGPL base; GPL-parts rule; compliance checklist): https://ffmpeg.org/legal.html
- libopus upstream (BSD-3-Clause): https://github.com/xiph/opus (licence file to be read at the pinned version during ledger entry)
- libvpx upstream (BSD-3-Clause, WebM Project): https://chromium.googlesource.com/webm/libvpx/ (licence to be read at pinned version)
- OpenH264 (Cisco): http://www.openh264.org/ , BINARY_LICENSE.txt (to be read at pinned version)

**Unverified/deferred (explicit):** WebKitGTK WebM/VP9/Opus decode support on the target builds (M-L1 test 2.13); exact pinned versions and their licence texts (ledger entries); whether OpenH264's binary licence imposes any distribution condition beyond notice (ledger review).

## 8. Supersession map

- Supersedes M0.5.1 Dependency Compliance §2 (encoder options table — restated with the native-Opus exclusion), §3 (variant records — replaced by the complete §3 above), §5 (release gate — restated with test 2.13). M0.5.1 Linux contract §3.0 encoder configuration is superseded by §3–§4 here.
- Unchanged: remux-first policy, LGPL evidence regime, yt-dlp verification requirements, dependency-ledger gating principle.