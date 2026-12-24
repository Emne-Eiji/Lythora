# Lythora M0.5.5 — Decision, Traceability, Open Gates, and Acceptance Report

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Consolidates M0.5.5 decisions, evidence, gates, and acceptance status. **This report is a draft for owner review, not an owner-approved decision.** Documentation-only.

Classification key: **[OWNER]** owner-approved · **[TECH]** technical decision under existing constraints · **[DEFAULT]** engineering default · **[GATE]** runtime/implementation gate · **[PENDING-OWNER]** decision awaiting owner · **[DEFERRED]** deferred.

---

## 1. New technical decisions and evidence

### D1 — IPv6 positive eligibility from listed allocations [TECH]

The M0.5.4 `2000::/3` envelope rule is replaced by positive membership in the listed ALLOCATED prefixes of the IANA IPv6 Global Unicast Address Assignments registry (snapshot 2025-10-10, SHA-256 `D576AA17…`). The registry's own note ("All address space in this block not listed in the table below is reserved by IANA for future allocation") is the evidence that the envelope rule failed closed only partially. Partially allocated prefixes (`2001::/23`) are handled conservatively: covering prefix rejected; only explicit listed sub-allocations eligible minus special-purpose subranges; unlisted portions denied. Superseded alternative: envelope acceptance (M0.5.4 v3) — rejected as allow-by-omission inside the envelope. Governing document: IPv6 Allocation Eligibility Correction.

### D2 — Windows QPC evidence corrected; hybrid withdrawn [TECH]

Microsoft's documentation (retrieved 2026-12-24, verbatim quote recorded) states QPC "returns the total number of ticks … including the time when the machine was in a sleep state such as standby, hibernate, or connected standby", and that QPC is independent of system time and monotonic. The M0.5.4 claim that QPC is not guaranteed to advance during sleep is **withdrawn**; the wall-clock-anchored hybrid recommendation is **withdrawn** as unjustified. Requirement retained: monotonic, suspend-inclusive elapsed source; wall clock never primary. Superseded alternative: hybrid clock — rejected (adds synchronisation surface, no security benefit). Governing document: Suspend Clock Evidence and Contract Correction.

### D3 — Linux CLOCK_BOOTTIME-equivalent requirement [TECH]

Retained from M0.5.4 with the man-page distinction restated: CLOCK_MONOTONIC excludes suspend, CLOCK_BOOTTIME includes it. `std::time::Instant`'s **guarantee** is monotonicity only; its Linux mapping to CLOCK_MONOTONIC (implementation detail, not contract) bars Instant-alone use on Linux. Platform API mapping is gate G-C1. Governing document: Suspend Clock Correction §3–§4.

### D4 — Single authoritative commit point for registration release [TECH]

The M0.5.4 inconsistency ("loadedmetadata OR failure" vs "continuity confirmation") is resolved: the replacement becomes active and the old registration release-eligible exactly at **intent-aware continuity confirmation** — `playing`/progress at restored position for playback intent; ready + restored + still-paused for pause intent (no `playing` event required). Case 1 proactive rollback (old capability still valid: eligibility check + rebind-to-old; refused if old expires mid-attempt); Case 2 expired-capability terminal path (no old-URL fallback; registration-record cleanup never implies capability validity). Superseded alternative: loadedmetadata-as-commit — rejected (could orphan a stream whose restoration later failed). Governing document: Media Registration Release and Rollback Semantics.

### D5 — IPv4 /8 counts recomputed [TECH]

From the re-fetched snapshot (2025-10-10, SHA-256 `977F6E20…`): **256 distinct /8 = 129 ALLOCATED + 92 LEGACY + 35 RESERVED; 221 eligible; 0 unknown**. The M0.5.4 figures (226/60 = 286) were grep artefacts (zero-padded DISA rows `022/8` etc. missed or miscounted; wrapped RDAP lines and footnotes over-counted). The assignment's expected partition (256 / 221 / 35) is independently confirmed by parse, not forced. Generator assertions specified; generator does not exist yet. Governing document: IPv4 Registry Count and Multicast Source Reconciliation.

### D6 — Multicast registry as direct source [TECH]

IANA IPv4 Multicast Address Space registry (Last Updated **2026-12-22**, snapshot SHA-256 `64B62C2E…`, 583 assignment rows; range 224.0.0.0–239.255.255.255 per its Note) added as a direct generator input. `224.0.0.0/4` denial retained and now triple-supported (structural exclusion + explicit deny row + authoritative registry extent); source disagreement fails the build. Governing document: IPv4 reconciliation §6.

### D7 — Generator/snapshot "committed" wording withdrawn [TECH]

Verified: the M0.5.4 commit added exactly seven Markdown reports; no generator or snapshot artifact exists in the repository. M0.5.5 wording describes them as **specified future artifacts** (implementation gates). No artifacts created in this milestone. Governing document: IPv4 reconciliation §5.

### D8 — Directed-broadcast risk disposition corrected [PENDING-OWNER]

M0.5.4's "accepted bounded residual risk" wording is unauthorized. Status corrected to **UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL**. Technical limitation, retained controls, residual risk, and the decision statement are recorded; no decision inferred. An implementation/release gate remains blocked on this disposition. Governing document: Directed Broadcast Risk Pending Owner Decision.

## 2. Owner decisions

**One new pending decision (D8):** disposition of the directed-broadcast residual risk (accept the bounded residual risk, or reject and require a stricter destination model). Until decided: risk unaccepted; dependent implementation work gated.

**Deferred set unchanged:** code-signing certificate budget (first Windows release); Apple developer account (macOS milestone); store packaging (indefinite); `LICENSE` copyright-holder string (clean-room completion); encoder-licensing decision (conditional on M-L1 gate failure).

**No other owner decision arose from M0.5.5.**

## 3. Open gates (all remain open; none closed by this milestone)

**Runtime:** G-A1 (webview rebind/event ordering, WebView2 + WebKitGTK); G-A2 (webview 404 retry behaviour); G-A3 (renewal test battery 1–26); G-C1a (Windows power states outside the documented standby/hibernate/connected-standby set).

**Clock/platform:** G-C1 (Windows suspend-inclusive source verification; Linux CLOCK_BOOTTIME-equivalent mapping; Instant-alone barred on Linux).

**Implementation:** G-C3 (policy generator + committed snapshots — specified, not present); G-C2 (renewal scheduler/generation guards); G-C4 (dependency ledger: libvpx, libopus, OpenH264); G-C5 (provider policy from recorded resolver outputs); CI drift gate G-B1 (four/six registry snapshots diffed at build time).

**Owner:** directed-broadcast risk disposition (D8); deferred cost decisions above.

## 4. Test-specification inventory (none executed; none marked passed)

| Document | Specifications |
|---|---|
| IPv6 Allocation Eligibility Correction §6 | 20 groups |
| Suspend Clock Correction §6 | 12 tests |
| Registration Release and Rollback §8 | 14 tests |
| IPv4 Count and Multicast Reconciliation §7 | 14 tests |
| **Total** | **60 test specifications — all unexecuted** |

## 5. Cross-document consistency result

Passed: supersession map covers every replaced clause (A1–A5, B1–B7, C1–C2, D1–D2, E1–E2) with replace/retain/clarify classes; numerical values (120 s, 6 h, 5 h 30 m, 15 s, 256/129/92/35/221, policy v4, snapshot hashes) and terminology consistent across all seven documents; "UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL" used uniformly; no document states `loadedmetadata` suffices for release; SequentialOnly bounds identical to M0.5.3 everywhere cited.

## 6. Acceptance status and limitations

**M0.5.5 documentation is complete for owner acceptance review**, subject to: all runtime/implementation/CI gates remaining open (§3); the directed-broadcast owner decision pending (§2); no test executed (§4); no runtime, implementation, or security-effectiveness claim made anywhere in the set.

## 7. Scope compliance

- **No application implementation performed;** documentation only.
- **No tests, builds, benchmarks, prototypes, clock probes, or runtime experiments run.**
- **No source/configuration/dependency/toolchain changes;** no generator or snapshot artifacts created.
- **No historical report modified;** M0.5.3 SequentialOnly contract unchanged.
- **No app branch, M0 bootstrap, tags, releases, PRs, or external contact.**
- Clean-room boundary observed: only Lythora documentation, prior decisions, and authoritative public sources used; no Glint source inspected.

## 8. Publication and hash-verification results

Completed at publication; see the completion handoff for the commit SHA, parent SHA (`a40589db417e6cd695ad4863b07eb9e698b43dc6` expected as parent), and 7/7 SHA-256 verification results.

**M0.5.5 complete. Stopped per assignment; awaiting owner review. No implementation authorized.**