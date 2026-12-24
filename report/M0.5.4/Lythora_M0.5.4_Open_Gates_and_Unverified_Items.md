# Lythora M0.5.4 — Open Gates and Unverified Items

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Consolidates every gate and unverified assumption remaining after M0.5.4. Documentation closure ≠ implementation or runtime acceptance: **every gate below remains open** until separately authorized and performed.

## 1. Runtime gates (M-L1 / integration; not performed)

| # | Gate | Specified in | Why open |
|---|---|---|---|
| G-A1 | Webview rebind timing and event ordering (`emptied`→`loadstart`→`loadedmetadata`→restore) on WebView2 (Windows) and WebKitGTK (Ubuntu 24.04, Fedora) | Renewal contract §6, §10 tests 11–14 | No runtime tests authorized; standard behaviour known (F1–F4), engine timing unknown |
| G-A2 | Whether any target webview internally retries a 404 media URL before firing `error` (affects reactive-path latency only) | Renewal contract §12.3 | Same |
| G-A3 | Full renewal test battery 1–26 (incl. proactive renewal, sleep, wall-clock jumps, stale events) | Renewal contract §10 | Specifications only |
| G-B3 | Full classification test battery 1–30 + B1–B12 | Positive policy §7; broadcast corrections §3 | Specifications only |

## 2. Implementation gates (code/milestones; not performed)

| # | Gate | Specified in |
|---|---|---|
| G-C1 | Platform clock API satisfying boot-time suspend semantics (Windows / Ubuntu 24.04 / Fedora); `std::time::Instant` alone is insufficient per man7 `clock_gettime(2)` evidence | Renewal contract §9 |
| G-C2 | Renewal scheduler + generation-guard implementation (5 h 30 m trigger; one-in-flight; stale-renewal drop) | Renewal contract §5, §8 |
| G-C3 | Policy-table generator committed (four snapshots → deterministic tables; byte-identical regeneration) | Positive policy §5; test 30 |
| G-C4 | Dependency-ledger entries unchanged from M0.5.2 (libvpx, libopus, OpenH264 candidates) — no M0.5.4 impact, still pending | M0.5.2 report 3 |
| G-C5 | Provider destination policy populated from recorded resolver outputs (no speculative hosts) | Positive policy §3 P5 |

## 3. Platform-specific media lifecycle gates

- Windows/WebView2: rebind + seek-clamp behaviour on capability renewal (G-A1).
- Ubuntu 24.04 / Fedora WebKitGTK: same, plus the existing M-L1 matrix (Origin observation, WebM/MP4 playback per M0.5.2) — unchanged by M0.5.4, still open.

## 4. Clock/suspend verification gates

- G-C1 above; additionally: empirical confirmation that the chosen clock source counts suspend time on each supported platform (a small runtime check at implementation time; specified as required behaviour in renewal contract §9, verification deferred).

## 5. SSRF source-data and generator gates

- G-B1: CI registry-drift diff against the four committed snapshots (build-time; fails on delta).
- G-B2: if an implementation ever considers an `is_global`-style helper, its exact version/data source/semantics/IPv4-IPv6 coverage/test behaviour must first be verified against the committed snapshots — currently unused by design.
- Snapshot staleness: committed snapshots are point-in-time (2025-10-09 … 2026-12-08); live registries may differ today; CI gate closes this at build time, not now.

## 6. CI drift gates

- G-B1 covers detection; the review-and-reversion procedure (owner-visible diff, policy version bump) is specified in positive policy §5 but not yet exercised (no CI exists).

## 7. Test specifications not yet run

- Renewal contract §10: 26 tests. Positive policy §7: 30 groups. Broadcast corrections §3: B1–B12. **All are specifications; none executed.** No test is marked passed anywhere in M0.5.4.

## 8. Remaining assumptions and residual security risks

1. 5 h 30 m proactive trigger and 15 s rebind timeout are engineering defaults, not measured values.
2. Per-/8 allocation status does not guarantee per-address assignment/reachability; eligibility is an allocation-status test with a deliberately bounded claim (positive policy §8.2).
3. **Directed-broadcast residual risk:** subnet-broadcast addresses inside allocated space are not individually identifiable from destination context; bounded by check B; accepted, not solved (broadcast corrections §2.2).
4. **Update-latency residual risk:** between a registry change and the next app release, the shipped table is stale; P2's conservative direction (new allocations excluded by default) and deny-lists-only-grow limit exposure; stated, not eliminated (positive policy §5).
5. Renewal adds a user-visible re-buffer interruption on long pauses/long sessions (honest cost of capability renewal; stated in renewal contract §6).
6. Pre-baseline authorship of the 73 baseline files remains Unknown (M0.2); unaffected by M0.5.4.

## 9. Deferred owner decisions (unchanged set)

- Code-signing certificate budget (first Windows release).
- Apple developer account (macOS milestone).
- Store packaging (indefinite).
- `LICENSE` copyright-holder string (clean-room completion).
- Encoder licensing (conditional: only if both M-L1 variants fail).

**No new owner decision arose from M0.5.4.**

## 10. Documentation closure vs acceptance (explicit separation)

M0.5.4 closes **documentation** defects: the capability-lifecycle gap, the allow-by-omission residual, the multicast omission, and the invalid `.255` rule. It does **not** close any runtime, implementation, or CI gate above. Playback continuity, capability renewal, and SSRF policy behaviour remain unverified until the gates are performed under separate authorization.