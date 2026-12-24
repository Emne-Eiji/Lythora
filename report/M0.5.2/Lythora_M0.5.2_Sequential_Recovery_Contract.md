# Lythora M0.5.2 — Sequential Recovery Contract (Superseding)

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.1/Lythora_M0.5.1_Remote_Stream_and_Media_Server_Contract.md` §5.1 (SequentialOnly recovery) and its interruption-resume rule. M0.5.1 preserved unmodified. Documentation-only; no benchmark-derived limits are invented — every bound below is a stated engineering default with rationale.

This contract is complete and independently readable.

---

## 1. The defect being corrected

M0.5.1 allowed a `SequentialOnly` stream (upstream ignored Range; no seek support) to recover after an interruption by "reconnecting from byte 0 of the upstream" and re-buffering the prefix until the preserved playback position. That is technically possible but **unbounded**: for a preserved position deep into a long file, recovery could re-download hundreds of megabytes and take minutes, with no cap, no user-visible state, and no failure terminal — effectively an indefinite spinner.

This contract makes recovery **bounded, observable, and fail-closed**.

## 2. Stream capability states (retained from M0.5.1, restated)

The server reports an explicit `StreamCapability` per streamId; the UI/core read it and never infer seekability from HTTP responses:

| State | Meaning | Seek UI |
|---|---|---|
| `FullySeekable` | upstream honours Range (206) or local file | full seek |
| `PartiallySeekable` | cache-window backward seeks only | seek limited to buffered region |
| `SequentialOnly` | upstream ignored Range; forward-only | seek disabled; progress-only |
| `Failed` | terminal error | error UI + typed reason + retry |

**The system never claims seeking is supported on a `SequentialOnly` stream.** The seek control is disabled (not hidden-then-broken), and any seek attempt is rejected at the input layer with a typed `SeekUnsupported`.

## 3. Bounded recovery defaults (engineering defaults; rationale stated)

These are design bounds chosen for the reference desktop class, not measurements:

| Parameter | Default | Rationale |
|---|---|---|
| Max prefix re-download size per recovery | **64 MiB** | Bounds the data cost of one recovery; beyond this the position is "too deep" to re-buffer quietly (see §4) |
| Max recovery duration per attempt | **30 s** | Bounds wall-clock; a prefix re-buffer that cannot reach the position in 30 s is treated as failed, not hung |
| Max repeated recovery attempts (automatic) | **2** per streamId per playback session | Prevents a flapping upstream from looping; after 2 automatic failures the state becomes user-decision (see §5) |
| Max concurrent recovery operations | **1** app-wide | Recovery is a single foreground operation; parallel recoveries would compound bandwidth/memory use |
| Playback state during recovery | **Paused** | Recovery must not race a playing element; playback resumes only on successful re-buffer |
| User-visible progress | **Shown** | A recovery progress indicator (bytes/percent of prefix re-buffered) is required; no silent spinner |

## 4. Behaviour when the preserved position exceeds the recovery limit

If the preserved playback position requires re-buffering more than 64 MiB (or would exceed 30 s) to reach:

1. Recovery is **not attempted silently**. The core emits typed `RecoveryOutOfRange{positionBytes, limitBytes}`.
2. The UI presents an explicit choice: **"Restart from beginning"** (re-buffer from 0, which is within limits for any position the user can reach by playing forward) or **"Cancel"**.
3. The application **may** offer the restart; it never auto-restarts from 0 without user confirmation (that would discard the user's place unexpectedly).
4. If the user cancels, the stream ends in `Failed` with a clear message; no indefinite state.

## 5. Repeated-recovery terminal behaviour

After 2 automatic recovery attempts fail (timeout, size limit, or upstream error):

- The stream enters `Failed` with typed `RecoveryExhausted{attempts}`.
- The UI shows the failure and offers **one explicit user-confirmed retry** (a fresh recovery with a reset counter, treated as a new user-initiated operation) or **restart from beginning** or **cancel**.
- There is **no automatic third attempt** and **no indefinite spinner**: every terminal path is a typed error with a user-visible state and a bounded set of actions.

## 6. Cancellation behaviour

- Recovery runs under the stream's requestId/AbortSignal. Cancellation (stop, source change, supersede, window close) aborts the recovery, releases the partial upstream connection, and drops any stale result via the requestId check.
- A recovery in progress during a source change never mutates the new source's state (stale-result guard, M0.5.1 §5.2 retained).
- Cancellation during recovery is immediate and clean: no orphaned upstream connection, no leaked cache region.

## 7. Interaction with expiry/refresh (cross-reference, not duplication)

Expiry-driven refresh (403/410 or `expiresAt`) is governed by the M0.5.1 expiry lifecycle as superseded by this milestone's traceability record: refresh under a stable streamId, position preserved, capped retries. **Recovery (§3–§5 above) governs the sequential re-buffer after a connection interruption**, which is a distinct mechanism from credential expiry. The two must not be conflated: expiry swaps the upstream URL; recovery re-downloads the prefix. Both are bounded and both report typed states.

## 8. Test specifications (no results claimed)

1. `SequentialOnly` interruption → recovery re-buffers prefix → playback resumes at preserved position (±1 s) within limits.
2. Position beyond 64 MiB prefix → `RecoveryOutOfRange`; UI offers restart/cancel; no silent restart.
3. Two automatic failures → `RecoveryExhausted`; exactly one user-confirmed retry offered; no third automatic attempt.
4. Recovery timeout (30 s) → typed failure; no hang.
5. Cancellation mid-recovery → clean abort; stale result dropped; no orphan connection.
6. Seek attempt on `SequentialOnly` → rejected at input with `SeekUnsupported`; control disabled in UI.
7. Concurrent recovery request while one active → second is queued/rejected per the concurrency bound (1), never parallel.
8. Progress indicator present during recovery (assert a progress event stream, not a static spinner).

## 9. References

- RFC 9110 (HTTP semantics; why a Range-ignoring 200 response cannot be resumed mid-stream by this server): https://datatracker.ietf.org/doc/html/rfc9110
- M0.5.1 Remote-Stream Contract §5 (capability states and expiry lifecycle, as superseded here for recovery).

**Unverified/deferred:** real-world upstream Range-ignoring behaviour frequency (observed during integration; the contract is conservative by design regardless).

## 10. Supersession map

- Supersedes M0.5.1 Remote-Stream Contract §5.1 SequentialOnly recovery rules (unbounded reconnect) with the bounded model here.
- Unchanged: capability-state reporting, expiry/refresh lifecycle (referenced, not re-specified), typed-error discipline.