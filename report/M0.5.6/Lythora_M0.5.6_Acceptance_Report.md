# Lythora M0.5.6 — Acceptance Report

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Assignment: IPv6 Prefix Containment and Clock Guarantee Wording Corrections. Documentation-only.

## 1. Summary of the two workstreams

- **Workstream A — IPv6 prefix containment.** M0.5.5's claim that eleven separately listed IANA prefixes (`2001:200::/23` through `2001:1c00::/22`) are sub-allocations of the partially allocated `2001::/23` is **false**: numeric CIDR arithmetic shows `2001::/23` covers only second hextets 0x0000–0x01ff, while every cited prefix begins at 0x0200 or above — all eleven are **disjoint** from the parent. A full scan of the re-fetched snapshot found **no** registry row genuinely contained within `2001::/23`. The corrected eligibility conclusion is stronger and cleaner: the **entire `2001::/23` range is denied** (no contained positive allocations; the space inside is special-purpose or unlisted, both denied). The eleven disjoint prefixes are assessed independently by the ordinary positive-membership rule. The partial-allocation generator rule is corrected to require proven numeric containment, and the malformed test vector `::ffff:2400::1` (double `::` compression; parser-confirmed) is replaced by the valid `::ffff:8.8.8.8`, with malformed inputs tested separately.
- **Workstream B — Rust Instant API guarantee wording.** M0.5.5's attribution of "monotonicity and immunity to system-clock changes" to the public API is replaced with the documentation's actual wording (verbatim, retrieved 2026-12-25): monotonic non-decreasing ordering **barring platform bugs**; **not guaranteed to be steady** (time dilation permitted); suspend accounting **not specified** and varying across platforms and Rust versions. A three-level separation is enforced: API promise / platform implementation observation / Lythora verification requirement. The Windows QPC evidence and the Linux CLOCK_BOOTTIME-equivalent requirement are **retained unchanged**.

## 2. Corrections made

| # | Correction | Document |
|---|---|---|
| 1 | `2001::/23` containment recomputed; eleven "children" reclassified DISJOINT; no genuinely contained rows exist | Containment report §3 |
| 2 | Final eligibility: entire `2001::/23` denied (special-purpose + unlisted) | Containment report §3.5 |
| 3 | Eleven disjoint prefixes assessed independently as listed ALLOCATED rows | Containment report §3.6 |
| 4 | Partial-allocation generator rule corrected (numeric containment; fail-closed on ambiguity) | Containment report §4 |
| 5 | Malformed vector `::ffff:2400::1` replaced by valid `::ffff:8.8.8.8`; parse-then-deny discipline; malformed tests separated | Containment report §5–§6 |
| 6 | IPv6 test suite rewritten: 18 specifications | Containment report §6 |
| 7 | Rust Instant guarantee wording corrected with verbatim documentation quotations; three-level separation | Rust report §2–§3 |
| 8 | Clock test suite retained (12), test 7 re-worded against the corrected guarantee | Rust report §5 |

## 3. Prefix containment result

`2001::/23` = `2001::` through `2001:1ff:ffff:ffff:ffff:ffff:ffff:ffff` (second hextets 0x0000–0x01ff). All eleven M0.5.5-cited "sub-allocations" are disjoint (0x0200–0x1c00). Snapshot scan: zero genuinely contained rows. Inside the parent: special-purpose entries (`2001::/32` incl. Teredo, PCP/TURN/DNS-SD anycasts, `2001:2::/48` benchmarking, `2001:3::/32` AMT, `2001:4:112::/48` AS112-v6, `2001:10::/28` ORCHID, `2001:20::/28` ORCHIDv2, `2001:30::/28` DETs) — all denied; remaining space unlisted — denied. **Entire range denied.**

## 4. Corrected IPv6 test vectors

Valid mapped forms (parse first, then deny for the mapped-form rule): `::ffff:8.8.8.8` (eligible embedded IPv4), `::ffff:127.0.0.1`, `::ffff:224.0.0.1` (multicast embedded). IPv4-compatible: `::1.2.3.4`. Malformed (separate tests): `::ffff:2400::1` (double compression), `2001:db8:::1`, `2001:db8::1::2`. Zone: `fe80::1%eth0`. Each vector's parse expectation and denial reason are specified per test.

## 5. Rust API guarantee correction

Verbatim documentation clauses recorded (monotonically nondecreasing; "barring platform bugs"; "not guaranteed to be steady"; time dilation; "not specified whether system suspends count as elapsed time … varies across platforms and Rust versions"). The phrase "immune to system-clock changes" is no longer attributed to the public API. `Instant` is not rejected as an API; the correction is the exact guarantee. Linux `Instant`-alone is explicitly non-compliant with the suspend-inclusive security requirement.

## 6. Windows/Linux clock decisions retained

Windows: QPC documented suspend-inclusive (standby/hibernate/connected standby), system-time independent, monotonic; M0.5.4's unsupported claim and the wall-clock hybrid remain withdrawn. Linux: CLOCK_MONOTONIC excludes suspend, CLOCK_BOOTTIME includes it; BOOTTIME-equivalent semantics mandatory; CLOCK_MONOTONIC-only fails. Gates G-C1/G-C1a open.

## 7. Source references and retrieval dates (2026-12-25)

- IANA IPv6 Global Unicast Address Assignments (TXT, 11,862 bytes, SHA-256 `D576AA17…`, Last Updated 2025-10-10; byte-identical to the 2026-12-24 M0.5.5 snapshot): https://www.iana.org/assignments/ipv6-unicast-address-assignments
- IANA IPv6 Special-Purpose Address Registry (2025-10-09): https://www.iana.org/assignments/iana-ipv6-special-registry
- IANA IPv6 Address Space (2025-10-23): https://www.iana.org/assignments/ipv6-address-space
- Rust `std::time::Instant` (verbatim quotations): https://doc.rust-lang.org/std/time/struct.Instant.html
- Microsoft Learn QPC page and Linux clock_gettime(2) man page (retained from M0.5.5): https://learn.microsoft.com/en-us/windows/win32/SysInfo/acquiring-high-resolution-time-stamps , https://man7.org/linux/man-pages/man2/clock_gettime.2.html
- RFCs 4291, 3513 (historical/obsoleted), 5952, 6890, 9812: https://datatracker.ietf.org/doc/html/rfc4291 (+ peers)

## 8. Supersession summary

See `Lythora_M0.5.6_Cross_Document_Supersession_Map.md`: Workstream A rows A1–A6, Workstream B rows B1–B6, with replace/retain/clarify classifications. M0.5.5 files preserved unmodified; no M0.2–M0.5.5 report touched.

## 9. Test specifications written (none run)

Containment report §6: 18 IPv6 specifications. Rust report §5: 12 clock specifications. **All unexecuted; none marked passed.**

## 10. Cross-document consistency result

Passed: containment values, disjoint classifications, snapshot identity, test-vector set, Rust quotations, and retained clock decisions are consistent across all six documents (supersession map §2 matrix). Policy version remains v4 (the correction changes the construction rule and tests, not the eligibility-set outcome for the parent, which was already denied).

## 11. Open gates

G-V1…V4 (generator, snapshots, CI drift, parser tests), G-R1…R2 (documentation/version verification), G-C1/G-C1a (Windows), G-C1 Linux (BOOTTIME mapping), plus inherited runtime gates G-A1…A3, G-B3. All open; listed in the Open Gates document.

## 12. Owner decisions

None new. Directed-broadcast residual risk remains **UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL**. Deferred set unchanged (code-signing, Apple account, store, LICENSE string, conditional encoder licensing).

## 13. Scope compliance

- **No application implementation performed;** documentation only.
- **No tests, builds, clock probes, or runtime experiments run.**
- **No source/configuration/dependency/toolchain changes;** no generator or snapshot artifacts created.
- **No historical report modified;** M0.5.3 SequentialOnly recovery unchanged.
- **No app branch, M0 bootstrap, tags, releases, PRs, or external contact.**
- Clean-room boundary observed.

## 14. Publication and hash-verification results

Completed at publication; see the completion handoff for the commit SHA, parent SHA (`c8d6e7fa42f6aa64495ff90d2d30c09ae10f63c5` expected as parent), and 6/6 SHA-256 verification results.

**M0.5.6 complete. Stopped per assignment; awaiting owner review. No implementation authorized.**