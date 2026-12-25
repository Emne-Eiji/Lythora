# Lythora M0.5.8 — Cross-Document Supersession Map

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Clause-level map for M0.5.8. Historical M0.2–M0.5.7 reports are preserved unmodified. Where an M0.5.7 clause and an M0.5.8 document differ on a mapped clause, **M0.5.8 governs for the mapped wording**.

---

## 1. Clause-level supersession table

| # | Historical document / section | Existing wording | M0.5.8 replacement | Class | Affected tests | Remaining gate |
|---|---|---|---|---|---|---|
| A1 | M0.5.7 parent-deny report §3.1 | "IANA's own semantics leave room for more-specific **IETF allocations** (the TEREDO … rows …) to occupy sub-ranges with their own, differently-valued designations." | M0.5.8 parent-deny report §2: "IANA's registry semantics leave room for more-specific allocations to carry their own designations. The more-specific entries listed in the registry illustrate this distinction; the footnote itself does not restrict the exception to allocations described as IETF allocations." | **Replace** (wording precision) | None — P1–P8 carried unchanged; P8's traceability assertion references the corrected interpretation | None (documentation complete) |
| A2 | M0.5.7 parent-deny report §3 (rest: §3.2 rule, §3.3 application, §3.4 no-allow-path, §3.5 stricter-choice) | Blanket-deny rule; parent-row application; footnote-not-policy-input; stricter-than-IANA stance | **Retained unchanged**; M0.5.8 §4 restates them consistently with the corrected §3.1 wording | **Retain** | — | — |
| A3 | M0.5.7 parent-deny report §2 (source metadata), §4 (analysis), §5 (result), §6 (tests P1–P8), §7 (policy v4) | Snapshot identity; 2001::/23 conclusions; test suite; version decision | **Retained unchanged**; restated in M0.5.8 §3, §5, §6, §7 | **Retain** | — | — |
| A4 | M0.5.7 Decision Record D1/D2 | Footnote interpretation evidence; policy-version reasoning | **Retained**; M0.5.8 Decision Record D1 supersedes only the §3.1 wording characterization within D1's scope | **Retain + clarify** | — | — |
| A5 | M0.5.7 Rust Instant report (all sections) | Version traceability; API-guarantee preservation | **Carried forward unchanged** into the M0.5.8 set with an explicit carried-forward header; no technical revision | **Carry forward (unchanged)** | 12 clock tests retained | G-R1′, G-C1, G-C1a |
| A6 | M0.5.7 Open Gates / Acceptance reports | Gate inventory; acceptance content | **Retained**; M0.5.8 Open Gates and Acceptance reports carry the same gate inventory forward with the one wording correction noted | **Retain + restate** | — | — |

## 2. Explicit preservation statements

1. **M0.5.7 remains preserved as historical evidence.** Its files are not modified, deleted, renamed, or retroactively rewritten.
2. **M0.5.8 is the current wording for the corrected footnote interpretation** (parent-deny report §2).
3. **No M0.5.7 technical conclusion is reversed.** The eligibility outcome, deny rules, CIDR arithmetic, disjointness findings, and all test conclusions stand.
4. **No policy semantics or eligibility result changes.** Policy version remains v4.
5. **M0.5.5 and M0.5.6 remain preserved and are not rewritten.**
6. No unrelated material touched: Rust Instant traceability (carried forward unchanged), Windows QPC / Linux CLOCK_BOOTTIME, SSRF policy, FFmpeg, yt-dlp, media playback, Linux MSE, implementation/test code.

## 3. Numeric and terminology consistency matrix

| Value/term | M0.5.8 documents | Consistent? |
|---|---|---|
| Footnote quote: "Unless allowed by a more specific allocation." | Parent-deny report §3; Decision Record D1; Acceptance Report | Verbatim everywhere |
| Corrected interpretation phrase ("more-specific allocations to carry their own designations"; "does not restrict the exception to … IETF allocations") | Parent-deny report §2; Decision Record D1; supersession row A1 | Single formulation |
| Snapshot metadata: 7,299 bytes; SHA-256 `2071E0B9…`; Last Updated 2025-10-09; retrieved 2026-12-25 (re-verified identical) | Parent-deny report §3.1; Decision Record D1 | Identical to M0.5.7 |
| Parent range 0x0000–0x01ff; eleven disjoint neighbours; zero contained rows; entire range denied | Parent-deny report §5 | Identical to M0.5.6/M0.5.7 |
| Policy version v4 | Parent-deny report §7; Decision Record; Acceptance | Unchanged |
| Directed-broadcast risk: UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL | Decision Record §2; Open Gates | Unchanged from M0.5.5 |
| Rust: std 1.101.0 (4fe83d837 2026-12-22); item annotation 1.8.0 | Carried-forward Rust report | Unchanged |

## 4. Confirmation that no unrelated policy decision is reopened

IPv4 rules and counts; multicast `224.0.0.0/4`; `.255` removal; three-check SSRF model; DNS/connection safeguards; capability lifecycle and renewal; media release/rollback; SequentialOnly recovery (M0.5.3, accepted and unchanged); platform clock decisions: **all untouched by M0.5.8.** The sole superseded clause is the M0.5.7 §3.1 wording.