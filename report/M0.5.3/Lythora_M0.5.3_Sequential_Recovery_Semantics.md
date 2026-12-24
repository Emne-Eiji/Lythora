# Lythora M0.5.3 — Sequential Recovery Semantics

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.2/Lythora_M0.5.2_Sequential_Recovery_Contract.md` §4 (the "Restart from beginning" definition and its parenthetical claim) and §5 (the bundled "restart from beginning" option), which contradicted themselves: restarting "from byte zero" was described as recovering toward the preserved position. M0.5.2 preserved unmodified. Documentation-only; specifications only.

This document is complete and independently readable. All M0.5.2 report 5 bounds are **retained unchanged**: 64 MiB max prefix re-download, 30 s max per attempt, 2 automatic attempts, 1 concurrent recovery app-wide, playback paused during recovery, progress shown, `SequentialOnly` streams never claim seek support (seek control disabled; `SeekUnsupported` at input).

---

## 1. The defect being corrected

M0.5.2 §4 said that when the preserved position exceeds the recovery limits, the UI offers "Restart from beginning" and described it as "(re-buffer from 0, which is within limits for any position the user can reach by playing forward)". That parenthetical is wrong and the sentence is self-contradictory:

- "Restart from beginning" and "re-buffer from 0 **toward the previous position**" are different operations. Re-buffering from 0 *up to* the old position is exactly the unbounded prefix download this contract exists to bound — it can be just as large as the failed recovery.
- A genuine restart **discards** the previous position and plays from zero. It never re-buffers toward the old position, and it must never be presented as having "recovered" the old position.

M0.5.3 separates the operations cleanly.

## 2. The three distinct operations (never conflated)

| Operation | What it does | Position outcome | Bounded by |
|---|---|---|---|
| **1. Recovery to the preserved position** | Re-download the prefix from byte 0 **up to the preserved position**, then resume playback there | Position preserved; playback resumes at old position | 64 MiB / 30 s / 2 auto-attempts (§1 retained) |
| **2. Restart from beginning** | **Discard** the preserved position; reset position to **zero**; begin a fresh playback attempt from the start of the stream | Position := 0; previous position forgotten for this session | Trivially bounded (plays from 0); no prefix re-download toward any old position |
| **3. User-confirmed retry after exhaustion** | After 2 automatic failures, the user explicitly confirms one more attempt at **operation 1** (recovery to the preserved position), with the counter reset | Position preserved if it succeeds; same failure path if it fails | Same 64 MiB / 30 s bounds as operation 1; exactly one user-confirmed attempt per exhaustion event |

**Operation 2 is not a recovery.** Its success criteria are "playback starts from zero"; it makes no claim about the old position. The UI must not label it "resume", and logs must record it as `restart_from_beginning`, never `recovery`.

### 2.1 "Restart from beginning" — precise definition

1. Discard the previous playback position for this stream session.
2. Reset the playback position to zero.
3. Begin a new playback attempt from the start of the stream (a new connection from byte 0, played forward).
4. Do **not** continue re-buffering toward the previous position — there is no "toward"; playback simply proceeds from 0 at normal pace.
5. Do not represent the operation as successful recovery of the previous position.

### 2.2 "Cancel" — precise definition

1. Cancel the recovery operation immediately.
2. Abort all associated network activity (upstream connection(s) for the recovery).
3. Release temporary recovery resources (partial cache regions, timers, the recovery task).
4. Transition to the documented terminal state: stream state `Failed` with typed reason `RecoveryCancelled` (user-initiated), playback stopped.
5. Preserve **no** hidden automatic retry: cancel is terminal for this stream session; any further playback is a new user action (re-open).

### 2.3 Optional "Try to resume at the previous position" action

If the UX offers a distinct user action to attempt operation 1 **after** automatic exhaustion (i.e. operation 3), it:

- remains subject to the **same** 64 MiB / 30 s bounds;
- if the preserved position exceeds those bounds (the condition that caused `RecoveryOutOfRange`), the action is **refused with a clear explanation** ("this position is too far into the file to resume; restart from the beginning or cancel") — it is not offered as a button that will certainly fail, and if offered by state-machine convenience it must fail immediately with the typed error, never by starting a doomed download;
- is exactly one attempt per exhaustion event (operation 3's definition).

## 3. Position reset and state transitions (complete table)

| Event | Position | Stream state | Notes |
|---|---|---|---|
| **Successful recovery** (op 1 within bounds) | Preserved position | `Playing` (resumed) | Resume at old position ±1 s; progress indicator cleared |
| **Restart from beginning** (op 2) | **0** | `Playing` (new attempt from start) | Old position discarded; `restart_from_beginning` logged |
| **Cancel** (op on recovery in flight) | Unchanged until stop completes | `Failed{RecoveryCancelled}` | Network aborted, resources released; no retry |
| **User-confirmed retry** (op 3) | Preserved position | Recovery running → `Playing` or `Failed` per outcome | Counter reset once; same bounds |
| **Recovery exhausted** (2 auto-failures, no user action yet) | Preserved position | `Failed{RecoveryExhausted}` | UI offers: retry (op 3, bounds-checked), restart (op 2), cancel (op 2.2) |
| **Out-of-range detected** | Preserved position | `Failed{RecoveryOutOfRange}` (or UI choice state) | No silent restart; UI offers restart (op 2) or cancel; resume action refused per §2.3 |
| **Source supersession during recovery** | New source: its own position rules | Old stream `Failed{Superseded}`; new source independent | Stale recovery result dropped by requestId check; no mutation of the new source |
| **Application shutdown during recovery** | Persisted position is whatever was last committed before shutdown | Process ends; recovery task dies with it | Recovery state is in-memory only; nothing to clean beyond normal shutdown |

## 4. Invariants (restated as hard rules)

1. **No automatic unbounded retry path exists.** Automatic recovery is capped at 2 attempts; anything beyond requires explicit user action, which is itself bounds-checked.
2. **Restart never initiates prefix re-download toward the previous position.** Selecting restart discards the position first; there is no code path where a restart decision leads to a bounded-but-large prefix download.
3. **SequentialOnly streams never claim seeking support** (unchanged; seek disabled, `SeekUnsupported` at input).
4. **Recovery and restart are never the same operation in code, logs, or UI copy.** Distinct typed errors, distinct log events, distinct UI labels.
5. **Expiry/refresh (credential lifecycle) remains distinct from recovery (connection lifecycle)** — cross-reference to the M0.5.2 expiry contract as retained; this document governs only interruption recovery.

## 5. Test specifications (specifications only; none run)

1. Successful recovery resumes at preserved position ±1 s; progress indicator present during, cleared after.
2. **Restart test (the key correction):** select restart → assert position == 0, assert **no** re-download toward the old position (traffic counter from byte 0 equals only what forward playback consumed), assert log event is `restart_from_beginning` and not `recovery*`.
3. Cancel → network activity aborted (connection counter), resources released, terminal `Failed{RecoveryCancelled}`, no subsequent automatic attempt.
4. Out-of-range → `RecoveryOutOfRange`; resume action refused with explanation if offered; restart available.
5. Exhaustion after 2 auto-attempts → `RecoveryExhausted`; exactly one user-confirmed retry permitted; second exhaustion → no further automatic attempt.
6. User-confirmed retry exceeding bounds → immediate typed refusal, no download started.
7. Supersession mid-recovery → stale result dropped; new source unaffected; old stream `Failed{Superseded}`.
8. Shutdown mid-recovery → clean process exit; no orphan recovery task (in-process assertion).
9. Idle/absolute capability interaction: recovery requests carry the current capability; an expired capability during recovery → typed `CapabilityExpired` path (M0.5.3 capability contract governs), recovery does not silently retry with a stale credential.
10. Seek attempt on a `SequentialOnly` stream during or after recovery → `SeekUnsupported`; control disabled.

## 6. References

- RFC 9110 (why a Range-ignoring 200 response cannot be resumed mid-stream by this server): https://datatracker.ietf.org/doc/html/rfc9110
- M0.5.2 report 5 (bounds retained verbatim in §1 above); M0.5.2 expiry lifecycle (distinct mechanism, cross-referenced).

## 7. Unverified items

- Real-world frequency of Range-ignoring upstreams (integration observation; the contract is conservative regardless).
- Nothing implemented or tested.