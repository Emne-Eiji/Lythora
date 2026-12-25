# Lythora M0.5.8 — Acceptance Report

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Assignment: IANA Footnote Allocation Terminology Precision. Documentation-only; precision correction, not a policy change.

## 1. Summary of the correction

M0.5.7 §3.1 characterized the IANA IPv6 Special-Purpose registry footnote [1]'s exception as applying to "more-specific **IETF allocations**". The footnote itself says only "Unless allowed by a more specific allocation." — a generic phrase with no IETF restriction. M0.5.8 corrects the wording to: IANA's registry semantics leave room for **more-specific allocations** (generically) to carry their own designations; the more-specific registry entries **illustrate** this; the footnote **does not restrict the exception to allocations described as IETF allocations**. All three required points are preserved in the corrected report (§2). This is a wording-precision correction; no policy, eligibility, or technical conclusion changes.

## 2. Source verification performed

- IANA IPv6 Special-Purpose Address Registry TXT snapshot **re-fetched 2026-12-25** and confirmed **byte-identical** to the M0.5.7 snapshot: 7,299 bytes, SHA-256 `2071E0B9489233B3B93BF89C58505EFD3838374CA937784E89BF93A2CA0C37B8`, Last Updated 2025-10-09.
- Footnote line re-verified verbatim: `[1] Unless allowed by a more specific allocation.`
- Parent row re-verified: `2001::/23 — IETF Protocol Assignments — [RFC 2928] — 2000-09 — N/A — False [1] False [1] False [1] False [1] False`.
- No factual discrepancy found; source metadata preserved exactly as recorded in M0.5.7.

## 3. Documentation corrections made

| # | Correction | Document |
|---|---|---|
| 1 | §3.1 wording replaced with the generic interpretation (three required points) | M0.5.8 parent-deny report §2 |
| 2 | Corrected interpretation restated consistently in the policy-distinction section | M0.5.8 parent-deny report §4 |
| 3 | Footnote traceability assertion (P8) references the corrected interpretation | M0.5.8 parent-deny report §6 |
| 4 | Rust Instant report carried forward with unchanged technical content and an explicit carried-forward header | M0.5.8 Rust carry-forward report |

## 4. Existing policy decisions preserved

Policy version **v4** unchanged; blanket-deny rule retained verbatim; deny precedence unchanged; a more-specific positive allocation does not override a special-purpose deny; the footnote remains registry metadata, not an allow input; the `2001::/23` parent row remains the primary deny (IETF Protocol Assignments, RFC 2928 — the row's name is an IANA designation, unaffected); the narrower entries remain additional, not substitutes; the positive-allocation/unlisted-space analysis unchanged; the eleven neighbours remain disjoint; the CIDR arithmetic untouched; the entire `2001::/23` range remains denied. Rust Instant traceability, Windows QPC / Linux CLOCK_BOOTTIME, SSRF policy, FFmpeg, yt-dlp, media playback, and Linux MSE requirements: all untouched.

## 5. Test specifications written (none run)

None new. The M0.5.7 parent-deny suite P1–P8 is carried forward unchanged as the governing specifications; the M0.5.6 suites (18 IPv6 + 12 clock) remain unexecuted. **No test is marked passed.**

## 6. Implementation/runtime gates that remain open

G-R1′, G-C1, G-C1a (Rust/clock); G-V1…V4 (generator, snapshots, CI drift, parser); G-A1…A3, G-B3 (inherited runtime). All open; listed in the Open Gates report. **M0.5.8 closes no gate.**

## 7. Owner decisions still pending

Directed-broadcast residual risk remains **UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL**. Deferred set unchanged (code-signing budget, Apple account, store packaging, LICENSE copyright string, conditional encoder licensing). **No new owner decision arose from M0.5.8.**

## 8. Scope compliance

- **Documentation-only.** No application source, configuration, dependency, build, binary, or runtime change.
- **No tests, builds, or runtime experiments run.**
- **No historical report modified, deleted, renamed, or rewritten** (M0.2–M0.5.7 intact).
- **No new findings invented;** source metadata preserved exactly.
- **No app branch, M0/M0.6 bootstrap, tags, releases, PRs, or external contact.**

## 9. Publication and hash-verification results

Completed at publication; see the completion handoff for the commit SHA, parent SHA (`4aca6e46efeb8b3f0621480bb37f694065cea43c` expected as parent), and 6/6 SHA-256 verification results.

**M0.5.8 complete. Stopped per assignment; awaiting owner review. No implementation authorized.**