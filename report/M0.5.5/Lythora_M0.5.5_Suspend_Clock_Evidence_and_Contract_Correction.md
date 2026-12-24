# Lythora M0.5.5 — Suspend-Clock Evidence and Contract Correction

**Date:** 2026-12-24 · **Operator:** Saffron (Perch) · **Supersedes:** `report/M0.5.4/Lythora_M0.5.4_Media_Capability_Renewal_and_Continuity_Contract.md` §9 (suspend/resume and clock semantics) — specifically the Windows QPC characterisation and the wall-clock-anchored hybrid recommendation. M0.5.4 preserved unmodified. Documentation-only; no clock probes or runtime tests performed.

This document is complete and independently readable.

---

## 1. The defect being corrected

M0.5.4 §9 stated: "on Windows `QueryPerformanceCounter` behaviour across sleep is documented as not guaranteed to advance" and recommended "a wall-clock-anchored monotonic hybrid" on Windows. **Microsoft's official documentation contradicts this.** The M0.5.4 claim is withdrawn.

## 2. Corrected Windows evidence (verified, retrieved 2026-12-24)

Source: Microsoft Learn, "Acquiring high-resolution time stamps" — https://learn.microsoft.com/en-us/windows/win32/SysInfo/acquiring-high-resolution-time-stamps (retrieved 2026-12-24; the assignment's `windows/desktop` URL redirects to this `windows/win32` page).

**Verbatim from the page (Hardware timer info section):**

> "QueryPerformanceCounter reads the performance counter and returns the total number of ticks that have occurred since the Windows operating system was started, **including the time when the machine was in a sleep state such as standby, hibernate, or connected standby.**"

Additional verified facts from the same page relevant to this contract:

- "Is QPC affected by daylight savings time, leap seconds, time zones, or system time changes made by the administrator? **No. QPC is completely independent of the system time and UTC.**" — wall-clock changes cannot affect QPC-derived elapsed time.
- "Is the performance counter monotonic (non-decreasing)? **Yes. QPC does not go backward.**"
- "How often does QPC roll over? **Not less than 100 years** from the most recent system boot."
- "The frequency of the performance counter is fixed at system boot and is consistent across all processors."

**Consequences for the contract:**

1. **QPC includes documented sleep states** (standby, hibernate, connected standby). A QPC-derived elapsed-time source satisfies Lythora's suspend-inclusive requirement on Windows **as documented**.
2. The M0.5.4 claim that QPC "is not guaranteed to advance during sleep" is **withdrawn** — it was not supported by the cited source.
3. The **wall-clock-anchored hybrid recommendation is withdrawn**. No wall-clock hybrid is justified by the QPC evidence: QPC is already monotonic, immune to system-time changes, and suspend-inclusive per Microsoft's documentation. Introducing a wall-clock anchor would add a synchronisation surface with zero security benefit and would re-introduce exactly the wall-clock dependency the contract forbids.
4. **Scope honesty:** Microsoft documents standby, hibernate, and connected standby. The page does not separately enumerate every firmware power state; states not covered by that sentence are not claimed covered. This residual documentation scope is recorded as a verification item (gate G-C1a below), not as a contract gap — the documented states cover the realistic laptop/desktop suspend cases in the support matrix.

## 3. Linux clock semantics (retained, restated)

Source: Linux `clock_gettime(2)` man page — https://man7.org/linux/man-pages/man2/clock_gettime.2.html (semantics previously verified; re-confirmed as the governing reference).

- **`CLOCK_MONOTONIC`** "does not include time the system was suspended" — suspend time is **excluded**. Insufficient alone for Lythora's requirement.
- **`CLOCK_BOOTTIME`** "is identical to CLOCK_MONOTONIC, except it also includes any time the system is suspended" — suspend-inclusive. **Required.**

**Required Lythora contract (unchanged):** capability idle and absolute bounds count system-suspend time. A suspended computer must not resume with a capability whose security lifetime silently froze. Linux targets: **Ubuntu 24.04 and Fedora** (initial matrix; unchanged).

## 4. Rust `Instant`: guarantee vs implementation (distinction required)

Source: Rust standard library documentation — https://doc.rust-lang.org/std/time/struct.Instant.html (retrieved 2026-12-24).

- **Public API guarantee:** `Instant` is a **monotonic** clock source ("non-decreasing"); the API contract guarantees monotonicity and immunity to system-clock changes. The documentation does **not** guarantee suspend-inclusive elapsed time across all platforms — the behaviour during system suspend depends on the underlying platform clock and is explicitly not part of the cross-platform API contract.
- **Implementation detail (not a guarantee):** on Linux, std maps `Instant` to `CLOCK_MONOTONIC` (excluding suspend); on Windows, to QPC (suspend-inclusive per §2). These are implementation observations, usable for risk assessment but **not** contractual — a future std change or platform variation could alter them.
- **Contract consequence:** Lythora may **not** assume `std::time::Instant` alone satisfies the suspend-inclusive requirement on every supported platform. The required semantics must be established per platform:
  - **Windows:** a verified suspend-inclusive monotonic source. QPC is documented suspend-inclusive (§2); the Rust-level mapping (std `Instant` → QPC on Windows, per current implementation) must be **verified against the documented behaviour** at implementation time, or an explicit QPC-based clock used. Gate **G-C1**.
  - **Linux:** `CLOCK_BOOTTIME`-equivalent elapsed-time semantics are required. Since std maps `Instant` to `CLOCK_MONOTONIC` (suspend-exclusive), the implementation must use a boot-time-equivalent source — via the platform API/FFI or a vetted crate whose semantics are verified against the man-page definitions. An implementation that uses `CLOCK_MONOTONIC` alone **fails the contract** (test 6 below). Gate **G-C1**.
- **macOS:** out of scope for this milestone (later platform milestone; no macOS clock research performed or required — the cross-platform contract question does not force it).

## 5. Required semantics (consolidated contract clause)

1. Capability idle and absolute bounds measure **process-observable elapsed time on a monotonic, suspend-inclusive source** per platform (§4).
2. Wall-clock changes (forward or backward, DST, NTP steps, administrator changes) **never** affect capability expiry (QPC independence verified on Windows; monotonic-source requirement on Linux achieves the same).
3. Suspend time counts toward both bounds; resume after a long suspend triggers the normal expiry evaluation (M0.5.4 renewal report §5 idle-aware resume / absolute-expiry paths apply).
4. No wall-clock-anchored hybrid is used as the primary security clock on any platform.

## 6. Test specifications (12; specifications only — none run)

| # | Scenario | Expected |
|---|---|---|
| 1 | Wall-clock jump **forward** while capability active | Bounds unaffected; expiry evaluated only on monotonic elapsed |
| 2 | Wall-clock jump **backward** while capability active | Bounds unaffected; no revival or extension |
| 3 | Windows sleep/standby beyond 120 s idle bound | On resume, idle expiry detected via suspend-inclusive elapsed (QPC-documented behaviour) |
| 4 | Windows hibernation time | Counted toward bounds where the documented clock supports it (standby/hibernate/connected standby per §2); states outside the documented set recorded, not assumed |
| 5 | Linux suspend beyond idle bound | CLOCK_BOOTTIME-equivalent elapsed crosses 120 s → idle-expiry handling on resume |
| 6 | CLOCK_MONOTONIC-only implementation | **Rejected by contract test:** an implementation whose Linux elapsed source excludes suspend fails the suspend-inclusive assertion |
| 7 | Rust `Instant` mapping verification | Implementation-time check that the selected source's platform clock matches required semantics per platform (G-C1); not a runtime test here |
| 8 | Idle expiry after suspend beyond 120 s (both platforms) | Resume triggers re-register-first path (M0.5.4 renewal contract §5) |
| 9 | Absolute expiry after suspend beyond 6 h equivalent | Resume triggers absolute-expiry renewal path; no revival |
| 10 | Resume immediately before vs immediately after each expiry boundary | Before: capability still valid, normal resume; after: terminal expiry handling; strict `<` comparison (M0.5.3 semantics retained) |
| 11 | No capability revival after resume | Expired capability stays terminal across suspend/resume cycles |
| 12 | No wall-clock adjustment can extend lifetime | Combined with tests 1–2: any system-time manipulation leaves bound evaluation unchanged |

## 7. Exact superseded M0.5.4 clauses

| M0.5.4 clause | Existing wording | M0.5.5 disposition |
|---|---|---|
| Renewal contract §9, Windows sentence | "on Windows `QueryPerformanceCounter` behaviour across sleep is documented as not guaranteed to advance" | **Replaced** — QPC is documented suspend-inclusive (§2 verbatim); claim withdrawn |
| Renewal contract §9, Windows recommendation | "a wall-clock-anchored monotonic hybrid" | **Withdrawn** — no hybrid justified; monotonic suspend-inclusive source required instead |
| Renewal contract §9, required semantics | suspend counts toward bounds; wall-clock changes irrelevant | **Retained** (now with correct per-platform evidence) |
| Renewal contract §9, Linux distinction | CLOCK_MONOTONIC excludes suspend; CLOCK_BOOTTIME includes it | **Retained** unchanged |
| Renewal contract §12.2 (unverified: clock API mapping) | gate G-C1 | **Retained and refined** — now split G-C1 (Windows source verification) and the Linux boot-time mapping requirement; Instant-as-guarantee conflation explicitly barred (§4) |
| Open gates G-C1 | "platform clock API satisfying boot-time suspend semantics" | **Superseded by this document's §4–§5 formulation** |

## 8. References (retrieved 2026-12-24)

- Microsoft Learn, Acquiring high-resolution time stamps (QPC sleep-inclusive statement; monotonic; system-time independent): https://learn.microsoft.com/en-us/windows/win32/SysInfo/acquiring-high-resolution-time-stamps
- Linux clock_gettime(2) (CLOCK_MONOTONIC vs CLOCK_BOOTTIME): https://man7.org/linux/man-pages/man2/clock_gettime.2.html
- Rust std::time::Instant (monotonic guarantee; platform-dependent suspend behaviour): https://doc.rust-lang.org/std/time/struct.Instant.html

## 9. Unverified items

1. Windows power states beyond standby/hibernate/connected standby (documentation scope limit, §2.4).
2. The exact Rust/platform API satisfying the requirement on each target (G-C1; implementation gate).
3. Nothing implemented or runtime-tested; all tests are specifications.