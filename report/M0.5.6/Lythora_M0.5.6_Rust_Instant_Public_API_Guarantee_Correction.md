# Lythora M0.5.6 — Rust Instant Public API Guarantee Correction

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.5/Lythora_M0.5.5_Suspend_Clock_Evidence_and_Contract_Correction.md` §4 (the "Public API guarantee" bullet, which attributed both monotonicity **and** immunity to system-clock changes to the Rust public API). M0.5.5 preserved unmodified. Documentation-only; no clock probes or runtime tests performed.

This document is complete and independently readable. The Windows QPC evidence (M0.5.5 §2) and the Linux CLOCK_BOOTTIME requirement (M0.5.5 §3) are **accepted and unchanged**; this correction concerns only the Rust API wording.

---

## 1. The defect being corrected

M0.5.5 §4 described the Rust `Instant` public API guarantee as "monotonicity and immunity to system-clock changes". The official documentation does not state an immunity-to-system-clock-changes guarantee in those terms, and it explicitly qualifies monotonicity with non-steadiness and unspecified suspend behaviour. Attributing a stronger, cleaner guarantee to the public API than the documentation provides is exactly the conflation this milestone corrects.

## 2. Exact current official wording (retrieved 2026-12-25)

Source: Rust standard library documentation, `std::time::Instant` — https://doc.rust-lang.org/std/time/struct.Instant.html (retrieved 2026-12-25; the page exposes no version banner in the fetched HTML; it is the current stable-channel documentation for the struct, "1.8.0 · Source" per the item header).

**Verbatim quotations (the material clauses):**

> "A measurement of a monotonically nondecreasing clock. Opaque and useful only with `Duration`."

> "Instants are always guaranteed, **barring platform bugs**, to be no less than any previously measured instant when created, and are often useful for tasks such as measuring benchmarks or timing how long an operation takes."

> "Note, however, that **instants are not guaranteed to be steady**. In other words, each tick of the underlying clock might not be the same length (e.g. some seconds may be longer than others). An instant may jump forwards or experience **time dilation** (slow down or speed up), but **it will never go backwards**."

> "As part of this non-guarantee it is also **not specified whether system suspends count as elapsed time or not. The behavior varies across platforms and Rust versions.**"

> "Instants are opaque types that can only be compared to one another. There is no method to get 'the number of seconds' from an instant. Instead, it only allows measuring the duration between two instants (or comparing two instants)."

## 3. The three-level distinction (required wording)

### Level 1 — What the Rust public API promises

1. **Monotonicity, qualified:** instants are guaranteed, **barring platform bugs**, to be no less than any previously measured instant (never go backwards). This is the only ordering guarantee.
2. **Not steady:** ticks of the underlying clock may vary in length; an instant may jump forwards or experience **time dilation** (slow down or speed up). Elapsed `Duration` values are therefore **not guaranteed to match real-world elapsed time under all conditions**.
3. **Suspend semantics unspecified:** the documentation explicitly states it is **not specified whether system suspends count as elapsed time**, and that behaviour **varies across platforms and Rust versions**.
4. **No wall-clock-immmunity promise in those words:** the documentation does not contain an "immune to system-clock changes" guarantee statement. (What it does support: `Instant` is not derived from the system time-of-day — but the contract below does not rely on any paraphrase beyond the quoted text.)
5. **Opaque, comparison-only API:** no absolute value; only comparisons and `checked_duration_since`-style measurements.

**Withdrawn from M0.5.5 §4:** the phrase attributing "immunity to system-clock changes" to the public API as a stated guarantee. The corrected statement is: the API guarantees monotonic non-decreasing ordering (barring platform bugs) and says nothing about steadiness, suspend accounting, or wall-clock immunity as contractual properties.

### Level 2 — What the current platform implementation may use (implementation detail, not contract)

- The underlying OS clock behind `Instant` differs per platform and Rust version, and the documentation itself warns the behaviour varies across platforms and versions. Any statement of the form "on Windows it uses X / on Linux it uses Y" is a **current implementation observation**, useful for risk assessment, and must never be treated as a stable API contract. M0.5.5's observations (Windows → QPC-family; Linux → `CLOCK_MONOTONIC`) are retained **as implementation context only**, with that classification.
- Because suspend behaviour is explicitly unspecified and version-variable, **no platform's current `Instant` behaviour may be relied upon** for the security clock without verification.

### Level 3 — What Lythora must verify and enforce at implementation time

1. **Requirement (unchanged, M0.5.5 §5 retained):** capability idle and absolute bounds measure process-observable elapsed time on a **monotonic, suspend-inclusive** source; wall-clock time is never the primary security clock; suspend time counts toward bounds; wall-clock changes never affect expiry.
2. **Windows:** Microsoft documents QPC as monotonic (never goes backward), independent of system time and UTC, and inclusive of standby/hibernate/connected-standby time (M0.5.5 §2, accepted). The implementation must use a source with those documented semantics and must **verify** the selected Rust/platform API actually provides them (gate G-C1). A wall-clock-anchored hybrid remains prohibited (M0.5.5 withdrawal retained).
3. **Linux:** `CLOCK_MONOTONIC` excludes suspend; `CLOCK_BOOTTIME` includes it (man7 `clock_gettime(2)`, retained). A BOOTTIME-equivalent source is **required**; `CLOCK_MONOTONIC`-only fails the requirement. Since std's current Linux mapping is `CLOCK_MONOTONIC` (implementation detail, Level 2), **`std::time::Instant` alone does not satisfy the requirement on Linux** and must not be used as the security clock there without a verified BOOTTIME-equivalent replacement (gate G-C1).
4. **Verification discipline:** the API-guarantee wording of this document is the ceiling; any implementation choice must be checked against the *platform clock's* documented behaviour, not against `Instant`'s API page.

## 4. What this correction does not change

- **Windows QPC evidence:** retained verbatim from M0.5.5 §2 (suspend-inclusive for standby/hibernate/connected standby; system-time independent; monotonic). The unsupported M0.5.4 claim stays withdrawn; the wall-clock hybrid stays withdrawn.
- **Linux requirement:** CLOCK_BOOTTIME-equivalent semantics remain mandatory; CLOCK_MONOTONIC-only remains contract-failing.
- **Gates:** G-C1 (platform API mapping verification) and G-C1a (Windows power states beyond the documented set) remain open, now grounded in the documentation's explicit "not specified / varies" wording rather than an assumed guarantee.
- **No blanket rejection of `Instant`:** it remains fine for non-security timing uses; the correction is about the exact guarantee, not the API's general usefulness.

## 5. Corrected clock test specifications (12; specifications only — none run; only tests affected by the wording are restated, all retained)

| # | Test | Expected |
|---|---|---|
| 1 | Wall-clock jump forward while capability active | Expiry unaffected (bounds use the security source, not wall-clock arithmetic) |
| 2 | Wall-clock jump backward while capability active | No revival/extension of an expired capability |
| 3 | Windows sleep/standby beyond idle bound | Suspend-inclusive source counts the time; idle expiry detected on resume |
| 4 | Windows hibernation | Counted where the selected source's documentation covers it (standby/hibernate/connected standby per M0.5.5 §2) |
| 5 | Linux suspend beyond idle bound | BOOTTIME-equivalent elapsed crosses the bound; re-register-first on resume |
| 6 | CLOCK_MONOTONIC-only Linux implementation | **Fails** the suspend-inclusive contract assertion |
| 7 | Rust `Instant` guarantee conflation | Contract test asserts the security clock is **not** `Instant`-alone where the platform mapping is suspend-exclusive or unspecified; API guarantees (Level 1) are not used to justify suspend-inclusive behaviour |
| 8 | Selected Windows mapping | Verified against QPC documented semantics (G-C1) |
| 9 | Selected Linux source | Verified against CLOCK_BOOTTIME semantics (G-C1) |
| 10 | Expiry terminal after suspend/resume | Expired capability never revives across suspend cycles |
| 11 | No wall-clock hybrid introduced | Contract scan: no wall-clock-anchored security clock in the design |
| 12 | All of the above | Remain unexecuted specifications |

## 6. Exact superseded M0.5.5 clauses

| M0.5.5 clause | Existing wording | Disposition |
|---|---|---|
| §4 "Public API guarantee" bullet | "`Instant` is a **monotonic** clock source … the API contract guarantees monotonicity and immunity to system-clock changes" | **Replaced** by §3 Level 1 (monotonicity qualified by "barring platform bugs"; steadiness, suspend accounting, and wall-clock immunity are **not** documented API guarantees) |
| §4 "Implementation detail" bullet | std mappings described without the Level-1/2/3 separation | **Clarified**: mappings reclassified explicitly as implementation observations, with the documentation's own "varies across platforms and Rust versions" warning quoted |
| §4 "Contract consequence" bullet | "may not assume `Instant` alone satisfies the suspend-inclusive requirement on every supported platform" | **Retained and strengthened**: now grounded in the documentation's explicit "not specified whether system suspends count" wording; Linux Instant-alone explicitly non-compliant |
| §2 (Windows QPC), §3 (Linux clocks), §5 (required semantics), §6 (tests) | — | **Retained unchanged** |

## 7. References (retrieved 2026-12-25)

- Rust `std::time::Instant`: https://doc.rust-lang.org/std/time/struct.Instant.html (quotations verbatim in §2)
- Microsoft Learn, Acquiring high-resolution time stamps (QPC; retained from M0.5.5): https://learn.microsoft.com/en-us/windows/win32/SysInfo/acquiring-high-resolution-time-stamps
- Linux clock_gettime(2) (CLOCK_MONOTONIC vs CLOCK_BOOTTIME; retained): https://man7.org/linux/man-pages/man2/clock_gettime.2.html

## 8. Unverified items

1. The documentation page exposed no explicit version banner in the fetched HTML; the quotations are from the current stable-channel page as retrieved 2026-12-25.
2. Platform mappings remain implementation observations; the selected API per platform is gate G-C1.
3. Nothing implemented or runtime-tested; all tests are specifications.