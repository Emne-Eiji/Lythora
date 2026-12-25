# Lythora M0.5.6 — Cross-Document Supersession Map

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Clause-level map for M0.5.6. Historical M0.2–M0.5.5 reports are preserved unmodified. Where an M0.5.5 clause and an M0.5.6 document differ on a mapped clause, **M0.5.6 governs**.

---

## 1. Clause-level supersession table

### Workstream A — IPv6 prefix containment

| # | Historical document / section | Existing wording | M0.5.6 replacement | Class | Affected tests | Remaining gate |
|---|---|---|---|---|---|---|
| A1 | M0.5.5 IPv6 report §3.1 item 4 | The RIR /22–/23 rows `2001:200::/23` … `2001:1c00::/22` described as allocations **inside** `2001::/23`, with eligibility established "only by its own explicit rows … minus every special-purpose subrange deny row" | IPv6 containment report §3.2–§3.5: **all eleven cited prefixes are DISJOINT from `2001::/23`** (numeric CIDR arithmetic; parent covers 2nd hextets 0x0000–0x01ff; `2001:200::/23` begins at 0x0200). No registry row is genuinely contained in the parent. The eleven are separate listed ALLOCATED rows assessed by the ordinary positive-membership rule (§3.6) | **Replace** | New tests 7–10, 15 (containment + independent assessment); M0.5.5 tests 3–4 re-scoped | Generator gate (containment-based rule) |
| A2 | M0.5.5 IPv6 report §3.1 step 4 / §5 assertion 3 | "eligible contribution is exactly the intersection of its explicitly listed sub-allocations with the complement of all deny rows" | Containment report §4: partial-allocation parents never admitted wholesale; candidates require **proven numeric containment**; disjoint/adjacent prefixes never treated as children; ambiguous notes fail closed and fail the build; for the current snapshot the result is **entire `2001::/23` denied** (no contained positive rows; inside is special-purpose or unlisted) | **Replace** | New tests 1–6, 16–17 | Generator gate G-C3 |
| A3 | M0.5.5 IPv6 report §6 test 6 | Mapped-form test vector `::ffff:2400::1` | Containment report §5–§6: vector **malformed** (double `::`); replaced by `::ffff:8.8.8.8` (valid syntax; parses first; denied for the mapped-form rule); malformed inputs tested separately (new test 14); duplication with test 20 resolved | **Replace** | New tests 11–14 | — |
| A4 | M0.5.5 IPv6 report §2 (source identity) | Snapshot SHA `D576AA17…`, Last Updated 2025-10-10, retrieved 2026-12-24 | Containment report §2: **re-fetched 2026-12-25, byte-identical** (same SHA-256, same size 11,862); no drift; no snapshot mixing | **Retain + re-verified** | — | CI drift gate G-B1 |
| A5 | M0.5.5 IPv6 report §3.1/§3.2 (deny overrides, transition forms, three-check model) | Special-purpose denials; transition denials; checks A/B independent | **Retained unchanged**; the containment correction does not touch any deny rule | **Retain** | — | — |
| A6 | M0.5.4 IPv6 envelope rule (historical) | `2000::/3` acceptance | Already superseded by M0.5.5 positive-membership rule; M0.5.6 corrects only the containment reasoning inside that rule | **Retain (M0.5.5 rule) + clarify (M0.5.6 containment)** | — | — |

### Workstream B — Rust Instant guarantee wording

| # | Historical document / section | Existing wording | M0.5.6 replacement | Class | Affected tests | Remaining gate |
|---|---|---|---|---|---|---|
| B1 | M0.5.5 clock report §4 "Public API guarantee" | "the API contract guarantees monotonicity and immunity to system-clock changes" | Rust correction report §2–§3 Level 1: verbatim documentation quotations; guarantee is monotonic non-decreasing ordering **barring platform bugs**; **not steady** (time dilation allowed); suspend accounting **explicitly unspecified** and version/platform-variable; no wall-clock-immunity statement in the API contract | **Replace** | Clock tests 1–2, 7, 10–12 | G-C1 |
| B2 | M0.5.5 clock report §4 "Implementation detail" | std mappings stated without guarantee/implementation separation | Rust correction report §3 Level 2: mappings reclassified as **implementation observations only**, per the documentation's own "varies across platforms and Rust versions" warning | **Clarify** | Clock test 7 | G-C1 |
| B3 | M0.5.5 clock report §4 "Contract consequence" | "may not assume Instant alone satisfies the suspend-inclusive requirement" | Rust correction report §3 Level 3: retained and strengthened — grounded in the explicit "not specified whether system suspends count" wording; **Linux Instant-alone explicitly non-compliant** | **Retain + strengthen** | Clock tests 5–6, 9 | G-C1 |
| B4 | M0.5.5 clock report §2 (Windows QPC) | QPC suspend-inclusive (standby/hibernate/connected standby); system-time independent; monotonic; hybrid withdrawn | **Retained unchanged** (accepted M0.5.5 decision) | **Retain** | Clock tests 3–4, 8 | G-C1a |
| B5 | M0.5.5 clock report §3 (Linux clocks) | CLOCK_MONOTONIC excludes suspend; CLOCK_BOOTTIME includes it; BOOTTIME-equivalent required | **Retained unchanged** (accepted) | **Retain** | Clock tests 5–6, 9 | G-C1 |
| B6 | M0.5.5 clock report §6 (12 clock tests) | Test suite | Rust correction report §5: all 12 retained; test 7 re-worded to assert the security clock is not Instant-alone where the mapping is suspend-exclusive/unspecified | **Retain + clarify (test 7)** | — | — |

## 2. Numeric and terminology consistency matrix

| Value/term | M0.5.6 documents | Consistent? |
|---|---|---|
| `2001::/23` range: `2001::` – `2001:1ff:ffff:ffff:ffff:ffff:ffff:ffff`; 2nd hextets 0x0000–0x01ff | Containment report §3.1, §3.5, tests 1–2, 10 | Yes — single formulation |
| Eleven cited prefixes: DISJOINT | Containment report §3.2 table, §3.6, tests 7–9 | Yes |
| Genuinely contained rows inside parent: **none** | Containment report §3.3, §3.5, test 3 | Yes |
| Final `2001::/23` treatment: **entirely denied** | Containment report §3.5, §4 rule 7 | Yes |
| Snapshot identity: SHA `D576AA17…`, 11,862 bytes, Last Updated 2025-10-10, retrieved 2026-12-24 **and** 2026-12-25 (identical) | Containment report §2 | Yes |
| Mapped test vectors: `::ffff:8.8.8.8` (valid, denied for form), `::ffff:127.0.0.1`, `::ffff:224.0.0.1`; malformed `::ffff:2400::1` tested separately | Containment report §5–§6 tests 11–14 | Yes; no duplication |
| Rust guarantee wording: "monotonically nondecreasing … barring platform bugs"; "not guaranteed to be steady"; suspend "not specified … varies across platforms and Rust versions" | Rust report §2 verbatim, §3 | Yes — quotations verbatim from the fetched page |
| Windows QPC / Linux BOOTTIME decisions | Rust report §4; supersession rows B4–B5 | Unchanged |
| Policy version: v4 (M0.5.5) remains the current policy version; M0.5.6 corrects the **construction rule and tests**, not the version identity | Containment report §4 | Yes — no version bump (no eligibility-set change: the parent was already denied under both old and new reasoning; the correction is justification + generator rule + tests) |

## 3. Explicit confirmations

1. **No unrelated policy decision is reopened.** IPv4 rules, counts, multicast, `.255` removal, three-check model, DNS/connection safeguards, media lifecycle, renewal bounds, and recovery semantics are untouched.
2. **Directed-broadcast residual risk remains UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL** (M0.5.5 disposition retained verbatim; no M0.5.6 clause touches it).
3. **M0.5.3 SequentialOnly recovery remains accepted and unchanged** (64 MiB / 30 s / 2 attempts / 1 concurrent; restart/cancel semantics; no renewal loophole).
4. **Historical reports M0.2–M0.5.5 unmodified**; M0.5.6 supersedes only the clauses mapped in §1.
5. **Windows QPC evidence and the wall-clock-hybrid withdrawal are retained**; **Linux CLOCK_BOOTTIME-equivalent requirement is retained**; **Rust Instant is not rejected as an API** — only its guarantee wording is corrected.
6. All M0.5.6 test specifications are **unexecuted specifications**; no test is marked passed; no runtime, implementation, or security-effectiveness claim is made.