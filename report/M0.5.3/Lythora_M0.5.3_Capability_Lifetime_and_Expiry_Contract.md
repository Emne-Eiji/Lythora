# Lythora M0.5.3 — Capability Lifetime and Expiry Contract

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.2/Lythora_M0.5.2_Media_Element_Authentication_and_Capability_Security.md` §2 (Time limitation row) and §4 (retry/expiry behaviour), which stated only a "120 s idle (whichever first)" timeout without defining an absolute lifetime. M0.5.2 preserved unmodified as a historical record. Documentation-only; specifications only — no runtime tests performed or claimed.

This document is complete and independently readable. It governs the lifetime of the short-lived, per-stream **bearer capability URL** introduced in M0.5.2 report 1; all other properties of that credential (128-bit CSPRNG, per-stream scope, fail-closed 404s, credential-only auth for the media-element path, no Origin-based authorization) are unchanged and remain governed there.

---

## 1. The defect being corrected

M0.5.2 §2 specified expiry as "invalidated on stream release, playback-request supersede, application shutdown, or 120 s idle (whichever first)". An **inactivity timeout is not a lifetime**. If every accepted request refreshes the idle timer, a capability kept busy by a long playback session — or by an attacker keeping it busy — remains valid indefinitely. The contract did not state whether an absolute bound from issuance existed. This document closes that gap by separating three distinct concepts and defining each precisely.

## 2. Three distinct lifetime concepts (never used interchangeably)

### 2.1 Idle timeout (activity bound)

- **Definition:** the maximum period a capability may go without an **accepted** capability request before it expires.
- **Value (engineering default):** **120 seconds** (unchanged from M0.5.2).
- **Refresh rule:** only an **accepted** request (valid capability, valid stream, within both lifetime bounds) refreshes the idle timer. Rejected requests (bad capability, expired capability, wrong stream) **never** refresh it — an attacker probing with guesses must not be able to extend anything, and neither may a client retrying against an already-dead capability.
- **Concurrent requests:** do not affect expiry semantics. A request in flight does not count as activity for a *new* expiry decision; expiry is evaluated at request-admission time (§3).

### 2.2 Absolute lifetime (issuance bound)

- **Definition:** the maximum period from capability **issuance** (stream registration), regardless of any subsequent activity. Activity never extends it.
- **Value (engineering default):** **6 hours (21,600 s)**.
- **Rationale (engineering reasoning, not a measured result):** the capability exists to serve one playback session's media requests. Six hours covers any realistic single viewing session (including long films and long pauses-with-app-open) with wide margin, while bounding the worst-case exposure window of a leaked URL to one work/session day at most. A shorter value would force mid-session re-registration complexity for no security gain (re-registration is a core-level event the WebView does not observe mid-stream); a longer value widens the leak window with no product benefit. **Label: engineering default; adjustable at implementation without contract change, provided it remains ≥ the longest expected single-session playback duration.**

### 2.3 Explicit invalidation (event bound)

The capability is invalidated **immediately and unconditionally** by any of:

| Event | Trigger |
|---|---|
| Stream release | Orchestrator calls `releaseStream(streamId)` (playback stop, normal end) |
| Supersession | A newer playback request (new requestId) replaces the owning request; old stream and capability invalidated atomically |
| Application shutdown | Process termination; capabilities live in server memory only and die with it (never persisted) |
| Capability rotation | See §4 (upstream refresh under a stable streamId) |

Explicit invalidation is **not** expiry: it is event-driven, immediate, and produces the same fail-closed 404 response. Expiry and invalidation must never be conflated in code, logs, or docs.

## 3. Timer semantics (precise)

1. **Admission-time evaluation.** Every incoming media request is evaluated at admission: (a) capability matches the stream; (b) now < issuedAt + absoluteLifetime; (c) now < lastAcceptedAt + idleTimeout (or no prior accepted request: condition (b) alone governs). All three must hold. Failure of any → 404, no side effects, no timer mutation.
2. **Accepted range requests refresh the idle timeout.** Range requests are ordinary media requests; each accepted one resets `lastAcceptedAt := now`.
3. **Rejected requests never refresh anything.** No timer mutation on any failure path (this includes malformed capabilities, expired capabilities, wrong-stream capabilities, and requests after explicit invalidation).
4. **Concurrent requests:** each is admitted independently under §3.1. Expiry is a point-in-time admission check; there is no background revocation thread required, though the server MAY proactively discard expired registrations (permitted, not required — admission-time checks are sufficient and simpler).
5. **Request started before expiry may finish after it.** Expiry gates **admission**, not in-flight responses. A request admitted while still valid completes normally even if admission-time passes mid-transfer. This is deliberate: killing an in-flight segment mid-transfer would surface as a playback stall for the legitimate client. The response stream itself remains cancellable via stream release (which aborts it).
6. **Expiry prevents new requests immediately.** The first request admitted after the bound produces 404 — no grace period, no last-chance acceptance.
7. **Clock comparisons.** All bounds use a single monotonic clock source within the server process (no wall-clock reads for lifetime decisions; wall clock is immune to nothing here and monotonic time cannot be moved backwards by system-clock changes). `issuedAt` and `lastAcceptedAt` are recorded as monotonic instants. Comparison is `now < bound` (strict); equality means expired.
8. **No revival.** Once a capability fails admission for any lifetime reason, it can never become valid again: release/supersede/shutdown are terminal for that capability; idle/absolute expiry are terminal for that capability. A new capability requires a **new registration** (new streamId + new capability), produced by the core, not by the client.
9. **Upstream refresh (expiry-recovery) interaction.** When the upstream URL is refreshed under a **stable streamId** (the M0.5.2 expiry lifecycle), the capability is **NOT** rotated and its timers are **NOT** reset: the refresh is a server-side credential-swap against the same registration the client is already using; rotating the capability mid-stream would break the WebView's media element (it holds the old URL). The absolute lifetime continues to run from the original issuance. If the absolute lifetime expires while playback is ongoing, the core handles re-registration at the next legitimate re-open (seek-after-end, source change); an ongoing uninterrupted playback session that outlives the absolute lifetime is accepted residual exposure, bounded by §2.2's 6-hour default. (Alternative considered and rejected: silent capability rotation invisible to the WebView — impossible, the URL is fixed once handed to the element.)

## 4. Bearer-credential status (restated, unchanged)

The capability URL is a **bearer credential**: possession permits access within its scope and validity period. The protections are unguessability (128-bit CSPRNG), narrow scope (one streamId, one media type), bounded lifetimes (§2), and fail-closed responses. Nothing in this contract weakens that model, and no Origin-based authorization is reintroduced (M0.5.2 report 1 §1–§2 remain in force for everything this document does not restate).

## 5. Credential hygiene (consolidated; M0.5.2 §5 retained and tightened)

- **Never log** the complete capability URL or the capability value; access logs record `/stream/<id>/<redacted>`.
- **Never expose** capability material in user-facing error messages (typed errors only).
- **No capability values** in analytics (none exists — no telemetry), crash reports, or diagnostics bundles; the media-server URL table is excluded from diagnostics by design.
- **No persistence:** capability values live only in server memory for the runtime lifetime; never written to disk, config, or logs.
- **No unrelated-component exposure:** the capability is minted at registration, passed once to the playback core, and held only there; no other subsystem receives it.
- **Referrer/diagnostics surface:** loopback media requests carry no cross-origin referrer value worth protecting; the app emits no navigation that could leak the URL.

## 6. Test specifications (specifications only; none run)

| # | Scenario | Expected |
|---|---|---|
| 1 | Idle timeout without activity | Capability valid at t+119 s, 404 at t+121 s (no requests after issuance) |
| 2 | Idle timeout refreshed by accepted requests | Requests at t=0, 100, 200 s with absolute bound not reached → all accepted (idle timer resets each time) |
| 3 | Rejected requests do not extend validity | Repeated 404s (bad capability) near the idle bound → the original capability still expires at the bound |
| 4 | Absolute expiry despite continuous activity | Accepted request every 30 s; at t > 6 h (test-scale: shortened bound) → 404 despite the idle timer being fresh |
| 5 | Request started before expiry | Segment request admitted at t = bound − 1 s completes fully past the bound |
| 6 | Request started after expiry | Same request re-issued at t = bound + 1 s → 404 |
| 7 | Release invalidation | `releaseStream` → immediate 404 for subsequent requests; in-flight response aborted |
| 8 | Supersession invalidation | New requestId replaces owner → old capability 404s immediately; new stream works |
| 9 | Shutdown invalidation | Process restart → all previous capabilities 404; new registrations work |
| 10 | Expiry followed by reuse attempt | Post-expiry request with the same URL → 404; no revival on any later request |
| 11 | Concurrent requests | Two simultaneous valid requests both admitted; one accepted + one rejected does not affect the accepted one's timers |
| 12 | Clock-boundary behaviour | Requests at exactly `issuedAt + absoluteLifetime` and `lastAcceptedAt + idleTimeout` → both 404 (strict `<` comparison); monotonic clock cannot be rewound to revive |
| 13 | Upstream refresh preserves capability | Expiry-driven upstream swap under stable streamId → same capability continues to work; timers unchanged; absolute bound still governs |
| 14 | Log hygiene | Full log capture during the above contains no capability value (assert redaction) |

## 7. References

- M0.5.2 report 1 (capability model, auth design) — superseded only per §header.
- RFC 6238 / general monotonic-clock practice for lifetime bounds (no external spec governs application-level capability TTLs; this is an engineering contract).
- No new external sources were required; this correction is internal contract consistency.

## 8. Unverified items (declared)

- The 6-hour absolute default and 120 s idle default are engineering recommendations, not validated figures.
- Whether any target WebView holds a media-element request open longer than the in-flight allowance in pathological cases — M-L1 observation item, not a contract change.
- Nothing in this document has been implemented or tested.