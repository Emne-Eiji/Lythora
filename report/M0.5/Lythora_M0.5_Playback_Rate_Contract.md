# Lythora M0.5 — Playback-Rate Contract

**Date:** 2026-12-23 · **Operator:** Saffron (Perch) · Corrects M0.4 Target Architecture §2 (playback state model). Documentation-only; no implementation.

## 1. Problem

M0.4's state model had a single `PlayState` with a `Boosting(rate≤2)` variant, conflating the user's **normal selected rate** with the **temporary hold-Space boost**. That conflation makes the contract ambiguous: which rate does the backend apply, and what happens to the user's selection when boost ends? This document replaces that part of the model. It is a correction, not a second boost feature.

## 2. State fields (three, separate)

```ts
selectedRate: number   // user's normal rate; 0.25–4.0; persisted; never touched by boost
boostActive:  boolean  // true while the Space key is held (and playback conditions met)
effectiveRate: number  // the ONLY value pushed to the backend; derived, never stored
```

Invariant: `selectedRate` is written only by explicit user rate actions. Boost never writes it. `effectiveRate` is always recomputed, never independently set.

## 3. Effective-rate calculation

```
BOOST_RATE = 2.0        // hard cap (owner-approved)

effectiveRate = boostActive ? min(BOOST_RATE, max(selectedRate, 1.0))
                            : selectedRate
```

Design note (technical decision under the owner's constraint "boost max 2×"): boost means "hurry up". If the selected rate is already above 2×, boost must not *slow down* playback, so boost holds the current rate (which is already ≥2×, above the cap's intent). If selected rate is below 2× (including 1×), boost jumps to exactly 2×. Boost at 2× selected stays 2×.

## 4. Case table (the contract)

| # | Situation | boostActive | selectedRate | effectiveRate | Backend rule |
|---|---|---|---|---|---|
| 1 | Normal playback, 1× | false | 1.0 | 1.0 | apply on change only |
| 2 | Normal playback, 4× | false | 4.0 | 4.0 | apply on change only |
| 3 | Hold Space, selected 1× | true | 1.0 | 2.0 | backend rate → 2.0 |
| 4 | Hold Space, selected 1.5× | true | 1.5 | 2.0 | backend rate → 2.0 |
| 5 | Hold Space, selected 2× | true | 2.0 | 2.0 | no change (already 2.0) |
| 6 | Hold Space, selected >2× (e.g. 3×) | true | 3.0 | 3.0 | no change; boost is a no-op above the cap |
| 7 | Release Space | false | unchanged | selectedRate | backend rate → selectedRate |
| 8 | Rate change while Space held | true | new value | recomputed per §3 | backend follows new effectiveRate (e.g. select 3× during boost → stays 3×) |
| 9a | Pause while held | stays true* | unchanged | — | paused; on resume, effectiveRate reapplied |
| 9b | Stop / change source while held | **forced false** | unchanged | selectedRate | boost ends with the session; new source loads at selectedRate |
| 9c | Window focus lost while held | **forced false** | unchanged | selectedRate | blur ends boost (key events are lost on blur; do not trust a keyup that may never arrive) |
| 10a | Repeated keydown (auto-repeat) | idempotent | unchanged | unchanged | repeat keydown while boostActive is a no-op |
| 10b | Missed keyup | — | — | — | blur handler and stop/source-change are the recovery paths; additionally a focus/visibility check on resume re-evaluates boost state |

\* Pause does not cancel the hold: the user may still be physically holding Space. effectiveRate is retained so resume is seamless. If the key was released during pause, the keyup event is still processed normally (case 7).

## 5. State transitions

```
Space keydown (playable, not boosting):  boostActive false → true ; effectiveRate = f(selectedRate)
Space keyup:                             boostActive true → false ; effectiveRate = selectedRate
Space keydown while boostActive:         no-op
Space keydown while paused:              boostActive → true (state recorded); no backend rate change until resume, then applied
blur / focus loss:                       boostActive → false (if true)
stop / changeSource:                     boostActive → false (if true), before teardown
selectedRate change (user action):       selectedRate := clamp(v, 0.25, 4.0); effectiveRate = boostActive ? f'(new) : new
```

**Backend update rule:** the backend receives `setRate(effectiveRate)` only when the computed value differs from the last value sent. No redundant backend calls; no path where `selectedRate` is overwritten by the boost machinery.

**Persistence:** `selectedRate` persists across sessions. `boostActive` never persists (a fresh session always starts un-boosted).

## 6. Failure handling

- If the backend rejects a rate (unsupported value), the orchestrator reverts to the last accepted rate and surfaces a typed `RateUnsupported` error once; `selectedRate` is untouched.
- A keyup arriving after stop/change-source is a stale event: dropped by the requestId/state check (M0.4 §2 staleness design), never resurrecting boost.

## 7. Test requirements (one test per contract row)

1. Effective-rate unit tests for all ten cases, pure function `computeEffective(selectedRate, boostActive)`.
2. Transition tests: keydown/keyup idempotency (10a), blur clears boost (9c), stop/change-source clears boost (9b).
3. Backend-call tests: `setRate` called only on effective-rate change (cases 5, 6 assert **no** call); resume-after-pause reapplies rate (9a).
4. Persistence test: selectedRate survives restart; boostActive never does.
5. Stale-event test: keyup after source change does not mutate state.
6. Cap test: no input can produce effectiveRate > max(2.0, selectedRate); selectedRate > 4× is clamped at input.

## 8. M0.4 disposition

Supersedes: `PlayState` variant `Boosting(rate≤2)` and any single-rate handling in M0.4 Target Architecture §2 and Product Scope §1 ("Hold-Space speed boost … capped at 2×"). The cap and the feature are unchanged; only the state model is corrected. The M0.4 files are preserved unmodified as historical records; see `report/M0.5/M0.4_Corrections_Addendum.md`.