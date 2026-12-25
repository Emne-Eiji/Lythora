# Lythora M0.5.7 — Decision and Traceability Record

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Consolidates M0.5.7 corrections with evidence and rationale. **This report is a draft for owner review, not an owner-approved decision.** Documentation-only.

Classification key: **[OWNER]** owner-approved · **[TECH]** technical correction under existing constraints · **[DEFAULT]** engineering default · **[GATE]** implementation/runtime gate · **[PENDING-OWNER]** awaiting owner · **[DEFERRED]** deferred.

---

## 1. Corrections and decisions

### D1 — Special-purpose parent row added to the `2001::/23` analysis [TECH]

**Correction:** M0.5.6 §3.4 omitted the IANA IPv6 Special-Purpose Address Registry's **parent-level row** `2001::/23 — IETF Protocol Assignments — RFC 2928` (Source/Destination/Forwardable/Globally Reachable/Reserved-by-Protocol all False, footnote [1] on four booleans). M0.5.7 adds it as the primary deny covering the entire prefix; the narrower special-purpose entries from M0.5.6 are retained as additional entries, not substitutes.

**Evidence:** registry re-fetched 2026-12-25 — TXT, 7,299 bytes, SHA-256 `2071E0B9489233B3B93BF89C58505EFD3838374CA937784E89BF93A2CA0C37B8`, Last Updated **2025-10-09** (unchanged from the M0.5.5/M0.5.6 context). Row fields verified one-by-one against the fetched line.

**Outcome unchanged:** the entire `2001::/23` range was already denied under M0.5.6's analysis; M0.5.7 makes the denial more direct (one row, whole range) and completes the citation. The M0.5.6 CIDR arithmetic, the eleven disjoint neighbours, and the zero-contained-rows finding are untouched.

**Alternatives considered and rejected:** (a) treating footnote [1] as creating an allow exception — rejected: it is IANA registry metadata, not a policy input; the Lythora blanket-deny rule gives deny rows total precedence, and no mechanism in the classifier turns a footnote into an allow; (b) claiming IANA declared the range universally unusable — rejected: the footnote preserves registry-internal nuance; Lythora's rule is deliberately stricter than IANA's semantics, and the distinction is documented rather than blurred; (c) creating a new owner decision about the footnote — rejected: the blanket-deny rule is already-specified policy; M0.5.7 documents its application, it does not reconsider it.

**Superseded clause:** M0.5.6 IPv6 report §3.4 (completeness); §3.5 clarified (justification layered).

### D2 — Footnote [1] interpretation documented [TECH]

**Correction:** footnote [1] ("Unless allowed by a more specific allocation.") is quoted verbatim and its interaction with the Lythora policy is documented in three parts: (1) what IANA's row and footnote say (designation applies unless a more specific allocation allows otherwise — registry-internal interaction semantics, not an allow-list); (2) what the Lythora rule says (every special-purpose row denies regardless of column values; deny overrides take precedence over positive allocation membership — retained verbatim from M0.5.5); (3) why the footnote creates no allow path in Lythora's classifier (precedence clause; deny precedence is total; fail-closed construction admits only on positive membership **and** absence from every deny row).

**No policy semantic change.** The stricter-than-IANA stance is recorded as a Lythora policy choice, not a claim about IANA's intent.

### D3 — Test specifications extended with parent-deny cases [TECH]

**Correction:** eight new specifications (P1–P8) make the parent-wide deny explicit, including the regression case M0.5.6 lacked: an interior address outside every narrower special-purpose entry (e.g. `2001:100::1`) denied **by the parent row alone** (P3), and a deny-precedence regression over a hypothetical more-specific positive candidate (P5). All are specifications; none run.

### D4 — Rust documentation version traceability corrected [TECH]

**Correction:** M0.5.6's claim that the fetched page "exposed no explicit version banner" is **withdrawn**. The page (retrieved 2026-12-25) displays `std 1.101.0 (4fe83d837 2026-12-22)` as the standard-library documentation version banner, and separately `1.8.0 · Source` as the `Instant` item stability annotation. The two are distinct facts and are recorded as such: the banner is what doc.rust-lang.org served (not a local compiler, not a Lythora-pinned toolchain); the annotation is rustdoc's item-version tracking (not the documentation version). Retrieval date (2026-12-25) is kept distinct from the source build date (2026-12-22).

**Evidence:** page fetched 2026-12-25; banner string verified present once; item annotation verified in the item-path line.

**G-R1 disposition:** the specific uncertainty ("no version metadata observable") is **closed**; a forward requirement is retained as **G-R1′**: when Lythora pins its actual toolchain, re-compare the API wording and platform implementation against that pinned toolchain and the target platforms. The observed documentation version says nothing about the eventual toolchain.

**Preserved unchanged:** the entire M0.5.6 API-guarantee correction (monotonic barring platform bugs; not steady; time dilation; suspend accounting unspecified and version/platform-variable; no wall-clock-immunity promise), the three-level separation, the Windows QPC evidence and hybrid withdrawal, and the Linux CLOCK_BOOTTIME requirement.

**Superseded clauses:** M0.5.6 Rust report §8 item 1; M0.5.6 Open Gates G-R1.

### D5 — Policy version remains v4 [TECH]

M0.5.7 changes only explanation, evidence traceability, and test specifications. The eligibility outcome for every address class is identical before and after. Per the M0.5.6 convention (bump only when eligibility semantics or the set change), **no version bump**. No policy semantic change was necessary, so no owner decision arises. Had a genuine semantic change appeared, the assignment's stop condition applies — it did not.

## 2. Owner decisions

**None new; none inferred.** The directed-broadcast residual risk remains **UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL** (M0.5.5 disposition, untouched). Deferred set unchanged: code-signing certificate budget, Apple developer account, store packaging, `LICENSE` copyright-holder string, conditional encoder-licensing decision.

## 3. Traceability summary

| Correction | Evidence | Governing M0.5.7 document | Superseded M0.5.6 clause |
|---|---|---|---|
| D1 parent row | IANA registry re-fetch (identical Last Updated; row verified field-by-field) | Parent deny report §2, §4 | IPv6 report §3.4 (completeness) |
| D2 footnote interpretation | Footnote quoted verbatim; M0.5.5 blanket-deny rule retained | Parent deny report §3 | — (new documentation) |
| D3 parent-deny tests | P1–P8 specifications | Parent deny report §6 | — (extension) |
| D4 version traceability | Rust docs page fetched 2026-12-25; banner + annotation verified | Version traceability report §2–§3, §6 | Rust report §8 item 1; Open Gates G-R1 |
| D5 policy version | Outcome-unchanged analysis | Parent deny report §7 | — (confirmation) |

## 4. What this record does not claim

No implementation. No tests run. No runtime verification. No security-effectiveness proof. No legal conclusion. No owner approval inferred. Wording standard retained: "independently implemented replacement with documented provenance controls."