# Lythora M0.5.5 — Media Registration Release and Rollback Semantics

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** the conflicting old-registration release conditions in `report/M0.5.4/Lythora_M0.5.4_Media_Capability_Renewal_and_Continuity_Contract.md` §4 (state machine: "OldReleased … only after loadedmetadata … OR the rebind definitively failed") and §6 step 9 ("release only after the element has reached loadedmetadata … or the rebind definitively failed and the failure path was taken") — which conflicted with §6 step 7's continuity-confirmation requirement. M0.5.4 preserved unmodified. Documentation-only; specifications only.

This document is complete and independently readable. All M0.5.4 media decisions are retained except the release-condition inconsistency resolved here (idle 120 s, absolute 6 h, proactive trigger 5 h 30 m, re-register-first, accepted-only refresh, no heartbeat, bearer model, new streamId on renewal, same streamId on upstream refresh, generation guards, per-class handling — all unchanged).

---

## 1. The defect being corrected

M0.5.4 described the old-registration release point two different ways:

- State machine (§4): old registration released after "`loadedmetadata` on the new URL **OR** the rebind definitively failed".
- Procedure (§6 step 9): released "only after the element has reached `loadedmetadata` on the new URL **or** the rebind definitively failed and the failure path was taken" — while step 7 required **continuity confirmation** before marking `ContinuityRecovered`.

These are different commit conditions: `loadedmetadata` is a readiness signal; continuity confirmation is a success signal (restored position + intent state). Releasing the old registration at `loadedmetadata` could orphan a stream whose rebind later failed at seek/play restoration; releasing only after full continuity leaves no defined path for the failure cases. M0.5.5 defines **one authoritative commit point** with explicit proactive-rollback and expired-capability-failure branches.

## 2. Terminology

- **Old registration:** the current (pre-renewal) streamId + capability + server-side stream record.
- **Replacement registration:** the new streamId + new capability + new WebView-facing URL, prepared under the current requestId/generation.
- **Commit point:** the single observable event at which the replacement becomes the active playback registration and the old registration becomes eligible for invalidation/cleanup.
- **Continuity confirmation:** intent-aware success evidence (§3.2), not merely `loadedmetadata`.

## 3. The authoritative model

### 3.1 Preparation before release (principle A/B)

A replacement registration must be **fully prepared** — new streamId, new capability, new URL, correct current requestId/generation ownership — **before** the old registration is intentionally released. Preparation failure never touches the old registration.

### 3.2 Continuity confirmation is intent-aware (principle C/D)

`loadedmetadata` alone is **not** continuity confirmation. Confirmation depends on the captured user intent:

- **Intended playback:** confirm the new element has (a) reached `loadedmetadata`, (b) had the captured position restored (set `currentTime`, clamped per stream class), and (c) entered a playing/progress state — i.e. a `playing` event or a `timeupdate` advancing from the restored position. Only then is continuity confirmed.
- **Intended pause:** confirm the new source is ready (`loadedmetadata` reached), position restoration completed where applicable, and the element **remains paused**. A `playing` event is **not** required for a deliberately paused user; requiring one would hang the commit for paused sessions.

### 3.3 The single commit point

**The replacement becomes active and the old registration becomes release-eligible exactly when intent-aware continuity confirmation succeeds (§3.2) for the current generation.** One condition, observable (media-element event sequence), deterministic, generation-bound.

### 3.4 Stale-event and supersession guards (principles E/F)

- Media events and async results from the old registration carry the old generation; the generation guard drops them — they never mutate the replacement's state.
- A superseded request (newer requestId) never releases or mutates a registration owned by a newer request: release operations check generation ownership before acting.

### 3.5 In-flight old-registration requests (principle G)

In-flight requests on the old registration follow the existing rules unchanged: requests admitted before expiry may complete (M0.5.3/M0.5.4 in-flight allowance); stream release aborts what must be aborted; cancelled requests surface as typed cancellations. No new behaviour.

### 3.6 No leaks (principle H)

Every path reaches one of: commit (old released), proactive rollback (old retained, replacement discarded), or terminal failure (both cleaned). Server-side stream records and response resources are cleaned on each path; no orphan registrations survive shutdown (server memory only).

## 4. Case 1 — Proactive renewal while the old capability is still valid

(Proactive absolute renewal at 5 h 30 m, or any renewal initiated before the old capability's bounds are crossed.)

1. **Prepare** replacement registration (§3.1). Failure → `RenewalFailed` → user choices (M0.5.4 §8 retained); old registration untouched and still valid.
2. **Rebind** the media element to the replacement URL (HTML Standard reset semantics: position/buffer cleared — M0.5.4 §2 F1 retained).
3. **Restore** captured position (clamped per class) and intent (§3.2).
4. **Commit on continuity confirmation** (§3.3): old registration invalidated and cleaned up; renewal recorded.
5. **Rollback eligibility (while old capability valid):** if the rebind or restoration fails **and the old capability has not expired or been invalidated**, rollback is supported:
   - **Eligibility check:** monotonic elapsed for the old capability still within both bounds (idle and absolute) at the moment of rollback, and generation ownership current.
   - **Rollback sequence:** rebind the element **back to the old URL** (same procedure as any rebind: wait `loadedmetadata`, restore position/intent), discard the failed replacement registration (invalidate + cleanup), retain the old registration as active. Log `renewal_rolled_back`.
   - **If the old capability expires or is invalidated during the replacement attempt** (the 120 s idle or 6 h absolute bound is crossed while rebinding): **rollback is refused** — the old URL is dead; the flow falls to Case 2's failure path. A terminal capability is never revived by rollback.
6. **Old registration is not released before the commit point** unless it has independently expired or been invalidated (in which case Case 2 applies from that moment).

## 5. Case 2 — Idle or absolute expiry has already occurred

1. The old capability is **terminal** (M0.5.3/M0.5.4: no revival). The old media URL **cannot** be used as a fallback — not for rollback, not for resume.
2. **Register the replacement before rebinding** the element (registration-first; the WebView has no valid URL to fall back to).
3. Rebind + restore per §3.2/§3.3. Commit on continuity confirmation; release old registration record (its capability is already dead; the record cleanup is resource hygiene only).
4. **If replacement or rebind fails:** enter the documented terminal/continuity-unavailable state (M0.5.4 §8): typed reason; user choices Retry (bounded), Restart-from-beginning (discards position, M0.5.3 semantics), Cancel (terminal, no hidden retry).
5. **Lifecycle separation (explicit):** the old registration **record** may remain allocated briefly for cleanup (aborting in-flight responses, freeing cache) while the capability's **authorization state** is already terminal. A terminal capability must not become valid again merely because resources remain allocated for cleanup. Cleanup completion and authorization are independent facts; the contract never lets cleanup-alive imply capability-alive.

## 6. Failure, timeout, cancellation behaviour (consolidated)

| Failure | Case 1 (old valid) | Case 2 (old expired) |
|---|---|---|
| Rebind readiness timeout (15 s, M0.5.4 default) | Rollback to old URL if old capability still valid; else terminal | Terminal continuity-unavailable |
| Seek restoration failure | Same as timeout | Same |
| `play()` rejection (intended-playback case) | Rollback if eligible; else terminal | Terminal |
| Supersession mid-renewal | Generation guard drops renewal; element bound to newer source only; old-generation results discarded | Same |
| Shutdown mid-renewal | In-memory state dies; no orphan registration (server memory-only) | Same |
| Stale old-registration event post-commit | Generation guard drops | Same |
| Replacement registration failure | Old untouched; `RenewalFailed` user choices | Old already dead; terminal user choices |

**Never:** release an otherwise-valid old registration prematurely (Case 1 requires commit or eligible rollback); keep an expired capability alive (Case 2 forbids); retain orphan registrations indefinitely (every path terminates in commit, rollback, or cleanup).

## 7. Corrected state transitions (supersedes M0.5.4 §4 table rows)

| Transition | Rule |
|---|---|
| ReplacementPrepared → (rebind attempt) | Replacement fully prepared; old untouched |
| (rebind attempt) → OldReleased | **Only** on intent-aware continuity confirmation (§3.2/§3.3) for the current generation — `loadedmetadata` alone is insufficient |
| (rebind attempt) → RollbackToOld | Rebind/restoration failed AND old capability valid at rollback moment (Case 1); replacement discarded; old retained |
| (rebind attempt) → ContinuityUnavailable | Rebind/restoration failed AND old capability expired/invalidated (Case 2), or rollback not applicable; terminal user choices |
| Any expiry/invalidation during attempt | Case 2 rules apply from that moment; rollback refused |
| Supersession at any point | Generation guard; newer request owns state |

## 8. Test specifications (14; specifications only — none run)

1. Proactive renewal, intended playback: commit occurs only after `playing`/progress at restored position; old released after commit; `renewal_committed` logged.
2. Proactive renewal, intended pause: commit after `loadedmetadata` + restored position + element paused; **no `playing` event required**; old released after commit.
3. `loadedmetadata` reached but seek restoration fails → **old registration NOT released**; rollback (Case 1) or terminal (Case 2) per old-capability validity.
4. `play()` rejected after restore (intended playback) → same as 3.
5. Rollback success: element rebinds to old URL, position/intent restored, replacement discarded and cleaned, old remains active and valid.
6. Rollback refused: old capability expires mid-attempt → no rebind-to-old; terminal path taken; expired capability never used.
7. Expired-capability replacement failure → `ContinuityUnavailable`; user choices shown; no claim that old playback can resume; old record cleaned without implying validity.
8. Generation guard: stale `timeupdate`/`error` from old registration after commit → dropped; replacement state unchanged.
9. Supersession mid-renewal → renewal dropped; newer request's registration untouched; no release of newer-owned registration.
10. In-flight old request at commit → completes or aborts per existing in-flight rules; no double-free, no leak.
11. Timeout paths (readiness, seek, play) each reach exactly one terminal/rollback state; counters assert no orphan registrations.
12. Shutdown mid-renewal → clean exit; server state empty after restart.
13. SequentialOnly renewal: commit/rollback rules apply, but position restoration obeys M0.5.3 recovery bounds (64 MiB / 30 s / 2 attempts / 1 concurrent); no fresh allowance; restart/cancel semantics unchanged.
14. Dual-condition regression: no document or test treats `loadedmetadata` as sufficient for old-registration release (the M0.5.4 inconsistency cannot recur).

## 9. Superseded M0.5.4 clauses (exact)

| M0.5.4 clause | Existing wording | Disposition |
|---|---|---|
| §4 state table, ReplacementActivated → OldReleased | "only after the element has reached `loadedmetadata` on the new URL **or** the rebind definitively failed and the failure path was taken" | **Replaced** by §3.3 single commit point + §4/§5 case model |
| §6 step 9 | "Release the old registration … only now" (after confirmation) with step 4's loadedmetadata wait | **Clarified/merged**: loadedmetadata is a readiness gate within the procedure; release requires intent-aware continuity confirmation (§3.2) |
| §6 step 7 | "`ContinuityRecovered`" marking | **Retained** and now bound to the single commit point |
| §4 state machine (no rollback state) | — | **Extended** with RollbackToOld (Case 1) and the expired-capability refusal rule |
| §8 failure table | renewal-failure choices | **Retained**; extended with the Case 1/Case 2 split of §6 table |

## 10. Unverified items

Webview event-ordering and timing assumptions (rebind readiness, `playing` vs `timeupdate` reliability on WebView2/WebKitGTK) remain runtime gate G-A1 (M-L1), unchanged. Nothing implemented or tested.