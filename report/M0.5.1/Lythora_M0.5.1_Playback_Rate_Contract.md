# Lythora M0.5.1 — Playback-Rate Contract (Superseding)

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5/Lythora_M0.5_Playback_Rate_Contract.md` §3 formula and the cases derived from it. The M0.5 file is preserved unmodified as a historical record; this document is the authoritative rate contract. Documentation-only; no implementation.

## 1. Defect corrected

M0.5 published:

```
effectiveRate = boostActive ? min(2.0, max(selectedRate, 1.0)) : selectedRate
```

That formula is wrong for its own documented behaviour. At `selectedRate = 3×, boostActive = true` it yields `min(2.0, 3.0) = 2.0` — holding Space would **slow playback from 3× to 2×**, violating the approved rule "boost never slows playback". The M0.5 case table also asserted "no change" for that case, contradicting its own formula. The `max(..., 1.0)` clamp was similarly wrong: at `selectedRate = 0.25×` the approved behaviour is a boost **to** 2×, not "stay at 1×".

## 2. Corrected formula

```
BOOST_RATE = 2.0        // hard cap (owner-approved)

effectiveRate = boostActive ? max(BOOST_RATE, selectedRate)
                            : selectedRate
```

Properties, verified against every case:

- `selectedRate ≤ 2×` and boost: raises to exactly 2× (never slows).
- `selectedRate ≥ 2×` and boost: unchanged (boost is a no-op; never slows).
- No boost: `effectiveRate == selectedRate` always.
- `effectiveRate ≥ selectedRate` for all inputs: **boost can never slow playback.**
- `selectedRate` is never written by the boost machinery.

## 3. Three-field model (unchanged from M0.5 §2)

```ts
selectedRate: number   // user's normal rate; 0.25–4.0; persisted; written only by explicit user rate actions
boostActive:  boolean  // true while Space is held and playback conditions met; never persisted
effectiveRate: number  // derived per §2; the ONLY value pushed to the backend; never stored independently
```

## 4. Case table (authoritative; every row must be a test)

| # | selectedRate | boostActive | expected effectiveRate | Notes |
|---|---|---|---|---|
| 1 | 0.25× | false | **0.25×** | normal slow playback |
| 2 | 0.25× | true | **2×** | boost raises from any rate ≤ 2× |
| 3 | 1× | false | **1×** | normal |
| 4 | 1× | true | **2×** | the canonical boost case |
| 5 | 1.5× | true | **2×** | raises to cap |
| 6 | 2× | true | **2×** | already at cap; no-op |
| 7 | 3× | true | **3×** | **must not slow to 2×** (the M0.5 defect) |
| 8 | 4× | true | **4×** | no-op at max selected rate |
| 9 | 4× | false | **4×** | normal |
| 10 | 0.5× | false | **0.5×** | range boundary |
| 11 | 0.25× | true | **2×** | range lower bound + boost |

Input clamping (separate from the formula): `selectedRate` is clamped to [0.25, 4.0] at the input boundary (user action handler), so the formula never sees out-of-range values. `effectiveRate` bounds: `effectiveRate ∈ [0.25, 4.0]` given clamped inputs.

## 5. Lifecycle rules (retained from M0.5 §5, restated completely)

- **Space keydown** while playable and not boosting: `boostActive := true`; backend receives `setRate(effectiveRate)` if it changed.
- **Repeated keydown (auto-repeat):** idempotent no-op while `boostActive` is true.
- **Space keyup:** `boostActive := false`; backend receives `selectedRate`.
- **Pause while held:** boost state **retained** (see §6 for the reviewed reasoning); on resume the retained effective rate is reapplied. A keyup arriving during pause is processed normally.
- **Stop / changeSource:** `boostActive := false` before teardown; new session starts at `selectedRate`.
- **Window blur / focus loss:** `boostActive := false` (key events are unreliable across blur; a keyup may never arrive).
- **Missed keyup recovery:** blur handler, stop/source-change, and a focus/visibility re-check on resume all force boost off. **Playback can never remain permanently boosted**: every path out of the playing state either clears `boostActive` or recomputes `effectiveRate` from `selectedRate`.
- **Rate change while held:** `selectedRate := clamp(v, 0.25, 4.0)`; `effectiveRate` recomputed per §2 (e.g. selecting 3× during boost → stays 3×; selecting 1× during boost → 2×).
- **Stale keyup** (arrives after stop/source change): dropped by the requestId/state staleness rules; never resurrects boost.
- **Backend update rule:** `setRate(effectiveRate)` is called only when the computed value differs from the last value sent. Cases 6 and 8 assert **no** backend call.
- **Persistence:** `selectedRate` persists; `boostActive` never persists.

## 6. Pause-retains-boost: reviewed, retained

Reviewed per the assignment. Retaining boost across pause is compatible with the approved behaviour and is the better UX:

- The user may still be physically holding Space when playback pauses; dropping boost at pause would cause a jarring rate drop on resume for a hold the user never released.
- It cannot cause permanent boost: every exit path (keyup, blur, stop, source change) clears `boostActive` (§5), and the pause path itself never raises the rate — it only preserves the current `effectiveRate`.
- Worst case analysis: user holds Space, pauses, releases Space during pause (keyup processed → boost cleared), resumes → playback at `selectedRate`. Correct. User holds Space, pauses, alt-tabs (blur → boost cleared), resumes → `selectedRate`. Correct.
- Compatibility with the approved "boost, max 2×, never slows" rule: unaffected — pause/resume cannot change the formula's output.

**Decision: retained, with reasoning documented here.** If future evidence shows resume-time rate flicker in a real webview, the fallback is to clear boost at pause; that is a one-line change, not a contract change.

## 7. Failure handling

- Backend rejects a rate (unsupported): revert to last accepted rate, surface typed `RateUnsupported` once; `selectedRate` untouched.
- No path allows `effectiveRate` outside [0.25, 4.0] or below `selectedRate`.

## 8. Test requirements (numerical assertions mandatory)

Tests must assert **the numeric value of `effectiveRate`**, not merely that a transition fired. Minimum suite:

1. **Pure-function table test:** all 11 rows of §4 asserted as `computeEffective(selectedRate, boostActive) === expected` with exact float comparison (values are exactly representable: 0.25, 0.5, 1, 1.5, 2, 3, 4).
2. **Monotonicity property test:** for all `selectedRate ∈ {0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 3.5, 4}`: `computeEffective(r, true) >= computeEffective(r, false)` and `computeEffective(r, true) >= 2.0`.
3. **Lifecycle transition tests:** keydown idempotency (repeat 10× → one state change), blur clears, stop/source-change clears, keyup-during-pause clears, resume-after-pause reapplies retained rate.
4. **Backend-call tests:** `setRate` called with the exact expected value in each of cases 3, 4, 7; **not called** in cases 6, 8.
5. **Stale-event test:** keyup after source change leaves state untouched (assert `boostActive === false` and `effectiveRate === selectedRate`).
6. **Persistence test:** `selectedRate` survives restart; `boostActive` always false at startup.
7. **Clamp test:** input 5× clamps to 4×; input 0.1× clamps to 0.25×.
8. **Missed-keyup test:** simulate keydown without keyup then blur → `boostActive === false`, `effectiveRate === selectedRate` (numerically asserted).

## 9. References

- Owner-approved behaviour: assignment §2 ("Temporary hold-Space boost: 2× maximum, without ever slowing playback") and §3 case table.
- No external protocol involved; this is a pure state contract.

## 10. Supersession map

- Supersedes M0.5 Playback-Rate Contract §3 (formula), §4 cases 3–8 rate values, §7 test items 1 and 6 wording, and the Decision Record §3 formula quote.
- Unchanged from M0.5: three-field model (§2 → §3 above), lifecycle rules (retained verbatim in §5), failure handling direction (§7), no second boost feature.