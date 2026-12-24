# Lythora M0.5.3 — Cross-Document Supersession Map

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · Documentation-only. Maps every M0.5.3 correction to its original M0.5.2 sections, states whether each correction **replaces** or **clarifies**, lists documents that remain historical and unchanged, and identifies dependent contracts needing reference awareness.

Reading rule: where an M0.5.2 document and an M0.5.3 document differ on a mapped clause, **M0.5.3 governs**. M0.5.2 files were not edited; they remain the historical record.

---

## 1. Supersession table

| # | Correction | Original M0.5.2 document and section | Corrected M0.5.3 document and section | Replace or clarify | Historical documents unchanged | Dependent contracts / notes |
|---|---|---|---|---|---|---|
| A | Capability URL lifetime: define absolute lifetime vs idle timeout vs explicit invalidation; precise timer semantics; credential hygiene; tests | `Lythora_M0.5.2_Media_Element_Authentication_and_Capability_Security.md` §2 (Time limitation row: "120 s idle (whichever first)"), §4 (retry/expiry behaviour), §5 (logging — retained and extended) | `Lythora_M0.5.3_Capability_Lifetime_and_Expiry_Contract.md` §2 (three concepts), §3 (timer semantics incl. monotonic clock, admission-time evaluation, in-flight allowance, refresh-without-rotation), §5 (hygiene), §6 (14 tests) | **Replaces** the lifetime row and expiry-behaviour wording; **clarifies** hygiene (no contradiction — M0.5.2 §5 rules are retained verbatim in substance) | M0.5.2 report 1 §§1, 3, 6, 7, 8 (auth design, CORS, M-L1 matrix, references) remain in force; M0.5.2 all other reports unchanged | M0.5.2 Decision Record §4 row A and Acceptance Report §10 gate list reference the lifetime model — read them with this map; M-L1 matrix test 3 ("capability expired") now means both bounds per M0.5.3 §2 |
| B | SSRF address classification: replace "Everything else — Allow" with fail-closed eligibility; versioned policy v2; registry semantics; maintenance/CI mechanism | `Lythora_M0.5.2_SSRF_and_Destination_Authorization.md` §2 (IPv4 + IPv6 tables, final "Everything else — Allow" rows; §2.3 normalization retained), policy id `lythora-ssrf-policy-v1` | `Lythora_M0.5.3_SSRF_Address_Classification_and_Policy.md` §2 (E1–E4 eligibility), §3 (registry property semantics + the allow-classification limitation), §4 (policy **v2**, generation from machine-readable snapshots, CI diff gate), §5 (consolidated deny table), §8 (12 test groups) | **Replaces** the allowance rule and bumps the policy version; **clarifies** (does not change) the three-check model, DNS/connection procedure, provider destination policy, error hygiene — M0.5.2 report 2 §§1, 3, 4, 6, 7 remain in force and are restated in M0.5.3 §6 for standalone readability | M0.5.2 report 2 remains historical; no other M0.5.x document references the v1 policy id except M0.5.2's own Decision Record (historical) | Provider destination policy file naming/versioning unchanged (separate from address policy); CI gate is an implementation milestone task, not performed here |
| C | SequentialOnly restart semantics: restart discards position; cancel terminal; three operations distinct | `Lythora_M0.5.2_Sequential_Recovery_Contract.md` §4 ("Restart from beginning … re-buffer from 0, which is within limits for any position…" — the contradictory parenthetical), §5 (bundled options), §8 tests 2/5 | `Lythora_M0.5.3_Sequential_Recovery_Semantics.md` §2 (three operations + precise restart/cancel definitions), §3 (state-transition table), §4 (invariants), §5 (10 tests incl. the restart-never-re-downloads assertion) | **Replaces** §4's restart definition and §5's option bundling; **clarifies** nothing else — the M0.5.2 bounds (64 MiB / 30 s / 2 attempts / 1 concurrent / paused / progress) are **retained verbatim** in M0.5.3 §1 | M0.5.2 report 5 §§2, 3, 6, 7, 9, 10 remain in force (capability states, concurrency, cancellation, expiry cross-reference, references) | M0.5.2 Decision Record §2 row E and Acceptance Report §10 remain historical; the "restart" option wording in earlier UX discussions is superseded by M0.5.3 §2 |

## 2. Documents reviewed and deliberately unchanged (historical record)

| Document set | Status |
|---|---|
| M0.2 (five reports) | Unchanged; historical licensing/provenance investigation |
| M0.3 (seven reports) | Unchanged; historical clean-room inventory |
| M0.4 (ten reports + addendum) | Unchanged; historical architecture/readiness |
| M0.5 (eight reports + addendum) | Unchanged; historical implementation contracts |
| M0.5.1 (seven reports) | Unchanged; historical corrections (playback rate, remote-stream v1, Linux, dependency compliance) |
| M0.5.2 (seven reports) | **Unchanged as files.** Superseded only in the clauses mapped in §1. Every other M0.5.2 clause remains in force, including: the full capability bearer model except the lifetime row (A); the entire SSRF contract except the allowance rows (B); the recovery bounds and capability-state model except restart/cancel wording (C); plus Blob fallback (report 4), encoder feasibility (report 3), playback-rate contract (M0.5.1), and all binding owner decisions |
| M0.5.3 (this set, seven files) | New; governs where mapped |

## 3. Terminology and numerical consistency check (per assignment §6)

- **Idle timeout vs absolute lifetime:** used as distinct defined terms only (M0.5.3 capability contract §2.1/§2.2); never interchanged in any M0.5.3 document. M0.5.2's single "120 s idle" phrasing is superseded, not reused.
- **Expiry vs explicit invalidation:** distinct concepts throughout (M0.5.3 capability §2.2/§2.3); expiry is time-bound (idle + absolute), invalidation is event-bound (release/supersede/shutdown/rotation); both produce fail-closed 404 but are never conflated in code, logs, or docs.
- **Address eligibility vs provider hostname authorization:** kept strictly separate (M0.5.3 SSRF §4: "address classification never authorizes a hostname and hostname authorization never excuses an address check"); the three-check model is restated unchanged.
- **Public IP safety:** nowhere described as automatic; eligibility requires E1–E4 **and** check B in combination (M0.5.3 SSRF §2 E4, §3 consequence note).
- **Restart from beginning:** never implies resuming at the old position (M0.5.3 recovery §2.1, invariant 2); the contradictory M0.5.2 parenthetical is superseded.
- **Recovery limits:** 64 MiB / 30 s / 2 automatic attempts / 1 concurrent — identical in M0.5.2 report 5 and M0.5.3 recovery §1 (retained, not re-tuned). Capability bounds: 120 s idle (unchanged) + 21,600 s absolute (new, labelled engineering default).

## 4. No accepted M0.5.2 decision silently changed

Every change above traces to one of the three assignment corrections. No M0.5.2 decision on the proxy architecture, capability bearer model, Origin exclusion, encoder candidates, Blob scoping, recovery bounds, or any binding owner decision was reopened. No new primary-source evidence of a material defect in an accepted M0.5.2 decision was found during this milestone (the registry re-fetch confirmed M0.5.2's deny rows; it did not contradict them).