# Lythora M0.5.4 — Cross-Document Supersession Map

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Clause-level replacement/retention map for M0.5.4. Historical M0.5.2/M0.5.3 reports are preserved unmodified. Documentation-only.

Reading rule: where an M0.5.2/M0.5.3 clause and an M0.5.4 document differ on a mapped clause, **M0.5.4 governs**.

---

## 1. Clause-level supersession table

### Workstream A — Capability renewal and continuity

| # | Historical document | Exact section | Existing wording/decision | M0.5.4 replacement | Replace or retain | Dependent contracts and tests | Unresolved gate |
|---|---|---|---|---|---|---|---|
| A1 | M0.5.3 Capability Lifetime report | §2.2 absolute-lifetime rationale ("covers any realistic single viewing session … including long pauses") | Rationale implied long pauses were accommodated by the 6 h bound | Renewal report §1, §5: the 120 s idle bound expires first in long-pause scenarios; the rationale is corrected and idle-aware resume (re-register-first) is specified | **Replaced** (rationale corrected; bounds unchanged) | M0.5.3 §2.2 idle/absolute definitions retained; tests 1–3, 23 | G-A1 (webview rebind timing) |
| A2 | M0.5.3 Capability Lifetime report | §3.9 (upstream refresh does not rotate capability) | Refresh under stable streamId retains capability/timers | Renewal report §3 Mechanism 1 restates this verbatim and adds Mechanism 2 (local renewal = new streamId + new capability + rebind) as the distinct mechanism | **Retained** (Mechanism 1) + **extended** (Mechanism 2 new) | M0.5.2 expiry lifecycle; tests 10, 16 | — |
| A3 | M0.5.3 Capability Lifetime report | §2.1/§2.2/§2.3 (idle 120 s; absolute 6 h; explicit invalidation) | Bounds and concepts | Renewal report §4 state machine adopts all three unchanged; adds lifecycle states (ReplacementPrepared/Activated, OldReleased, RenewalFailed, ContinuityRecovered/Unavailable) | **Retained** (bounds, concepts) + **extended** (states) | All renewal tests | G-C1 (clock API) |
| A4 | M0.5.3 Capability Lifetime report | §3 timer semantics (admission checks, monotonic, strict `<`, no revival, in-flight completion, no heartbeat) | Security timer rules | Renewal report §4/§5 retain every rule; §5 explicitly forbids heartbeats; §9 adds suspend/boot-time semantics on top of monotonic requirement | **Retained** + **clarified** (suspend semantics) | Tests 7, 8, 23–25 | G-C1 |
| A5 | M0.5.3 Capability Lifetime report | §6 tests 5, 9 (absolute expiry; new streamId on renewal) | Test specs | Renewal report §10 supersedes with 26 tests (superset; same numbering intent, expanded scenarios incl. proactive renewal, sleep, wall-clock jumps, stale events) | **Replaced** (superset) | — | — |
| A6 | M0.5.2 Media-Element Auth report | §2 (bearer capability; no Origin auth) | Auth model | Renewal report §3/§4 retain bearer model and no-Origin rule | **Retained** | M0.5.2 §6 M-L1 matrix | G-A1, G-A2 |
| A7 | M0.5.2 Remote-Stream / M0.5.1 contracts | requestId/generation controls; stream registration ownership | Request-generation machinery | Renewal report §6/§8 reuse the existing requestId/generation controls for renewal; no new concurrency primitive introduced | **Retained** | Tests 20, 21, 26 | — |

### Workstream B — SSRF address eligibility

| # | Historical document | Exact section | Existing wording/decision | M0.5.4 replacement | Replace or retain | Dependent contracts and tests | Unresolved gate |
|---|---|---|---|---|---|---|---|
| B1 | M0.5.3 SSRF report | §2 E4 ("eligible only in combination with check B") + §3 limitation | Allow-by-omission residual | Positive policy report §3 P2: acceptance requires positive allocation qualification (IPv4 ALLOCATED/LEGACY /8; IPv6 `2000::/3`); no residual allow path | **Replaced** | Policy v3 tables; tests 1, 2, 19, 29 | G-B1 (CI drift), G-B2 (helper vetting, unused) |
| B2 | M0.5.3 SSRF report | §4 policy id `lythora-ssrf-policy-v2` | Version + maintenance | Positive policy report §5: **v3**, four committed snapshots, deterministic generator, precedence rules, CI drift gate, honest residual-latency statement | **Replaced** (version bump) | Tests 25, 26, 28, 30 | G-B1 |
| B3 | M0.5.3 SSRF report | §5 IPv4 list; directed-broadcast sentence | "Directed broadcast (x.y.z.255) is denied by rule" | Broadcast corrections report §2: blanket rule **removed**; limited broadcast `255.255.255.255/32` retained; prefix-dependence limitation stated; no replacement heuristic | **Replaced** | Tests B6, B12; policy test 9 | — |
| B4 | M0.5.2 SSRF report §2.1 / M0.5.3 §5 | Multicast `224.0.0.0/4` | Denied in M0.5.2; omitted from M0.5.3 consolidated list | Broadcast corrections report §1: denial **restored** via P2 (RESERVED /8s `224/8`–`239/8`, address-space snapshot 2025-10-10) + explicit deny row; multicast denied even under authorized hostnames | **Retained in substance / restored** | Tests B1–B5, B10, B11; policy tests 5, 27 | — |
| B5 | M0.5.2 SSRF report | §1 three-check model; §3 DNS/connection procedure; §4 provider policy; §6 error hygiene | Core safeguards | Positive policy report §3 P5, §6 retain all unchanged | **Retained** | Policy tests 20–24 | — |
| B6 | M0.5.3 SSRF report | §3 registry-property semantics (Globally Reachable ≠ safe) | Verified fact | Positive policy report §2/§6 retain | **Retained** | — | — |

### Non-regression confirmations (explicit)

| # | Decision | Status in M0.5.4 |
|---|---|---|
| N1 | M0.5.3 idle timeout = 120 s | **Unchanged** |
| N2 | M0.5.3 absolute lifetime = 6 h (engineering default) | **Unchanged** |
| N3 | Accepted media requests alone refresh idle | **Unchanged** |
| N4 | Rejected requests never refresh timers | **Unchanged** |
| N5 | Expiry terminal for old capability | **Unchanged** |
| N6 | New local capability registration = new streamId + capability | **Unchanged** (now operationalized by the rebind procedure) |
| N7 | Upstream signed-URL refresh retains streamId + capability, no timer reset | **Unchanged** (Mechanism 1) |
| N8 | No Origin-based authorization | **Unchanged** |
| N9 | Capability = short-lived bearer credential | **Unchanged** |
| N10 | Credential-redaction requirements | **Unchanged** |
| N11 | Three-check SSRF model | **Unchanged** |
| N12 | Provider hostname allowlisting separate from address eligibility | **Unchanged** (reinforced: check B never overrides check C) |
| N13 | DNS pinning, redirect validation, no-pooling safeguards | **Unchanged** |
| N14 | Max redirect hops = 5 | **Unchanged** |
| N15 | IPv4/IPv6 special-purpose denial | **Unchanged** (extended: positive P2 superset) |
| N16 | IPv4 multicast denial (M0.5.2) | **Restored and retained** |
| N17 | Blanket IPv4 `.255` denial | **Removed** (M0.5.3 clause), not replaced by another heuristic |
| N18 | M0.5.3 SequentialOnly recovery contract | **Accepted and unchanged** — renewal invokes the same bounded machinery (64 MiB / 30 s / 2 attempts / 1 concurrent); no loophole (renewal report §7.3) |
| N19 | M0.5.2 Blob fallback and FFmpeg encoder feasibility | **Unchanged** |
| N20 | Clean-room and licensing boundaries | **Unchanged** |

## 2. Numerical and terminology consistency matrix

| Value/term | Where used in M0.5.4 | Consistent? |
|---|---|---|
| Idle timeout 120 s | Renewal report §1, §4, §5, §10 | Yes — single value everywhere |
| Absolute lifetime 6 h; proactive trigger 5 h 30 m | Renewal report §4, §5, §10 | Yes — trigger is 30 min before the bound, stated as engineering default |
| Rebind readiness timeout 15 s | Renewal report §6 step 4, §12 | Yes |
| Recovery bounds 64 MiB / 30 s / 2 / 1 | Renewal report §7.3 (quoted from M0.5.3), §10 tests 16–18 | Yes — identical to M0.5.3 values |
| Redirect hops 5 | Positive policy §3 P5 reference, §6 | Yes — unchanged from M0.5.2/M0.5.3 |
| Policy versions v1 → v2 → **v3** | Positive policy §5; broadcast corrections §4 | Yes — v3 current; v2 explicitly superseded |
| "bearer capability URL" | Renewal report §3/§4 | Yes — M0.5.2/M0.5.3 terminology retained |
| "idle expiry" vs "absolute expiry" vs "explicit invalidation" | Renewal report §2, §4 | Yes — three distinct terms, never interchanged |
| Mechanism 1 (upstream refresh) vs Mechanism 2 (capability renewal) | Renewal report §3 | Yes — distinct, never conflated |
| "fail-closed" usage | Positive policy §3 | Used only where no residual allow path exists (per assignment rule) |
| SequentialOnly / FullySeekable / PartiallySeekable | Renewal report §7 | Yes — same class names as M0.5.1/M0.5.2/M0.5.3 |

## 3. Affected test specifications (inventory)

- Renewal report §10: tests 1–26 (all specifications; none run).
- Positive policy report §7: tests 1–30 (all specifications; none run).
- Broadcast corrections report §3: tests B1–B12 (all specifications; none run).
- Superseded-but-superseded-by-superset: M0.5.3 capability §6 tests 1–14 (subsumed by renewal §10), M0.5.3 SSRF §8 tests 1–12 (subsumed by positive policy §7). M0.5.3 files remain as historical records.