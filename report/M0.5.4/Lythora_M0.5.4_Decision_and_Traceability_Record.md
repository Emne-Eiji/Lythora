# Lythora M0.5.4 — Decision and Traceability Record

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Consolidates M0.5.4 technical decisions with source evidence, alternatives considered, and classification. **This report is a draft for owner review, not an owner-approved decision.** Documentation-only.

Classification key: **[OWNER]** owner-approved · **[TECH]** technical decision under existing owner-approved constraints · **[DEFAULT]** engineering default (adjustable without contract change) · **[GATE]** runtime/implementation gate · **[DEFERRED]** deferred owner decision.

---

## 1. Workstream A decisions

### D-A1 — Corrected the long-pause rationale (renewal report §1, §5)

**[TECH]** M0.5.3's 6-hour rationale ("accommodates long pauses") was misleading: the 120 s idle bound expires first in exactly that scenario. Correction: the idle bound is not a pause-tolerance mechanism; long pauses are handled by **re-register-first on resume** when the idle bound was crossed. Bounds (120 s / 6 h) unchanged.

- **Evidence:** M0.5.3 §2.1–2.2 definitions; HTML Standard reset semantics (F1, renewal report §2).
- **Alternatives considered and rejected:** (a) raising the idle timeout — rejected: it widens the bearer-credential exposure window to fix a UX problem the renewal path solves properly; (b) a heartbeat to keep the idle timer alive — rejected: violates the binding rule that only accepted *media* requests refresh idle (assignment §3.5).

### D-A2 — Proactive renewal recommended; reactive 404-recovery demoted to safety net

**[TECH]** The core schedules replacement registration at 5 h 30 m (30 min before the absolute bound) and on resume-after-long-idle; the element rebinds through the §6 sequence. Reactive recovery after a 404 remains specified (test 6) but is not the primary path.

- **Rationale:** proactive swap is a planned observable event; 404 mid-playback is a user-visible stall (HTML Standard F2: the element surfaces network failure as `error`).
- **[DEFAULT]** 5 h 30 m trigger; 15 s rebind-readiness timeout; one automatic renewal retry before `RenewalFailed`. All labelled engineering defaults.
- **Alternatives rejected:** silent mid-stream capability rotation (impossible — the media element holds a fixed URL); extending absolute lifetime on activity (violates the activity-proof bound the owner-reviewed M0.5.3 model established).

### D-A3 — Two refresh mechanisms kept distinct

**[TECH]** Mechanism 1 (upstream signed-URL refresh: same streamId, same capability, no rebind) and Mechanism 2 (local capability renewal: new streamId, new capability, rebind) are specified separately and must never be conflated (renewal report §3).

- **Evidence:** M0.5.2/M0.5.3 expiry lifecycle (Mechanism 1, unchanged); HTML Standard F1 (Mechanism 2 requires rebind because source change resets the element).

### D-A4 — Rebind procedure with explicit reset semantics

**[TECH]** Rebind is **not** transparent: position and buffer are lost at rebind (F1); the contract captures position/intent before, waits for `loadedmetadata` (F3), restores clamped to seekable ranges, restores intent, confirms continuation, then releases the old registration. Never claimed: decoder/buffer preservation.

- **Evidence:** HTML Standard §4.8.11 (retrieved 2026-12-24; Living Standard updated 2026-12-21).
- **[GATE]** Webview-specific timing/event order on WebView2 and WebKitGTK: G-A1 (M-L1).

### D-A5 — Per-class continuity; SequentialOnly bounds untouched

**[TECH]** FullySeekable: full restore. PartiallySeekable: clamp to window + typed honest degradation; empty window → `ContinuityUnavailable`. SequentialOnly: renewal invokes the **same** M0.5.3 bounded recovery machinery (64 MiB / 30 s / 2 attempts / 1 concurrent); renewal is not a loophole; restart/cancel semantics unchanged (M0.5.3 accepted contract retained verbatim).

### D-A6 — Suspend semantics: boot-time counting required; clock API is a gate

**[TECH]** Required semantics: suspend time counts toward capability bounds (a suspended laptop must not present an "aged" capability as fresh). Evidence: Linux `CLOCK_MONOTONIC` excludes suspend while `CLOCK_BOOTTIME` includes it (man7.org `clock_gettime(2)`); Rust `std::time::Instant` does not guarantee suspend advancement. **[GATE]** The exact Rust/platform API mapping (G-C1) is not asserted — no platform clock code was inspected or tested in this milestone. Wall-clock jumps are irrelevant by construction (monotonic source only).

## 2. Workstream B decisions

### D-B1 — Positive eligibility replaces allow-by-omission

**[TECH]** Policy `lythora-ssrf-policy-v3`: acceptance requires **positive** qualification — IPv4 address inside an ALLOCATED/LEGACY /8 of the committed IANA IPv4 Address Space Registry snapshot (2025-10-10), or IPv6 inside `2000::/3` (IPv6 Address Space Registry, 2025-10-23; RFCs 3513/4291) — then special-purpose deny overrides (both special-purpose registries: 2026-12-08 / 2025-10-09) and transition-form denials. Unknown/malformed/unallocated → deny. No residual allow path exists; "fail-closed" is used strictly.

- **Evidence:** all four registries fetched 2026-12-24 (snapshot dates as printed); positive policy report §2–§3.
- **Alternatives rejected:** (a) keeping M0.5.3 E4 + check B (the defect: omission-based); (b) a language-runtime `is_global` helper — rejected unverified: data source/version/coverage not validated against these registries (gate G-B2 records the condition under which it could ever be considered); (c) "Globally Reachable" column as allow signal — rejected on M0.5.3's verified finding that special-purpose entries carry that flag (anycast/relay/translation infrastructure).

### D-B2 — IPv4 multicast denial restored

**[TECH]** `224.0.0.0/4` denied, structurally (RESERVED /8s `224/8`–`239/8` fail P2 by construction, verified in the fetched snapshot) and explicitly (deny row). Denied even under provider-authorized hostnames.

- **Evidence:** IANA IPv4 Address Space Registry snapshot (2025-10-10): 224/8–239/8 all RESERVED/Multicast.

### D-B3 — Blanket `.255` denial removed; limitation stated

**[TECH]** The M0.5.3 "directed broadcast denied by rule" clause is removed: directed-broadcast status depends on network prefix/host bits (RFC 919/922) which destination context cannot establish. `255.255.255.255/32` (limited broadcast, registered) remains denied. Eligible unicast ending `.255` is **not** denied. Directed broadcasts inside allocated space are an **accepted bounded residual risk** (requires passing check B first; no known CDN pattern) — stated honestly, not heuristically "solved".

### D-B4 — Reproducible generation and honest drift treatment

**[TECH]** Policy v3 generated deterministically from four committed machine-readable snapshots (generator + inputs committed; byte-identical regeneration is test 30). CI drift gate (G-B1) fails the build on registry deltas. **Residual update-latency risk stated plainly:** CI cannot protect an already-released app; the runtime policy stays conservative because P2 excludes unallocated/newly-allocated space by default and deny lists only grow.

### D-B5 — Three-check model and all M0.5.2/M0.5.3 safeguards retained

**[TECH]** Resolver provenance, provider destination authorization (label-boundary, evidence-driven, no speculative hosts), DNS pinning, per-hop redirect revalidation (max 5, https-only, no credentials), no pooling, no proxy env, no Happy Eyeballs, typed errors and redaction: all unchanged. Check B never overrides check C and vice versa.

## 3. Owner decisions

**None required by M0.5.4.** Every correction resolved from existing owner-approved constraints (M0.5.3 bounds, M0.5.2 three-check model, M0.5.3 SequentialOnly contract) plus authoritative registry/standards evidence. The deferred set is unchanged: code-signing budget, Apple account, store packaging, `LICENSE` copyright string, conditional encoder-licensing decision.

## 4. Traceability

| Decision | Source evidence | Governing M0.5.4 document |
|---|---|---|
| D-A1…A6 | HTML Standard §4.8.11 (2026-12-21); man7 `clock_gettime(2)`; Rust `Instant` docs; M0.5.3 contracts | Renewal & Continuity Contract |
| D-B1…B5 | IANA IPv4 Address Space (2025-10-10), IPv4 Special-Purpose (2026-12-08), IPv6 Address Space (2025-10-23), IPv6 Special-Purpose (2025-10-09) — all fetched 2026-12-24; RFCs 6890/4291/3513/5771/919/922; OWASP SSRF sheet | Positive IP Destination Eligibility Policy; IP Range and Broadcast Corrections |
| Non-regression N1–N20 | M0.5.2/M0.5.3 clauses | Cross-Document Supersession Map §1–§2 |

## 5. What this record does not claim

No implementation. No tests run. No runtime verification of continuity, renewal, or SSRF behaviour. No security effectiveness proof. No legal conclusion. Wording standard retained: "independently implemented replacement with documented provenance controls."