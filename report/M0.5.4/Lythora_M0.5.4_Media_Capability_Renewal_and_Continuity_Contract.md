# Lythora M0.5.4 — Media Capability Renewal and Continuity Contract

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.3/Lythora_M0.5.3_Capability_Lifetime_and_Expiry_Contract.md` §3.9 (refresh interaction), §6 tests 5/9 (renewal scenarios), and adds the complete lifecycle this milestone requires. The M0.5.3 file is preserved unmodified. All M0.5.3 numeric defaults are **retained**: idle timeout 120 s, absolute lifetime 6 h, accepted-requests-only refresh, strict admission checks, monotonic semantics, no revival, bearer credential, no Origin authorization. Documentation-only; every test here is a specification — none was run.

This document is complete and independently readable.

---

## 1. The defect being corrected

M0.5.3 defined the bounds but not the **player lifecycle around them**. Three contradictions were live:

1. The 6-hour rationale said the lifetime "accommodates long pauses", yet the 120-second idle timeout expires **first** in exactly that scenario — a pause longer than 120 s kills the capability before the absolute bound is ever relevant. The rationale was therefore misleading and is corrected here.
2. Nothing specified what happens when a media request is rejected with 404 after expiry: how the core renews, how the media element is rebound, and how position/intent survive.
3. Nothing specified suspend/resume semantics against monotonic clocks on the supported platforms.

## 2. Verified browser/media facts (sources, retrieved 2026-12-24)

From the WHATWG HTML Standard, Living Standard last updated 2026-12-21 (https://html.spec.whatwg.org/multipage/media.html , §4.8.11 Media elements):

- **F1 — Source replacement resets the element.** Assigning a new `src`/`srcObject` or calling `load()` runs the media resource selection algorithm, which **resets the media element**: playback position returns to the beginning, previously buffered data is discarded, and the element re-enters the loading lifecycle (`emptied` fires, then the load algorithm proceeds). The spec does **not** preserve `currentTime`, `seekable`, or `buffered` across a source change. *(Verified: the standard's reset semantics; implementation behaviour in specific webviews is a runtime gate — see §10.)*
- **F2 — Network failure surfaces as `error`.** A fetch failure during load/playback (including an HTTP 404 response, which is a successful HTTP exchange but a failed media fetch for the element) surfaces through the element's `error` attribute (`MediaError`); the standard's error codes include `MEDIA_ERR_NETWORK` and `MEDIA_ERR_SRC_NOT_SUPPORTED`. The element does not silently retry forever; the application observes `error` and must act.
- **F3 — Seeking requires readiness.** `currentTime` can only be set meaningfully once the element has metadata (`readyState >= HAVE_METADATA`); setting it earlier is clamped/ignored per the seeking algorithm. Restoration sequences must therefore wait for `loadedmetadata` before assigning position.
- **F4 — Events are ordered.** After a rebind, the expected sequence is `emptied` → `loadstart` → `loadedmetadata` → (`loadeddata`/`canplay`) → playback events; stale events from the previous resource may still arrive and must be generation-tagged (§7).

**Engineering inference from F1–F4 (labelled as such):** rebinding is *not* transparent. Any continuity design must capture position/intent **before** the rebind and restore them **after** `loadedmetadata`, and must treat the rebind as a visible interruption (buffer cleared) to the user.

## 3. The two refresh mechanisms (must never be conflated)

### Mechanism 1 — Upstream signed-URL refresh (M0.5.2/M0.5.3 behaviour, unchanged)

- Trigger: upstream expiry (403/410 or `expiresAt` ≥ 80% lifetime).
- Action: server re-resolves the upstream URL through the authorized resolver flow; **registration stays under the same streamId**; the local capability, its timers, and the WebView-facing URL are **unchanged**.
- This is **not** capability renewal. The WebView never learns the upstream URL changed.

### Mechanism 2 — Local capability renewal (new; this contract)

- Trigger: the local bearer capability reaches idle-expiry or absolute-expiry, or is about to (§5).
- The old capability is **terminal** (M0.5.3: no revival). Renewal therefore means: **new registration → new streamId → new capability → new WebView-facing URL → media-element rebind**.
- The old registration is invalidated and released only after the replacement is confirmed (§6 step 9).
- The replacement must not inherit a stale or superseded source: the renewal is executed under the **current** requestId/generation; a renewal whose generation is superseded is dropped (§8).

## 4. Complete capability lifecycle state machine

States (each distinct; expiry reasons are never collapsed):

```
Issued ──▶ Active ──▶ IdleExpired            (120 s without an accepted request)
   │         │
   │         ├──▶ AbsoluteExpired            (6 h from issuance, activity-proof)
   │         └──▶ ExplicitlyInvalidated      (release / supersession / shutdown)
   │
   ├──▶ ReplacementPrepared ──▶ ReplacementActivated ──▶ OldReleased
   │              (new registration minted;      (element rebound;      (old stream +
   │               old still active)              new capability live)   capability dead)
   ├──▶ RenewalFailed ──▶ ContinuityUnavailable (typed failure; user choice)
   └──▶ (normal end) ──▶ OldReleased via release
```

Transitions and rules:

| Transition | Rule |
|---|---|
| Issued → Active | Registration created; capability handed to the playback core once |
| Active → IdleExpired | Monotonic elapsed since `lastAcceptedAt` ≥ 120 s at the next admission check; **only accepted requests set `lastAcceptedAt`** |
| Active → AbsoluteExpired | Monotonic elapsed since `issuedAt` ≥ 6 h, regardless of activity |
| Active → ExplicitlyInvalidated | Release, supersession, or shutdown; immediate; terminal |
| Any expiry/invalidation | Old capability terminal; new requests 404; in-flight admitted requests may complete (M0.5.3 §3.5 retained) |
| ReplacementPrepared → ReplacementActivated | New registration confirmed; element rebind begun (§6); new streamId + capability in force |
| ReplacementActivated → OldReleased | Only after the element has reached `loadedmetadata` on the new URL **or** the rebind definitively failed and the failure path was taken |
| RenewalFailed → ContinuityUnavailable | Renewal attempt(s) failed; typed error; user-visible choices (§8) |

## 5. Proactive renewal decision (recommended; rationale stated)

**Recommendation: proactive re-registration before the absolute deadline, plus idle-aware handling on resume. Reactive 404-recovery remains the safety net, not the primary path.**

- **Absolute-bound proactive renewal.** The core schedules a replacement registration when monotonic elapsed since `issuedAt` reaches **5 h 30 m** (i.e. 30 minutes before the 6 h bound — engineering default, adjustable). Rationale: a proactive swap during active playback is a planned, observable event; a 404 mid-playback is a user-visible stall. The renewal does not need to interrupt playback for seekable streams only if the element rebind is fast; for any stream, the rebind sequence (§6) is executed at a safe point (paused, or at a segment boundary for the fetch path).
- **How the core knows:** it owns `issuedAt`/`lastAcceptedAt` (monotonic) from registration time; no server polling is needed, and **no heartbeat is added** — a heartbeat would violate the M0.5.3 rule that only accepted *media* requests refresh the idle timer. The scheduler uses its own internal clock, not media traffic.
- **Idle expiry on long pause.** If the element has been idle ≥ 120 s (the pause exceeded the idle bound), the core **does not assume** the capability is valid on resume. Resume trigger: on a resume action (user play, or OS resume — §9) when `now - lastAcceptedAt ≥ idleTimeout`, the core performs a **re-registration first** (same rebind sequence, §6) and only then resumes. If the pause was shorter than the idle bound, resume proceeds on the existing capability with no rebind — the common case stays transparent.
- **Renewal always requires a new streamId** (M0.5.3 binding rule retained). The WebView-facing URL changes; the element rebind handles it (§6).
- **Duplicate renewal prevention:** one renewal in flight per streamId; a second trigger while one is active is a no-op (state is `ReplacementPrepared`/`Activated`). Renewal generation is checked against the current requestId at activation; a superseded renewal is discarded without touching the element.
- **Failure surfacing:** renewal failure (resolver error, registration refused) → `RenewalFailed` → `ContinuityUnavailable` with typed reason and the user choices of §8. One automatic retry of the renewal is permitted before declaring failure (engineering default; bounded, distinct from the SequentialOnly recovery attempts, which are a different mechanism and untouched).

## 6. Media-element rebind and continuity procedure (all seekable classes)

Executed identically for proactive absolute renewal and idle-expiry-on-resume:

1. **Capture** (before any change): last meaningful `currentTime` (the core's own tracked position, not a fresh read that could be stale); `paused` intent; current rate/volume/track selections.
2. **Create replacement registration** (new streamId, new capability, same source per current requestId). Failure here → `RenewalFailed` path; element untouched.
3. **Rebind:** assign the new URL to the media element (or `srcObject`/`load()` per the backend's engine). Per F1 this resets position and buffer — accepted cost, documented.
4. **Wait for readiness:** `loadedmetadata` (F3). Timeout: 15 s (engineering default) → renewal-failure path.
5. **Restore position:** set `currentTime` to the captured position **clamped to the new element's `seekable` ranges** (§7 per-class rules).
6. **Restore intent:** if the captured intent was playing, call `play()`; if paused, remain paused. Rate/volume/track selections reapplied.
7. **Confirm continuation:** first `timeupdate`/`playing` event at the restored position (±tolerance) marks `ContinuityRecovered`.
8. **Release the old registration** (server-side invalidation + cleanup) only now.
9. **Generation guard:** every step runs under the renewal generation; stale events/requests from the old registration are dropped (§8). The old capability is dead by then regardless (expiry/invalidation), so a late old-URL request 404s harmlessly.

**Never claimed:** that the rebind preserves decoder state or buffered data. It does not (F1). The user may see a brief re-buffer; that is the honest cost of capability renewal and is stated as such.

## 7. Per-stream-class continuity behaviour

### 7.1 FullySeekable

Full §6 procedure. Position restored anywhere in the new stream's seekable range (a fresh registration of the same source exposes the same range for local files and range-supporting upstreams). Continuity expected to succeed; failure only on infrastructure error.

### 7.2 PartiallySeekable

§6 procedure, with the position **clamped to the replacement stream's available seekable window**. If the captured position falls **outside** the new window:

- The element is seeked to the **nearest in-window position** (the window edge nearest the captured position), and the UI reports: "resumed near your position; the stream only allows seeking within the buffered window" — a typed, honest degradation, never a silent jump claim.
- If the window is empty (degenerate), treat as `ContinuityUnavailable` with the user choices of §8.

### 7.3 SequentialOnly

**The accepted M0.5.3 recovery contract governs, unchanged and un-loopholed:** 64 MiB max prefix re-download; 30 s max per attempt; two automatic attempts; one concurrent recovery app-wide; paused during recovery; progress displayed; no seekability claim; restart-from-beginning discards the old position and never re-downloads toward it; cancel is terminal with no hidden retry (M0.5.3 Sequential Recovery Semantics §§2–4, retained verbatim).

- Capability renewal on a SequentialOnly stream uses the §6 rebind, but **position restoration is subject to the M0.5.3 recovery bounds**: re-establishing the old position on a fresh sequential registration means re-buffering the prefix — which **is** a recovery operation and must obey 64 MiB / 30 s / 2-attempts / 1-concurrent. **Renewal must not become a loophole:** the renewal path invokes the same bounded recovery machinery (same counters, same typed errors); it does not get a fresh allowance.
- If the position exceeds the bounds: `RecoveryOutOfRange` → user choices restart-from-beginning (discards position) or cancel (terminal). Exactly as M0.5.3.
- If continuity cannot be restored within the rules: typed `ContinuityUnavailable` and the user choices below. **Never** silently restart; never claim the old position was recovered when it was discarded.

## 8. Failure, cancellation, and stale-result handling

- **Renewal failure** (registration refused, rebind timeout, readiness never reached): state `RenewalFailed` → `ContinuityUnavailable`. User-visible state with typed reason and choices: **Retry** (one bounded automatic retry already consumed; user retry allowed, resets the renewal counter once), **Restart from beginning** (position discarded, per M0.5.3 semantics), **Cancel** (terminal; stream ends `Failed{ContinuityUnavailable}`; no hidden retry).
- **Supersession during renewal:** a new source request supersedes; the renewal generation is stale; the renewal result is dropped; the element is bound only to the new source. Old-registration events cannot mutate the new source's state (generation guard, §6 step 9).
- **Concurrent renewal attempts:** prevented by the one-in-flight rule (§5); a test asserts the counter stays at 1.
- **Shutdown during renewal:** in-memory renewal state dies with the process; no orphan registration survives (server memory-only, M0.5.3 §2.3).
- **Idle-expiry ambiguity on resume:** resolved by re-register-first when the idle bound was crossed (§5); the alternative — optimistically resuming and eating a 404 — is rejected because F2 shows the element surfaces the failure as a user-visible error event, and recovery from it is the same rebind procedure with worse UX.

## 9. Suspend/resume and clock semantics

- **Requirement:** elapsed-time semantics must be immune to (a) wall-clock changes and (b) OS suspend not advancing the security clock. M0.5.3's monotonic-clock rule is retained; this section defines the *required behaviour* per platform and the verification gate.
- **Required semantics (platform-independent contract):** a capability's idle and absolute bounds measure **process-observable elapsed time**, and suspend time must count toward the bounds — i.e. suspending the machine must **not** silently freeze a capability's lifetime. Rationale: a frozen lifetime would let a suspended-and-resumed laptop present a capability issued "yesterday" as fresh, which defeats the exposure-window bound.
- **Platform research status (honest):** Rust's `std::time::Instant` is monotonic on all supported platforms, but whether it **advances across system suspend** is platform-specific: on Windows `QueryPerformanceCounter` behaviour across sleep is documented as not guaranteed to advance; on Linux, `CLOCK_MONOTONIC` does **not** advance across suspend while `CLOCK_BOOTTIME` does (man pages `clock_gettime(2)`: CLOCK_MONOTONIC "does not include time the system was suspended"; CLOCK_BOOTTIME does). **Therefore the required implementation choice is `CLOCK_BOOTTIME`-equivalent semantics on Linux and a wall-clock-anchored monotonic hybrid on Windows** — but the exact Rust API mapping (`std::time::Instant` vs ` CLOCK_BOOTTIME` via libc vs a hybrid) is an **implementation gate (G-C1)**, not asserted here, because no platform clock code was inspected or tested in this milestone.
- **Resume-after-long-suspend behaviour (contract):** on OS resume, the core re-evaluates both bounds against the elapsed-since-last-check value (which includes suspend time under the required semantics). If either bound is crossed: apply §5's idle-aware resume rule (re-register first) or, for absolute expiry, the proactive/expiry renewal path. The media element's own `error` event (F2) is the backstop if the core missed the window.
- **Wall-clock jumps (forward/backward):** irrelevant by construction — bounds use the monotonic/boot-time source, never the wall clock. Tests 25 covers both directions.

## 10. Test specifications (26; specifications only — none run)

| # | Scenario | Setup → Action | Expected state | Network/assertions |
|---|---|---|---|---|
| 1 | Pause < 120 s, resume | Pause at t0; resume at t0+60 s | No rebind; same capability; element resumes | Zero new registrations; `lastAcceptedAt` refreshed by pre-pause requests |
| 2 | Pause > 120 s, resume | Pause; resume at t0+300 s | Re-register-first: new streamId+capability; rebind; position restored | Old capability 404s if probed after resume-before-rebind; new registration count = 1 |
| 3 | Requests while paused keep idle active | Paused but buffer-refill requests continue | Capability stays Active | `lastAcceptedAt` advances; no expiry at t0+300 s |
| 4 | Absolute expiry during uninterrupted playback | Playback continues 6 h+ (test-scale bound) | Proactive renewal fired at 5 h 30 m mark; no 404 observed by element | Renewal counter = 1; rebind occurred; position continuity asserted |
| 5 | Proactive replacement before absolute expiry | Same as 4, assert timing | ReplacementPrepared → Activated → OldReleased in order | Old registration released only after `loadedmetadata` on new URL |
| 6 | Reactive replacement after expired-capability 404 | Disable proactive path (test flag); let idle expire mid-buffer | Element `error` (F2) → core detects → renewal → rebind | Exactly one renewal; element recovers or reaches ContinuityUnavailable |
| 7 | Rejected probes don't refresh idle | Bad-capability requests every 30 s | Capability still IdleExpired at bound | `lastAcceptedAt` unchanged across probes |
| 8 | In-flight request crosses expiry | Long segment request admitted at bound−1 s | Request completes; next admission 404 | No mid-transfer kill; counter shows 1 completion |
| 9 | Renewal gets new streamId+capability | Any renewal | New streamId ≠ old; new capability ≠ old | Both differ; old URL 404s post-release |
| 10 | Upstream refresh retains streamId+capability | Mechanism-1 trigger (403) | Same streamId, same capability, timers unchanged | WebView URL unchanged; no element rebind |
| 11 | Replacement URL reaches correct element | Two elements exist in test harness | Only the owning element rebound | Event log shows rebind on owner only |
| 12 | Element reset/readiness sequence | Rebind executed | `emptied`→`loadstart`→`loadedmetadata` observed; position set after metadata (F1/F3) | Event order asserted |
| 13 | Position restoration, FullySeekable | Capture p; rebind | `currentTime` ≈ p after restore | ±1 s tolerance |
| 14 | Position within window, PartiallySeekable | Capture p inside new window | Restored at p | — |
| 15 | Out-of-window, PartiallySeekable | Capture p outside new window | Clamped to nearest window edge; typed degradation message shown | No silent claim of exact restore |
| 16 | SequentialOnly within bounds | Capture p; renewal | Bounded recovery re-buffers prefix ≤64 MiB/30 s; resumes at p | Recovery counters shared with M0.5.3 machinery |
| 17 | SequentialOnly beyond bounds | Capture p beyond 64 MiB prefix | `RecoveryOutOfRange`; restart/cancel choices; **no** automatic prefix download | Traffic counter from byte 0 = 0 until user acts |
| 18 | Restart never re-downloads toward old position | Select restart during ContinuityUnavailable | Position 0; fresh attempt from start | Traffic from byte 0 equals forward-playback consumption only (M0.5.3 test retained) |
| 19 | Renewal failure terminal state | Force registration failure | `ContinuityUnavailable`; Retry/Restart/Cancel shown; no hidden retry | State machine assertions |
| 20 | Supersession during renewal | New source requested mid-renewal | Renewal generation stale; dropped; element bound to new source only | Old events cannot mutate new state |
| 21 | Concurrent renewal attempts | Trigger renewal twice rapidly | One in flight; second no-op | Renewal counter = 1 |
| 22 | Shutdown during renewal | Kill during ReplacementPrepared | No orphan registration; clean exit | Server state empty after restart |
| 23 | Sleep beyond idle timeout | Suspend 300 s (boot-time semantics) | On resume: re-register-first applied | Bound crossed detected via boot-time elapsed |
| 24 | Sleep beyond absolute lifetime | Suspend past 6 h equivalent | On resume: absolute-expiry renewal path | No capability revival |
| 25 | Wall-clock jump | Step system clock ±2 h during Active | Bounds unaffected | Monotonic source asserted; no revival on backward jump |
| 26 | Stale media event after replacement | Old-registration `timeupdate` arrives post-rebind | Dropped by generation guard | New state unchanged |

## 11. References (retrieved 2026-12-24)

- WHATWG HTML Standard, §4.8.11 Media elements (reset on source change; error events; seeking readiness): https://html.spec.whatwg.org/multipage/media.html (Living Standard, last updated 2026-12-21 per page header)
- Linux `clock_gettime(2)` man page (CLOCK_MONOTONIC excludes suspend; CLOCK_BOOTTIME includes it): https://man7.org/linux/man-pages/man2/clock_gettime.2.html
- Rust `std::time::Instant` (monotonic clock; platform suspend behaviour not guaranteed by the API): https://doc.rust-lang.org/std/time/struct.Instant.html
- M0.5.3 Capability Lifetime and Expiry Contract (bounds retained); M0.5.3 Sequential Recovery Semantics (recovery bounds retained); M0.5.2 report 1 (capability bearer model).

## 12. Unverified items (explicit)

1. Webview-specific rebind timing and event ordering on WebView2 (Windows) and WebKitGTK (Ubuntu 24.04 / Fedora) — **runtime gate G-A1** (M-L1).
2. Exact Rust clock API satisfying boot-time semantics on each platform — **implementation gate G-C1** (§9).
3. Whether any webview retries a 404 media URL internally before firing `error` (affects reactive-path latency, not the design) — **runtime gate G-A2**.
4. The 5 h 30 m proactive-renewal trigger and 15 s rebind timeout are engineering defaults, not measured values.
5. Nothing in this contract has been implemented or runtime-tested.