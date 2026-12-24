# Lythora M0.5.3 — Open Gates and Unverified Items

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Consolidates every runtime, implementation, and owner gate still open after M0.5.3. Documentation-only; nothing here has been performed.

## 1. Runtime gates (require M-L1 / implementation milestones; not performed)

| # | Gate | Where specified | Why open |
|---|---|---|---|
| G1 | Capability idle/absolute expiry behaviour in the actual Tauri WebView on Ubuntu 24.04 and Fedora (tests 1–14 of the capability contract, esp. absolute expiry under continuous activity and in-flight allowance) | M0.5.3 capability contract §6; M-L1 matrix (M0.5.2 report 1 §6) extended with these | No runtime tests authorized; WebKitGTK request scheduling under long sessions unobserved |
| G2 | WebKitGTK media-request `Origin` observation (present/absent/null) — evidence gathering; design does not depend on it | M0.5.2 report 1 §6 test 8 | Requires real Tauri WebView runs |
| G3 | Per-platform Tauri WebView origin strings (fetch-path CORS allowlist values) | M0.5.2 report 1 §3, §7 | Implementation-time verification |
| G4 | WebM/VP9/Opus (Variant B) or MP4/H.264-CBP/AAC (Variant A) playback on target WebKitGTK builds | M0.5.2 report 3 test 2.13 | No builds permitted |
| G5 | WebView memory-pressure signal availability for the Blob fallback guard | M0.5.2 report 4 §6 | Implementation investigation |
| G6 | SSRF policy CI diff gate against IANA registry snapshots (build-time test; registry-drift detection) | M0.5.3 SSRF contract §4, §8 test 9–10 | CI does not exist yet |
| G7 | Recovery restart test (no prefix re-download toward old position; traffic-counter assertion) | M0.5.3 recovery contract §5 test 2 | Requires the media server + playback stack to exist |
| G8 | Real-world frequency of Range-ignoring upstreams | M0.5.2 report 5 §9 | Integration observation |

## 2. Implementation gates (require code/milestones; not performed)

| # | Gate | Where specified |
|---|---|---|
| I1 | Dependency-ledger entries: libvpx, libopus (Variant B); OpenH264 (Variant A) — licence + pinned version + transitive inventory | M0.5.2 report 3 §3; approval happens only in the ledger |
| I2 | Provider destination policy populated from **recorded resolver outputs** (no speculative CDN hosts) | M0.5.3 SSRF contract §7 |
| I3 | Policy-table generator committed (IANA machine-readable snapshot → committed table, reproducible) | M0.5.3 SSRF contract §4 |
| I4 | Crate-level licence re-verification (`cargo metadata`/`cargo-deny`) once toolchain exists | M0.5.2 acceptance report; pending since M0.3 |
| I5 | Monotonic-clock lifetime implementation + admission-check unit tests (capability contract §3, §6) | M0.5.3 capability contract |
| I6 | YouTube CDN host pinning from recorded evidence at first integration | M0.5.2 report 2 §4; M0.5.3 §7 |

## 3. Owner decisions (deferred set; unchanged, none new from M0.5.3)

- Code-signing certificate budget — first Windows release milestone.
- Apple developer account — macOS milestone (after Linux gate).
- Store packaging — deferred indefinitely unless revived.
- `LICENSE` copyright-holder string — clean-room completion.
- Encoder licensing — **conditional**: only if both candidate variants fail the M-L1 release gate.

## 4. Engineering defaults labelled as such (adjustable without contract change)

- Capability absolute lifetime **6 h**; idle timeout **120 s** (M0.5.3 capability §2).
- Recovery bounds **64 MiB / 30 s / 2 attempts / 1 concurrent** (retained from M0.5.2; M0.5.3 recovery §1).
- Blob fallback **256 MiB / 1 concurrent / 512 MiB app budget** (M0.5.2 report 4 §3).
- Redirect cap **5 hops**; stream/cache limits per M0.5.2 report 2 (retained).

All are engineering recommendations, not measured results.

## 5. Unverified assumptions (explicit)

1. That a 6-hour absolute capability lifetime covers every realistic single session (assumption; if a longer session exists, the default adjusts — no contract change needed).
2. That the IANA machine-readable snapshots are stable enough for reproducible generation between fetches (assumption; the CI diff gate is the control if not).
3. That no target WebView holds a media request open beyond the in-flight allowance pathologically (assumption; G1 observes).
4. Pre-baseline authorship of the 73 baseline files remains Unknown (M0.2); disposition unaffected by M0.5.x.

## 6. Statement

No gate in this document has been closed by M0.5.3. M0.5.3 closed three **documentation** defects (capability lifetime definition, SSRF allowance rule, restart semantics); every runtime/implementation verification remains ahead, scheduled per the M0.4 roadmap (M0 bootstrap → M-L1 prototype first).