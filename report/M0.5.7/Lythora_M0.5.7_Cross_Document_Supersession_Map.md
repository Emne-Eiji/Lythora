# Lythora M0.5.7 — Cross-Document Supersession Map

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Clause-level map for M0.5.7. Historical M0.2–M0.5.6 reports are preserved unmodified. Where an M0.5.6 clause and an M0.5.7 document differ on a mapped clause, **M0.5.7 governs**.

---

## 1. Clause-level supersession table

### Workstream A — Special-purpose parent deny

| # | Historical document / section | Existing wording | M0.5.7 replacement | Class | Affected tests | Remaining gate |
|---|---|---|---|---|---|---|
| A1 | M0.5.6 IPv6 report §3.4 | Enumeration of more-specific special-purpose entries inside `2001::/23` (Teredo `2001::/32`, anycasts, benchmarking, AMT, AS112-v6, ORCHID, ORCHIDv2, DETs) — **omitting the parent-level registry row** | Parent deny report §2–§4: the omitted row `2001::/23 — IETF Protocol Assignments — RFC 2928` (all booleans False, footnote [1]) is added as the **primary** deny covering the whole prefix; the narrower entries are retained as **additional** entries, not substitutes | **Replace (completeness) / Retain (narrower entries)** | New P1–P8 (§6 of parent deny report); M0.5.6 tests 2, 4 re-scoped as parent-deny cases | None (documentation complete); generator gate G-V1 unchanged |
| A2 | M0.5.6 IPv6 report §3.5 (final eligibility conclusion) | "the entire `2001::/23` range is denied" (via positive-allocation + narrower-deny + unlisted-space analysis) | Parent deny report §4–§5: conclusion **unchanged**; now justified primarily by the parent special-purpose row, with the M0.5.6 analysis as the supporting layer | **Retain + clarify** | — | — |
| A3 | M0.5.6 IPv6 report §3.1–§3.3 (CIDR arithmetic; disjointness; no contained rows) | Parent covers 2nd hextets 0x0000–0x01ff; eleven cited prefixes disjoint; no genuinely contained rows | **Retained unchanged** — M0.5.7 does not reopen the CIDR arithmetic | **Retain** | M0.5.6 tests 1–3, 7–10 retained | — |
| A4 | M0.5.5 IPv6 report (blanket-deny rule) | "Every row of the IPv6 Special-Purpose Address Registry is a deny override, regardless of its column values. Deny overrides take precedence over positive allocation membership." | **Retained verbatim** — not weakened, reinterpreted, or replaced; M0.5.7 documents its application to the parent row and explains why footnote [1] creates no allow path | **Retain + document application** | P5 (deny-precedence regression spec) | — |
| A5 | Footnote [1] handling (absent from M0.5.6) | — | Parent deny report §2.2, §3: footnote quoted verbatim ("Unless allowed by a more specific allocation."); IANA semantics vs Lythora blanket-deny distinction documented; no silent allow exception | **New (correction)** | P8 (traceability assertion) | — |

### Workstream B — Rust documentation version traceability

| # | Historical document / section | Existing wording | M0.5.7 replacement | Class | Affected tests | Remaining gate |
|---|---|---|---|---|---|---|
| B1 | M0.5.6 Rust report §8 item 1 | "The documentation page exposed no explicit version banner in the fetched HTML" | Version traceability report §2: the page **does** expose `std 1.101.0 (4fe83d837 2026-12-22)`; recorded with retrieval date 2026-12-25 kept distinct from source build date 2026-12-22 | **Replace** | V1 (traceability discipline spec) | G-R1′ (toolchain comparison at pinning time) |
| B2 | M0.5.6 Open Gates G-R1 | version-banner uncertainty open | Version traceability report §6: **corrected and partially closed** — metadata observable and recorded; forward requirement retained as G-R1′ (compare wording/behaviour against the actually pinned toolchain when selected) | **Replace** | — | G-R1′ |
| B3 | Item annotation `1.8.0 · Source` (not distinguished in M0.5.6) | — | Version traceability report §3: recorded as the **item stability annotation**, explicitly not the documentation version; conflation barred | **New (correction)** | — | — |
| B4 | M0.5.6 Rust report §2 (API quotations), §3 (three levels), §4 (retained decisions) | Guarantee wording; Windows QPC; Linux BOOTTIME | **Retained unchanged** — the traceability correction does not touch any guarantee wording or platform decision | **Retain** | 12 clock tests retained as written | G-C1, G-C1a |

## 2. Numeric and terminology consistency matrix

| Value/term | M0.5.7 documents | Consistent? |
|---|---|---|
| Parent range: 2nd hextets 0x0000–0x01ff; `2001::` – `2001:1ff:ffff:ffff:ffff:ffff:ffff:ffff` | Parent deny report §4.1 | Identical to M0.5.6 §3.1 |
| Eleven disjoint neighbours; zero genuinely contained rows | Parent deny report §4.1 | Identical to M0.5.6 §3.2–§3.3 |
| Special-purpose snapshot identity: SHA-256 `2071E0B9489233B3B93BF89C58505EFD3838374CA937784E89BF93A2CA0C37B8`, 7,299 bytes, Last Updated 2025-10-09, retrieved 2026-12-25 | Parent deny report §2 | Recorded once; unchanged from M0.5.5/M0.5.6 context |
| Footnote [1] text: "Unless allowed by a more specific allocation." | Parent deny report §2.2, §3 | Verbatim, quoted |
| Rust docs version: `std 1.101.0 (4fe83d837 2026-12-22)`; retrieval 2026-12-25; item annotation `1.8.0 · Source` | Version traceability report §2–§3 | Single formulation; retrieval date ≠ source build date |
| Policy version: **v4** (no bump) | Parent deny report §7 | Stated with rationale (outcome unchanged; explanation/test-only correction) |
| Directed-broadcast risk: UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL | Preserved (not touched) | Unchanged from M0.5.5 |
| SequentialOnly bounds: 64 MiB / 30 s / 2 / 1 | Preserved (not touched) | Unchanged from M0.5.3 |

## 3. Explicit confirmations

1. **No unrelated policy decision is reopened.** IPv4 counts, multicast `224.0.0.0/4`, `.255` removal, three-check SSRF model, DNS/connection safeguards, capability lifecycle and renewal semantics, media release/rollback semantics: all untouched.
2. **Directed-broadcast residual risk remains UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL.**
3. **M0.5.3 SequentialOnly recovery remains accepted and unchanged.**
4. **Windows QPC and Linux BOOTTIME requirements unchanged;** platform gates G-C1/G-C1a open.
5. **No owner decision is created, inferred, or silently changed.** The blanket-deny rule application is documented as already-specified policy; the version-metadata correction is traceability only.
6. **Historical reports M0.2–M0.5.6 unmodified;** M0.5.7 supersedes only the clauses mapped in §1.
7. All M0.5.7 test/verification specifications (P1–P8, V1–V2) are **unexecuted specifications**; no test is marked passed; no runtime, implementation, or security-effectiveness claim is made.