# Lythora M0.5.2 — Decision and Traceability Record

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Consolidates M0.5.2 decisions and maps every assignment finding to its governing document, superseded M0.5.1 section, future gate, and any unresolved owner decision. M0.5.1 files preserved unmodified. Documentation-only.

Classification key: **[OWNER]** owner-approved · **[TECH]** technical decision under existing owner-approved constraints · **[GATE]** runtime/implementation gate (outcome not claimed) · **[DEFERRED]** deferred owner decision.

## 1. Binding owner decisions (retained, unchanged)

Product Lythora. Independent implementation; MIT for independently authored code. Windows → Linux → macOS; Linux genuinely native and released before macOS; Linux M-L1 WebKitGTK MSE an early mandatory gate. Rates 0.25×–4×; boost never reduces selected rate. Remote content proxied through the Rust loopback media server; WebView never accesses arbitrary upstream URLs. No telemetry/ads/tracking/DRM circumvention/cookie extraction/credential scraping. No inherited Glint/Lumen source or uncertain-provenance material; no automatic Glint/Lumen data migration. FFmpeg remux-first; transcoding only as compatibility fallback. No GPL/AGPL without explicit owner approval; unknown/unverified licences block adoption; MPL/LGPL require the documented compliance process; the dependency ledger grants approval, not these documents. Independent app identity/updater/signing/storage. `app` branch approved as future strategy, not created. Code-signing budget, Apple account, store packaging, copyright-holder wording deferred.

## 2. Findings → disposition → gates

| # | Assignment finding | Disposition | Governing M0.5.2 document | Superseded M0.5.1 section | Future test / release gate | Unresolved |
|---|---|---|---|---|---|---|
| A | Origin-header check unreliable for media-element requests (may be absent/null) | **Resolved (design).** Capability-only bearer auth for the media-element path; Origin ignored as an authorization signal; CORS configured explicitly per path; capability = short-lived per-stream **bearer capability URL**, reusable within lifetime (stated), 128-bit, stream-bound, invalidated on release/supersede/shutdown/expiry | Report 1 (Media Element Auth) | M0.5.1 Remote-Stream §2 Path 2, §3 | M-L1 matrix tests 1–12 (report 1 §6), incl. Origin-observation test 8 | Exact per-platform Tauri WebView origin strings [GATE]; WebKitGTK media-header behaviour [GATE, observed not assumed] |
| B | IP classification + CDN trust imprecise; "public = safe" / "resolver = trusted" insufficient | **Resolved (design).** Versioned `lythora-ssrf-policy-v1` deny-table from IANA registries (IPv4 + IPv6 incl. mapped/compatible/6to4/NAT64/zone); three-check model (provenance ∧ destination-policy ∧ address-policy); provider destination policy with label-boundary suffixes, fail-closed on unknown hosts; full DNS/connection procedure (pinning, no pooling, no proxy env, no Happy Eyeballs) | Report 2 (SSRF) | M0.5.1 Remote-Stream §4 | Test matrix 1–23 (report 2 §5) | Concrete YouTube CDN host list pinned from recorded resolver outputs at implementation [GATE] |
| C | Native vs libopus Opus indistinguishable; Variant B underspecified | **Resolved (research).** Native `opus` encoder excluded (FFmpeg docs: in development, CELT-only, "quality usually worse"); Variant B = libvpx (VP9/VP8) + libopus (BSD-3) in WebM, conditional on ledger; Variant A = libopenh264 (CBP-limited) + native aac in MP4, conditional on ledger; neither approved by this document | Report 3 (Encoder/Opus) | M0.5.1 Dependency Compliance §2–§5; M0.5.1 Linux §3.0 | M-L1 Track 2 test 2.13 (WebM or MP4 playback per selected build); ledger entries for libvpx/libopus/OpenH264 | Ledger approvals [DEFERRED to ledger]; WebKitGTK WebM/Opus decode [GATE] |
| D | Blob fallback mispresented as streaming-equivalent; 1 GiB cap unsafe as blanket | **Resolved (design).** Blob = small-file controlled-content fallback only (≤256 MiB, 1 concurrent, 512 MiB app budget, permit/refuse conditions); large remote media must use MSE or transcode path; 1 GiB row removed | Report 4 (Blob/Memory) | M0.5.1 Remote-Stream §2 Path 1 blob clause, §7 Blob row | Allocation-failure/pressure tests; low-memory observation on targets [GATE] | WebKitGTK memory-pressure signal availability [GATE] |
| E | SequentialOnly recovery unbounded (indefinite spinner risk) | **Resolved (design).** Bounded recovery: 64 MiB prefix / 30 s / 2 auto-attempts / 1 concurrent / paused-during / progress-shown; out-of-range → explicit restart-or-cancel; exhaustion → one user-confirmed retry; never claims seek support | Report 5 (Recovery) | M0.5.1 Remote-Stream §5.1 | Recovery tests 1–8 (report 5 §8) | None (contract complete) |
| F | Cross-document consistency + traceability | **Resolved.** This record; M0.5/M0.5.1 untouched; unaffected documents listed in §4 | This document | — | Consistency check (§4) | None |

## 3. Terminology corrections recorded

- "Capability URL" is accurately a **bearer capability URL** (possession grants access). Used consistently in report 1. Reusability within lifetime is explicit and intentional (range/retry behaviour), not a single-use claim.
- "Candidate configuration" is used for encoder variants until the dependency ledger records approval; no variant is called approved here.

## 4. M0.5.1 documents that remain unchanged (explicit)

| M0.5.1 document | Status |
|---|---|
| `Lythora_M0.5.1_Playback_Rate_Contract.md` | **Unchanged** — no M0.5.2 finding touches the rate model; remains governing for playback rate |
| `Lythora_M0.5.1_Linux_M-L1_Acceptance_Contract.md` | **Superseded in part** — §3.0 encoder configuration superseded by report 3; the rest (two-track structure, criteria 1.1–2.12, release rule) stands, with test 2.13 added by report 3 |
| `Lythora_M0.5.1_Decision_Record.md` | **Superseded in part** — §4/§5/§6 summaries updated by this record where they referenced the corrected designs; the binding-decisions list (§1) and git strategy (§2) unchanged |
| `Lythora_M0.5.1_M0.5_Correction_Traceability.md` | **Unchanged** — historical bridge from M0.5 to M0.5.1 |
| `Lythora_M0.5.1_Acceptance_Report.md` | **Unchanged** — historical record of M0.5.1 |

M0.2–M0.5 (all earlier milestones): **unchanged**, historical records.

## 5. Unresolved owner decisions (none new; deferred set unchanged)

- **[DEFERRED]** Code-signing certificate budget (first Windows release).
- **[DEFERRED]** Apple developer account (macOS milestone).
- **[DEFERRED]** Store packaging (indefinite).
- **[DEFERRED]** `LICENSE` copyright-holder string (clean-room completion).
- **[DEFERRED, conditional]** Encoder licensing: if both candidate variants fail the release gate (report 3 §6), the owner decides whether to approve a GPL encoder or accept reduced format support. **Not raised now**; recorded as the only path that would need owner input.

## 6. What this record does not claim

No runtime behaviour verified. No dependency approved. No codec/container compatibility asserted beyond cited documentation. No legal conclusion. No implementation performed. Wording standard retained: "independently implemented replacement with documented provenance controls."