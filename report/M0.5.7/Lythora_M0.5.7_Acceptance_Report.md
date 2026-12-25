# Lythora M0.5.7 — Acceptance Report

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Assignment: Special-Purpose Parent Deny and Rust Documentation Version Traceability. Documentation-only.

## 1. Summary of the two workstreams

- **Workstream A — IPv6 special-purpose parent deny.** M0.5.6 §3.4 omitted the IANA IPv6 Special-Purpose Address Registry's parent-level row `2001::/23 — IETF Protocol Assignments — RFC 2928` (all routing booleans False; footnote [1] "Unless allowed by a more specific allocation." on four of five). M0.5.7 re-fetched the registry (2026-12-25; Last Updated 2025-10-09, unchanged; TXT 7,299 bytes; SHA-256 `2071E0B9…`), verified the row field-by-field, added it as the **primary** deny covering the entire `2001::/23` prefix, documented the IANA-semantics-vs-Lythora-policy distinction for the footnote (no silent allow exception; Lythora's blanket deny is deliberately stricter, not a claim about IANA), and extended the test suite with eight parent-deny specifications (P1–P8) including the interior-address-outside-narrower-entries regression case. **The final eligibility result is unchanged** — the range was already denied; the M0.5.6 CIDR arithmetic, the eleven disjoint neighbours, and the zero-contained-rows finding are untouched. **Policy version remains v4** (explanation/test-only correction; no semantic change).
- **Workstream B — Rust documentation version traceability.** M0.5.6's claim that the fetched page "exposed no explicit version banner" is **withdrawn**. The page (retrieved 2026-12-25) displays `std 1.101.0 (4fe83d837 2026-12-22)` as the standard-library documentation version banner and, separately, `1.8.0 · Source` as the `Instant` item stability annotation. The distinction is recorded: the banner is what doc.rust-lang.org served (not a local compiler, not a pinned toolchain); the annotation is rustdoc item-version tracking (not the documentation version); retrieval date (2026-12-25) is kept distinct from source build date (2026-12-22). G-R1's specific uncertainty is **closed**; a forward toolchain-comparison requirement is retained as **G-R1′**. The substantive API-guarantee correction, the Windows QPC evidence, and the Linux CLOCK_BOOTTIME requirement are **preserved unchanged**.

## 2. Source verification performed

- IANA IPv6 Special-Purpose Address Registry re-fetched 2026-12-25: TXT, 7,299 bytes, SHA-256 `2071E0B9489233B3B93BF89C58505EFD3838374CA937784E89BF93A2CA0C37B8`, Last Updated 2025-10-09 (confirmed unchanged). Parent row verified field-by-field; footnote [1] quoted verbatim.
- Rust `std::time::Instant` page re-fetched 2026-12-25: version banner `std 1.101.0 (4fe83d837 2026-12-22)` verified present; item annotation `1.8.0 · Source` verified in the item-path line.

## 3. Documentation corrections made

| # | Correction | Document |
|---|---|---|
| 1 | Parent special-purpose row added to the `2001::/23` analysis as primary deny | Parent deny report §2, §4 |
| 2 | Footnote [1] quoted and interpreted; IANA-vs-Lythora distinction documented; no allow path created | Parent deny report §2.2, §3 |
| 3 | Narrower entries retained as additional denies, not substitutes | Parent deny report §4 |
| 4 | Eight parent-deny test specifications added (P1–P8) | Parent deny report §6 |
| 5 | Rust version banner recorded; `1.8.0` annotation distinguished; M0.5.6 "no banner" claim withdrawn | Version traceability report §2–§3, §8 |
| 6 | G-R1 closed in its specific form; G-R1′ retained for toolchain pinning time | Version traceability report §6; Open Gates §1–§2 |

## 4. Existing policy decisions preserved

Positive-membership rule unchanged; blanket-deny rule retained verbatim; deny precedence over positive allocation unchanged; CIDR arithmetic and disjointness findings unchanged; IPv4 counts/multicast/`.255` removal untouched; three-check SSRF model untouched; capability lifecycle and renewal semantics untouched; directed-broadcast risk remains **UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL**; M0.5.3 SequentialOnly recovery unchanged; Windows QPC and Linux BOOTTIME requirements unchanged; policy version v4 retained.

## 5. Test specifications written (none run)

P1–P8 (parent-deny) and V1–V2 (traceability discipline) are specifications only. The M0.5.6 suites (18 IPv6 + 12 clock) are retained and remain unexecuted. **No test is marked passed.**

## 6. Implementation/runtime gates that remain open

G-R1′ (toolchain comparison at pinning), G-C1/G-C1a (platform clock mappings), G-V1…V4 (generator, snapshots, CI drift, parser tests), G-A1…A3 and G-B3 (inherited runtime gates). All open; listed in the Open Gates report.

## 7. Owner decisions still pending

Directed-broadcast risk disposition; deferred set (code-signing budget, Apple account, store packaging, LICENSE copyright string, conditional encoder licensing). **No new owner decision arose from M0.5.7.**

## 8. Scope compliance

- **No application implementation performed;** documentation only.
- **No tests, builds, clock probes, runtime experiments, generator implementations, or snapshot artifacts created.**
- **No source/configuration/dependency/toolchain changes;** no historical report modified (M0.2–M0.5.6 intact).
- **No app branch, M0 bootstrap, tags, releases, PRs, or external contact.**
- Clean-room boundary observed; no Glint source inspected.

## 9. Publication and hash-verification results

Completed at publication; see the completion handoff for the commit SHA, parent SHA (`2507f8546dca66e4e6a70a8db4cd642cc54bf085` expected as parent), and 6/6 SHA-256 verification results.

**M0.5.7 complete. Stopped per assignment; awaiting owner review. No implementation authorized.**