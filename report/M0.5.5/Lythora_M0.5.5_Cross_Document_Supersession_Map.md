# Lythora M0.5.5 — Cross-Document Supersession Map

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Clause-level map for M0.5.5. Historical M0.2–M0.5.4 reports are preserved unmodified. Where an M0.5.4/M0.5.3 clause and an M0.5.5 document differ on a mapped clause, **M0.5.5 governs**.

---

## 1. Clause-level supersession table

### Workstream A — IPv6 positive allocation eligibility

| # | Historical document / section | Existing wording | M0.5.5 replacement | Class | Affected tests | Open gate |
|---|---|---|---|---|---|---|
| A1 | M0.5.4 Positive IP policy §3 P2 (IPv6 rule) | "the address must lie within 2000::/3" | IPv6 eligibility report §3: positive membership in listed ALLOCATED allocation prefixes from the IANA IPv6 Global Unicast Address Assignments registry (2025-10-10); unlisted space inside the envelope denied | **Replace** | IPv6 report tests 1–4, 9–13, 18–19 | G-B1 (CI drift); generator gate G-C3 |
| A2 | M0.5.4 Positive IP policy §2 source table (IPv6 row) | IPv6 Address Space registry cited for `2000::/3` | IPv6 eligibility report §2: the **IPv6 Global Unicast Address Assignments** registry is the positive-set source (snapshot hash recorded); IPv6 Address Space + Special-Purpose registries retained as deny inputs | **Replace** (source hierarchy corrected) | test 16, 20 | — |
| A3 | M0.5.4 Positive IP policy §3 P3 | special-purpose denials applied to envelope-eligible addresses | Retained; now applied **after** positive-membership selection; registry snapshot identity recorded | **Retain + clarify** | tests 5–7 | — |
| A4 | RFC 3513 citation in M0.5.4 §2 | cited without obsolescence note | IPv6 eligibility report §2: RFC 3513 marked **historical/obsoleted by RFC 4291**; cited only for the envelope definition the IANA registry itself references; RFC 9812 consulted for registry semantics | **Clarify** | — | — |
| A5 | `2001::/23` handling (implicit in M0.5.4 envelope rule) | covered by `2000::/3` acceptance | IPv6 eligibility report §3.1.4: covering prefix **rejected**; only explicit listed sub-allocations eligible minus special-purpose subranges; unlisted portions denied | **Replace** | tests 3–4, 18 | — |

### Workstream B — clock evidence and media release

| # | Historical document / section | Existing wording | M0.5.5 replacement | Class | Affected tests | Open gate |
|---|---|---|---|---|---|---|
| B1 | M0.5.4 Renewal contract §9 (Windows) | "QueryPerformanceCounter behaviour across sleep is documented as not guaranteed to advance" | Suspend-clock report §2: QPC **includes** standby/hibernate/connected-standby time per Microsoft documentation (verbatim quote, retrieved 2026-12-24); claim **withdrawn** | **Replace** | clock tests 3–4 | G-C1a (undocumented power states) |
| B2 | M0.5.4 Renewal contract §9 (Windows recommendation) | "wall-clock-anchored monotonic hybrid" | Suspend-clock report §2.3: hybrid **withdrawn**; monotonic suspend-inclusive source required; wall-clock never primary | **Replace** | clock tests 1–2, 12 | G-C1 |
| B3 | M0.5.4 Renewal contract §9 (Linux) | CLOCK_MONOTONIC excludes suspend; CLOCK_BOOTTIME includes it | Suspend-clock report §3: **retained** unchanged; BOOTTIME-equivalent required on Ubuntu 24.04/Fedora | **Retain** | clock tests 5–6 | G-C1 |
| B4 | M0.5.4 Renewal contract §9 / Open gates G-C1 | "exact Rust API mapping … implementation gate" | Suspend-clock report §4: `Instant` monotonic **guarantee** vs platform-implementation suspend behaviour distinguished; std→CLOCK_MONOTONIC mapping on Linux bars Instant-alone use; G-C1 refined | **Clarify + retain gate** | clock test 7 | G-C1 |
| B5 | M0.5.4 Renewal contract §4 (OldReleased row) | release after "loadedmetadata … OR the rebind definitively failed" | Registration-release report §3.3/§7: **single commit point** = intent-aware continuity confirmation; `loadedmetadata` alone insufficient | **Replace** | release tests 1–4, 14 | G-A1 |
| B6 | M0.5.4 Renewal contract §6 steps 4/9 | loadedmetadata wait; release "only now" | Registration-release report §3.2: loadedmetadata is a readiness gate; commit requires intent-aware confirmation (playing/progress for playback intent; ready+paused for pause intent) | **Replace** | release tests 1–2 | G-A1 |
| B7 | M0.5.4 Renewal contract §4/§8 (no rollback model) | — | Registration-release report §4: Case 1 proactive rollback (eligibility check + rebind-to-old sequence; refused if old capability expires mid-attempt); §5: Case 2 expired-capability terminal path; registration-record vs authorization-state lifecycle separated | **Extend** | release tests 5–7 | — |

### Workstream C — IPv4 counts and generator status

| # | Historical document / section | Existing wording | M0.5.5 replacement | Class | Affected tests | Open gate |
|---|---|---|---|---|---|---|
| C1 | M0.5.4 Positive IP policy §2 (observations) | "226 lines carry ALLOCATED or LEGACY, 60 carry RESERVED" | IPv4 reconciliation report §3: **256 distinct /8 = 129 ALLOCATED + 92 LEGACY + 35 RESERVED**; 221 eligible; zero-padding and wrapped-line artefacts explained; snapshot SHA-256 recorded | **Replace** | count tests 1–2 | generator gate |
| C2 | M0.5.4 Positive IP policy §5 | generator/inputs "committed" | IPv4 reconciliation report §5: **withdrawn**; generator + snapshots are specified future artifacts (verified: M0.5.4 commit added only seven Markdown reports) | **Replace** | count tests 3–6 | G-C3, G-B1 |

### Workstream D — multicast source

| # | Historical document / section | Existing wording | M0.5.5 replacement | Class | Affected tests | Open gate |
|---|---|---|---|---|---|---|
| D1 | M0.5.4 IP Range and Broadcast Corrections §1.2 | multicast derived from Address Space registry RESERVED rows only | IPv4 reconciliation report §6: IANA IPv4 Multicast Address Space registry (Last Updated **2026-12-22**, snapshot hash recorded) added as a **direct** generator input; `224.0.0.0/4` denial now triple-supported | **Extend** | multicast tests 7–14 | generator gate |
| D2 | M0.5.4 multicast denial rows | denied (structural + explicit) | **Retained** unchanged; denial holds under authorized hostnames; mapped-IPv6 multicast forms denied | **Retain** | multicast tests 8–11 | — |

### Workstream E — directed-broadcast disposition

| # | Historical document / section | Existing wording | M0.5.5 replacement | Class | Affected tests | Open gate |
|---|---|---|---|---|---|---|
| E1 | M0.5.4 IP Range report §2.2; Positive IP policy §4/§8.3; Open Gates §8.3 | "accepted bounded residual risk" | Directed-broadcast report: status **UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL**; decision statement offered; implementation/release gate recorded | **Replace** (disposition only; technical content retained) | — | **Owner decision gate (new)** |
| E2 | M0.5.4 blanket `.255` removal | rule removed | **Retained** unchanged; no heuristic reintroduced | **Retain** | — | — |

## 2. Numerical and terminology consistency matrix

| Value/term | M0.5.5 documents | Consistent? |
|---|---|---|
| Idle 120 s / absolute 6 h / proactive 5 h 30 m / rebind timeout 15 s | Suspend-clock §5; release report header | Yes — unchanged from M0.5.4 |
| IPv4 partition 256 = 129 + 92 + 35; eligible 221 | IPv4 reconciliation §3; referenced in IPv6 report §4 table | Yes |
| IPv6 positive set: listed ALLOCATED prefixes; `2001::/23` excluded as covering prefix | IPv6 eligibility §3 | Single formulation everywhere |
| Policy version **v4** (supersedes v3) | IPv6 eligibility §4; IPv4 reconciliation (counts feed v4) | Yes — v4 stated as the corrected policy version |
| QPC suspend-inclusive; hybrid withdrawn | Suspend-clock §2 | Single formulation |
| Commit point = intent-aware continuity confirmation | Release report §3.3 | Single formulation; no document says loadedmetadata suffices |
| SequentialOnly bounds 64 MiB / 30 s / 2 / 1 | Release report §8 test 13; preserved list | Identical to M0.5.3 |
| "UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL" | Directed-broadcast report; referenced in final report | Single formulation; no "accepted" wording anywhere in M0.5.5 |
| Snapshot hashes (v4-AS `977F6E20…`, v6-GUA `D576AA17…`, v4-MC `64B62C2E…`) | IPv4 reconciliation §2/§6.1 | Recorded once, cited consistently |

## 3. IPv4/IPv6 source and policy-version mapping

| Policy input | Registry | Snapshot Last Updated | Role in v4 |
|---|---|---|---|
| IPv4 positive set | IANA IPv4 Address Space | 2025-10-10 | ALLOCATED/LEGACY /8 membership |
| IPv4 multicast extent | IANA IPv4 Multicast Address Space | 2026-12-22 | Direct input; `224.0.0.0/4` deny row authority |
| IPv4 denies | IANA IPv4 Special-Purpose | 2026-12-08 | Deny overrides |
| IPv6 positive set | IANA IPv6 Global Unicast Address Assignments | 2025-10-10 | Listed ALLOCATED prefixes; partial-allocation handling |
| IPv6 denies | IANA IPv6 Special-Purpose + transition list | 2025-10-09 | Deny overrides |

## 4. Explicit confirmations

- **M0.5.3 SequentialOnly recovery contract: accepted and unchanged.** All bounds, operations, restart/cancel semantics, and the no-loophole rule are retained verbatim (release report §8 test 13; preserved-decisions list below).
- **Preserved M0.5.4 decisions (not reopened):** idle 120 s; absolute 6 h; proactive 5 h 30 m; re-register-first; accepted-only refresh; no heartbeat; no Origin authorization; bearer model; new streamId on local renewal; same streamId on upstream refresh; generation guards; per-class handling; suspend counts toward bounds; wall-clock immutability; IPv4 positive eligibility concept; special-purpose denials; multicast/limited-broadcast denials; `.255` removal; transition-form denials; three-check model; all DNS/redirect/pooling safeguards; typed errors/redaction.
- **Historical reports M0.2–M0.5.4:** unmodified; no clause edited in place.