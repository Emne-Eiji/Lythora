# Lythora M0.5.8 — Decision and Traceability Record

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Consolidates the M0.5.8 correction with evidence and rationale. **This report is a draft for owner review, not an owner-approved decision.** Documentation-only; precision correction, not a policy change.

Classification key: **[OWNER]** owner-approved · **[TECH]** technical correction under existing constraints · **[DEFAULT]** engineering default · **[GATE]** implementation/runtime gate · **[PENDING-OWNER]** awaiting owner · **[DEFERRED]** deferred.

---

## 1. The correction

### D1 — Footnote [1] interpretation wording corrected [TECH]

**Defect:** M0.5.7 §3.1 characterized the IANA footnote's exception as applying to "more-specific **IETF allocations**". The footnote itself says only "Unless allowed by a more specific allocation." — a **generic** phrase with no IETF restriction. M0.5.7's wording imported a restriction the source does not contain.

**Correction (M0.5.8 parent-deny report §2):** "IANA's registry semantics leave room for more-specific allocations to carry their own designations. The more-specific entries listed in the registry illustrate this distinction; the footnote itself does not restrict the exception to allocations described as IETF allocations." All three required points preserved: (1) the footnote uses the generic phrase "more specific allocation"; (2) more-specific registry entries illustrate how more-specific allocations may have their own designations; (3) the footnote does not limit the exception to IETF allocations.

**Evidence:** direct source re-verification on 2026-12-25 — the IANA IPv6 Special-Purpose Address Registry TXT snapshot re-fetched and confirmed **byte-identical** to the M0.5.7 snapshot: 7,299 bytes, SHA-256 `2071E0B9489233B3B93BF89C58505EFD3838374CA937784E89BF93A2CA0C37B8`, Last Updated 2025-10-09; footnote line and the `2001::/23` parent row re-verified verbatim. No factual discrepancy; source metadata preserved exactly.

**What did NOT change:** policy version v4; the blanket-deny rule (verbatim); deny precedence; the `2001::/23` eligibility outcome (entire range denied); the parent row's identity (IETF Protocol Assignments, RFC 2928 — the row's *name* is an IANA designation and is unaffected); the eleven disjoint neighbours; the CIDR arithmetic; the narrower entries as additional (not substitute) denies; the footnote-as-metadata-not-policy-input reasoning; all Rust/Windows/Linux/SSRF/media material.

**Alternatives considered and rejected:** (a) leaving M0.5.7's wording because the practical conclusion was unaffected — rejected: a documentation corpus must not contain a restriction its cited source does not state; (b) strengthening the interpretation in the other direction (e.g. claiming the footnote permits any more-specific allocation to override) — rejected: it would contradict the retained Lythora deny-precedence rule and invent semantics the footnote does not grant.

**Superseded clause:** M0.5.7 parent-deny report §3.1 (wording only). No other M0.5.7 clause is superseded; §3.2–§4 and §5–§7 of M0.5.7 stand, and M0.5.8's parent-deny report restates them consistently.

### D2 — Rust Instant report carried forward unchanged [TECH]

M0.5.8 includes the M0.5.7 Rust Instant Documentation Version Traceability report for milestone completeness, explicitly marked as carried forward with unchanged technical content. No Rust-related conclusion is rewritten or reinterpreted; only the milestone header/reference framing differs. Rationale: the assignment requires a six-document set and the Rust report is part of the M0.5.7 traceability chain this milestone preserves.

## 2. Owner decisions

**None new; none inferred.** The directed-broadcast residual risk remains **UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL** (M0.5.5 disposition, untouched). Deferred set unchanged: code-signing certificate budget, Apple developer account, store packaging, `LICENSE` copyright-holder string, conditional encoder-licensing decision. The footnote wording correction creates no owner decision: it documents the already-specified policy accurately.

## 3. Traceability summary

| Correction | Evidence | Governing M0.5.8 document | Superseded clause |
|---|---|---|---|
| D1 footnote wording | IANA snapshot re-fetched 2026-12-25, byte-identical; footnote quoted verbatim | M0.5.8 parent-deny report §2–§4 | M0.5.7 parent-deny report §3.1 |
| D2 Rust carry-forward | M0.5.7 Rust report content markers verified intact (13/13) | M0.5.8 Rust carry-forward report | None (carried, not superseded) |

## 4. What this record does not claim

No implementation. No tests run. No runtime verification. No security-effectiveness proof. No legal conclusion. No owner approval inferred. Wording standard retained: "independently implemented replacement with documented provenance controls."