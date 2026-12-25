# Lythora M0.5.6 — Decision and Traceability Record

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Consolidates M0.5.6 corrections with evidence, rationale, and rejected alternatives. **This report is a draft for owner review, not an owner-approved decision.** Documentation-only.

Classification key: **[OWNER]** owner-approved · **[TECH]** technical correction under existing constraints · **[DEFAULT]** engineering default · **[GATE]** implementation/runtime gate · **[PENDING-OWNER]** awaiting owner · **[DEFERRED]** deferred.

---

## 1. Corrections and decisions

### D1 — `2001::/23` containment corrected [TECH]

**Correction:** M0.5.5's claim that `2001:200::/23` … `2001:1c00::/22` are sub-allocations of `2001::/23` is **false**. Numeric CIDR arithmetic (2nd-hextet fixed-bit comparison; parent covers 0x0000–0x01ff; every cited prefix begins at 0x0200 or above) shows all eleven are **disjoint**. A full snapshot scan found **no** registry row genuinely contained within the parent.

**Evidence:** IANA IPv6 Global Unicast Address Assignments registry re-fetched 2026-12-25 — byte-identical to the M0.5.5 snapshot (SHA-256 `D576AA1717E94FA81BE5109220B708895522D973D49A9F1BFB0EB81519FF67E2`, 11,862 bytes, Last Updated 2025-10-10). Containment computed by hextet-level numeric parser; results in the containment report §3.

**Result:** the entire `2001::/23` range is **denied** — no contained positive allocations exist; the space inside is special-purpose (denied by overrides: `2001::/32`, PCP/TURN/DNS-SD anycasts, `2001:2::/48`, `2001:3::/32`, `2001:4:112::/48`, `2001:10::/28`, `2001:20::/28`, `2001:30::/28`) or unlisted (denied by the registry's own "reserved by IANA for future allocation" note). The eleven disjoint prefixes are assessed by the ordinary positive-membership rule as their own listed ALLOCATED rows.

**Alternatives considered and rejected:** (a) keeping M0.5.5's sub-allocation fiction because the final eligibility outcome (parent denied) was accidentally the same — rejected: the generator rule and tests would encode a false containment model; (b) admitting the parent wholesale — rejected: violates the partial-allocation handling rule and the registry note.

**Superseded clauses:** M0.5.5 IPv6 report §3.1 item 4, §5 assertion 3 (see supersession map A1–A2).

### D2 — Malformed test vector removed and replaced [TECH]

**Correction:** `::ffff:2400::1` (M0.5.5 §6 test 6) is malformed IPv6 (two `::` compression markers; parser-confirmed) and could never exercise the mapped-address rule. Replaced by `::ffff:8.8.8.8`: valid syntax, **parses successfully first**, then denied for the mapped-form policy reason. Malformed inputs (`::ffff:2400::1`, `2001:db8:::1`) are tested separately as malformed. Duplication with M0.5.5 test 20 resolved: one eligible-embedded mapped test retained.

**Evidence:** parser check in this milestone (double-compression rejection); RFC 4291 address-text syntax.

**Alternatives rejected:** letting the malformed vector "pass" as a parse rejection — rejected per the assignment: it would mask the intended mapped-form test.

### D3 — Partial-allocation generator rule corrected [TECH]

**Correction:** the new rule requires proven **numeric containment** for any candidate more-specific row; disjoint/adjacent prefixes are never children; partial-allocation parents are never expanded; ambiguous note structures fail closed and fail the build. For the current snapshot the rule yields "entire `2001::/23` denied" because containment scanning finds zero contained rows.

**Evidence:** D1's arithmetic. The generator remains a specified future artifact (not implemented; not present in the repository).

**Superseded clause:** M0.5.5 IPv6 report §5 assertion 3.

### D4 — Rust Instant guarantee wording corrected [TECH]

**Correction:** M0.5.5's "the API contract guarantees monotonicity and immunity to system-clock changes" is replaced with the documentation's actual wording (verbatim, retrieved 2026-12-25): monotonic non-decreasing ordering **barring platform bugs**; **not guaranteed to be steady** (time dilation permitted); suspend accounting **not specified** and varying across platforms and Rust versions; no wall-clock-immunity statement in the API contract. Three-level separation enforced: API promise / platform implementation observation / Lythora verification requirement.

**Evidence:** https://doc.rust-lang.org/std/time/struct.Instant.html fetched 2026-12-25; quotations recorded verbatim in the Rust correction report §2.

**Alternatives considered and rejected:** (a) blanket rejection of `Instant` — rejected: the correction concerns the exact guarantee, not the API's general usefulness; (b) keeping M0.5.5's stronger phrasing because it is "mostly true" — rejected: the documentation explicitly disclaims steadiness and suspend accounting, and a security contract must not rest on undocumented properties.

**Retained unchanged:** Windows QPC evidence and the wall-clock-hybrid withdrawal (M0.5.5 §2); Linux CLOCK_BOOTTIME-equivalent requirement (M0.5.5 §3); gates G-C1/G-C1a.

**Superseded clauses:** M0.5.5 clock report §4 first two bullets (supersession map B1–B2).

## 2. Owner decisions

**None new.** The directed-broadcast residual risk remains **UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL** (M0.5.5 disposition retained; no M0.5.6 clause touches it). Deferred set unchanged: code-signing budget, Apple account, store packaging, `LICENSE` copyright string, conditional encoder licensing. No owner decision is inferred from this milestone.

## 3. Traceability summary

| Correction | Evidence | Governing M0.5.6 document | Superseded M0.5.5 clause |
|---|---|---|---|
| D1 containment | IANA registry re-fetch (identical snapshot) + numeric CIDR arithmetic | IPv6 Prefix Containment report §3 | §3.1 item 4 |
| D2 test vectors | Parser check + RFC 4291 syntax | Containment report §5–§6 | §6 test 6 |
| D3 generator rule | D1 arithmetic | Containment report §4 | §5 assertion 3 |
| D4 Rust wording | rust-lang.org Instant page (verbatim quotes) | Rust Instant report §2–§3 | §4 bullets 1–2 |

## 4. What this record does not claim

No implementation. No tests run. No runtime verification of classification, clock behaviour, or generator correctness. No security-effectiveness proof. No legal conclusion. Wording standard retained: "independently implemented replacement with documented provenance controls."