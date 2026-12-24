# Lythora M0.5.2 — Acceptance Report

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Assignment: Security and Media Feasibility Corrections. Documentation and research only.

## 1. Scope and exclusions

Corrected the remaining technical/security defects from the review of M0.5.1: media-element authentication (Origin unreliability), SSRF/IP-classification/CDN trust precision, FFmpeg Opus/encoder feasibility, Blob-fallback memory model, and SequentialOnly recovery bounds. **Excluded:** application implementation, builds, runtime prototypes, dependency installation, FFmpeg builds, third-party binary downloads, dependency-manifest changes, M-L1 implementation, M0 implementation. No runtime result is claimed anywhere; every platform/runtime-dependent point is a declared gate.

## 2. Deliverables (seven, in `report/M0.5.2/`)

1. `Lythora_M0.5.2_Media_Element_Authentication_and_Capability_Security.md`
2. `Lythora_M0.5.2_SSRF_and_Destination_Authorization.md`
3. `Lythora_M0.5.2_FFmpeg_Encoder_and_Opus_Feasibility.md`
4. `Lythora_M0.5.2_Blob_Fallback_and_Memory_Contract.md`
5. `Lythora_M0.5.2_Sequential_Recovery_Contract.md`
6. `Lythora_M0.5.2_Decision_and_Traceability_Record.md`
7. `Lythora_M0.5.2_Acceptance_Report.md` (this document)

Each technical contract is complete and independently readable; M0.5.1 originals were not edited.

## 3. Sources consulted (exact URLs, fetched this milestone)

- MDN Origin header (media-element requests may omit Origin / send null; forbidden header): https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin
- WHATWG Fetch Standard (Origin algorithm; forbidden header names; streaming bodies): https://fetch.spec.whatwg.org/
- WHATWG HTML Standard §4.8.11 Media elements: https://html.spec.whatwg.org/multipage/media.html#media-elements
- IANA IPv4 Special-Purpose Address Registry (fetched; last updated 2026-12-08): https://www.iana.org/assignments/iana-ipv4-special-registry
- IANA IPv6 Special-Purpose Address Registry (fetched; last updated 2025-10-09): https://www.iana.org/assignments/iana-ipv6-special-registry
- RFC 6890 / RFC 4291 / RFC 9110: https://datatracker.ietf.org/doc/html/rfc6890 , https://datatracker.ietf.org/doc/html/rfc4291 , https://datatracker.ietf.org/doc/html/rfc9110
- OWASP SSRF Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
- FFmpeg Codecs Documentation (§8.5 native opus: "in development … CELT part … quality usually worse"; §8.1 aac; §8.11 libopus; §9.16 libvpx): https://ffmpeg.org/ffmpeg-codecs.html
- FFmpeg General Documentation (external libraries: libvpx, OpenH264, OpenCORE/Fraunhofer version3 note): https://ffmpeg.org/general.html#External-libraries
- FFmpeg License and Legal Considerations (LGPL base; GPL-parts rule; checklist): https://ffmpeg.org/legal.html
- MDN Blob / createObjectURL / ReadableStream / Fetch API: https://developer.mozilla.org/en-US/docs/Web/API/Blob , https://developer.mozilla.org/en-US/docs/Web/API/URL/createObjectURL_static , https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream , https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API

## 4. Research limitations (declared)

- No runtime tests performed (none permitted). WebKitGTK media-header behaviour, WebM/Opus decode support, WebView memory-pressure signalling, and per-platform Tauri origin strings are **gates**, recorded as unresolved, not asserted.
- Dependency licences (libvpx, libopus, OpenH264) were characterised from upstream documentation but **not** verified at pinned versions; ledger entries are required before adoption.
- The concrete YouTube CDN host list is not pinned here (must come from recorded resolver outputs at implementation).
- Two Tauri doc URLs 404'd during earlier research; no claim rests on them.

## 5. Finding-by-finding disposition

See the Decision and Traceability Record §2. Summary: A (Origin) resolved by capability-only bearer auth; B (SSRF/CDN) resolved by versioned deny-table + three-check model; C (Opus) resolved by excluding the native encoder and defining two ledger-conditional candidates; D (Blob) resolved as small-file-only with bounded memory; E (recovery) resolved with bounded defaults; F (traceability) resolved.

## 6. Cross-document consistency review

Traceability Record §4 lists M0.5.1 documents unchanged (rate contract, M0.5 bridge, M0.5.1 acceptance) and partially superseded (Linux §3.0, Decision Record §§4–6). No binding decision altered. Internal consistency: terminology ("bearer capability URL", "candidate configuration") used uniformly across reports 1–3 and the record.

## 7. Security test matrix

Report 2 §5 (23 address/DNS/redirect/destination tests) and report 1 §6 (12 media-element/capability tests). Specifications only; no tests run.

## 8. Linux runtime gates

M-L1 matrix (report 1 §6 tests 1–12; report 3 test 2.13) on Ubuntu 24.04 and Fedora in the actual Tauri WebView. Fail-closed expected for every failure case. Outcomes unresolved by design.

## 9. Encoder / dependency approval status

**No encoder or dependency is approved by this milestone.** Variant A (libopenh264 + native aac) and Variant B (libvpx + libopus) are candidate configurations pending dependency-ledger entries. Native `opus` encoder excluded from production. GPL/AGPL/non-free/version3 prohibited absent owner approval.

## 10. Blob and recovery limitations

Blob fallback: small-file controlled content only, ≤256 MiB, 1 concurrent, 512 MiB app budget; large remote media excluded. Recovery: 64 MiB / 30 s / 2 auto-attempts / 1 concurrent / paused / progress-shown; out-of-range and exhaustion produce explicit user choices, never a spinner.

## 11. Explicit unresolved issues

1. WebKitGTK media-request Origin behaviour (observed, not assumed) — M-L1 test 8.
2. Per-platform Tauri WebView origin strings — implementation gate.
3. WebM/VP9/Opus decode support on target WebKitGTK builds — M-L1 test 2.13.
4. libvpx/libopus/OpenH264 pinned-version licence verification — ledger.
5. YouTube CDN host pinning — implementation.
6. WebView memory-pressure signal availability — implementation investigation.
7. Encoder-licensing owner decision — only if both candidates fail the gate (conditional; not raised now).

## 12. Confirmations

- **No application implementation was performed.** Documentation and research only.
- **No source/configuration files modified;** M0.2–M0.5.1 reports preserved unmodified.
- **No Git history change** beyond the authorized publication commit on `review`; no `app` branch; `main` untouched.
- **No tools/dependencies installed; no builds or prototypes run; no third parties contacted.**

## 13. Publication and hash-verification results

Filled at publication (see handoff for commit/parent SHA and 7/7 SHA-256 verification).

**M0.5.2 complete. Stopped per assignment; awaiting owner review before M0.**