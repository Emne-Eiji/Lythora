# Lythora M0.5.8 — Rust Instant Documentation Version Traceability (Carried Forward from M0.5.7; Technical Content Unchanged)

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · **Carried forward from M0.5.7 for milestone completeness and traceability; technical content unchanged.** This document was authored in M0.5.7 (superseding M0.5.6 Rust report §8 item 1 and M0.5.6 Open Gates G-R1) and is reproduced here without technical revision: M0.5.8 is a footnote-wording correction only and does not touch Rust Instant documentation/version traceability. The original M0.5.7 file is preserved unmodified.

This document is complete and independently readable. The substantive Rust `Instant` API-guarantee correction from M0.5.6 is **unchanged and preserved** (§4); only the traceability metadata is corrected.

---

## 1. The defect being corrected

M0.5.6 §8 stated: "The documentation page exposed no explicit version banner in the fetched HTML; the quotations are from the current stable-channel page as retrieved 2026-12-24," and M0.5.6 Open Gates G-R1 carried that as an open uncertainty. **That statement is incorrect.** The rust-lang.org documentation pages carry a version banner, and it is observable in the fetched page. M0.5.6 misread its own fetch (the banner sits in page chrome that the text-extraction pass flattened, and the `1.8.0 · Source` annotation beside the `Instant` item was mistaken for — or at least not distinguished from — the documentation version). M0.5.7 records the actual metadata and closes the specific uncertainty.

## 2. Source re-verification (retrieved 2026-12-25)

- **URL:** https://doc.rust-lang.org/std/time/struct.Instant.html
- **Retrieved:** 2026-12-25.
- **Standard-library documentation version displayed by the page:** **`std 1.101.0`**.
- **Source/build revision displayed:** **`4fe83d837`**.
- **Date associated with that revision:** **`2026-12-22`** (rendered together with the revision as `std 1.101.0 (4fe83d837 2026-12-22)` in the page header).
- **Separate item annotation beside the `Instant` item:** **`1.8.0 · Source`** (the rustdoc item-path annotation, rendered immediately before `pub struct Instant`).

Verified directly from the page as fetched for this assignment: the header banner string `std 1.101.0 (4fe83d837 2026-12-22)` appears once; the item annotation `1.8.0` appears in the item-path line for the struct.

## 3. The exact distinction (required wording)

| Annotation | What it is | What it is NOT |
|---|---|---|
| `std 1.101.0 (4fe83d837 2026-12-22)` | The **standard-library documentation version** served by doc.rust-lang.org: the rustc commit (`4fe83d837`, dated 2026-12-22) whose stdlib documentation this page renders | Not a locally installed compiler version; not a Lythora-pinned toolchain; not a statement about any Rust installation on any machine |
| `1.8.0 · Source` | The **item stability/version annotation** for `Instant` itself — the Rust version in which this item reached its current stability status, as tracked by rustdoc | Not the documentation version; not the page's stdlib build; must never be described as "the current standard-library documentation version" |

**Retrieval date vs source build date:** the page was retrieved **2026-12-25**; the documentation content was built from source revision `4fe83d837` dated **2026-12-22**. These are distinct facts and are recorded separately. No pinned toolchain is inferred from the documentation page — the page tells us what rust-lang.org served, not what Lythora will compile with.

## 4. The API-guarantee correction is preserved unchanged

The substantive M0.5.6 correction stands verbatim and is not altered by this traceability fix:

- `Instant` is "a measurement of a monotonically nondecreasing clock"; instants are guaranteed, **"barring platform bugs"**, to be no less than any previously measured instant.
- **"instants are not guaranteed to be steady"** — ticks may vary; an instant "may jump forwards or experience time dilation (slow down or speed up), but it will never go backwards."
- **"it is also not specified whether system suspends count as elapsed time or not. The behavior varies across platforms and Rust versions."**
- The public API wording does **not** expressly promise immunity to system-clock changes; that phrase is not attributed to the API (M0.5.6 withdrawal retained).
- The three-level separation is retained: (1) public API promise, (2) current platform implementation observation, (3) Lythora verification requirement.

The version-banner correction changes **only** which documentation artefact the quotations were read from — it does not change a single quoted guarantee.

## 5. Platform requirements preserved (not reopened)

- **Windows:** QPC evidence as accepted in M0.5.5/M0.5.6 (monotonic, independent of system time, suspend-inclusive for documented standby/hibernate/connected-standby states). The selected implementation mapping remains a verification gate (G-C1). No wall-clock hybrid.
- **Linux:** `CLOCK_MONOTONIC` excludes suspend; `CLOCK_BOOTTIME` includes suspend; a BOOTTIME-equivalent source remains mandatory; `CLOCK_MONOTONIC`-only remains non-compliant; `std::time::Instant` alone remains insufficient for the Linux suspend-inclusive security-clock requirement under the current documented mapping.
- **macOS:** no clock research conducted (later milestone).

## 6. G-R1 disposition (corrected)

| Old G-R1 (M0.5.6) | M0.5.7 disposition |
|---|---|
| "The fetched documentation page exposed no explicit version banner; quotations are from the current stable-channel page as retrieved. If a future Rust version changes the documented wording, the contract text must be re-verified." | **Corrected and partially closed.** The page **does** expose version metadata: `std 1.101.0 (4fe83d837 2026-12-22)`, recorded in §2–§3. The specific uncertainty ("no version metadata observable") is **closed**. |
| — | **Retained as a forward requirement (not closed here):** when Lythora selects its actual pinned toolchain, the API wording and relevant platform implementation must be **re-compared against that pinned toolchain and the target platforms** (Windows/Ubuntu 24.04/Fedora). The documentation version observed today says nothing about the toolchain that will eventually be used. Recorded as gate **G-R1′** in the Open Gates report. |
| — | Platform mapping gates **G-C1/G-C1a remain open** (§5). |

## 7. Test/verification specifications affected (specifications only — none run)

No M0.5.6 clock test changes: the 12 clock tests are retained as written (the guarantee wording they test is unchanged). One documentation-level verification specification is added:

| # | Check | Expected |
|---|---|---|
| V1 | Traceability assertion: any future re-fetch of the Instant documentation page records (a) the page's stdlib documentation version banner, (b) its source revision and date, (c) the retrieval date separately, and (d) the item annotation separately — and never conflates (a) with (d) | Asserted in this record (§3); future re-verifications must follow the same discipline |
| V2 | At toolchain-pinning time: compare the pinned toolchain's actual `Instant` documentation/behaviour against the M0.5.6 guarantee wording and the platform clock requirements (§5) | Future gate G-R1′; not performable now |

## 8. Exact superseded M0.5.6 clauses

| M0.5.6 clause | Existing wording | Disposition |
|---|---|---|
| Rust report §8 item 1 | "The documentation page exposed no explicit version banner in the fetched HTML" | **Replaced** — the page exposes `std 1.101.0 (4fe83d837 2026-12-22)`; recorded in §2 |
| Open Gates G-R1 | version-banner uncertainty kept open | **Corrected and partially closed** (§6): metadata observable and recorded; toolchain-comparison requirement retained as G-R1′ |
| Rust report §2 (quotations), §3 (three levels), §4 (retained decisions), §5 (12 clock tests) | — | **Retained unchanged** |

## 9. References (retrieved 2026-12-25)

- Rust `std::time::Instant` documentation page (version banner `std 1.101.0 (4fe83d837 2026-12-22)`; item annotation `1.8.0 · Source`): https://doc.rust-lang.org/std/time/struct.Instant.html
- M0.5.6 Rust Instant correction report (guarantee wording retained): `report/M0.5.6/Lythora_M0.5.6_Rust_Instant_Public_API_Guarantee_Correction.md`

## 10. Unverified items

1. The version banner reflects what doc.rust-lang.org served on 2026-12-25; it is not evidence about any local or future toolchain.
2. The item annotation `1.8.0` is rustdoc's stability annotation for the item; its precise semantics (stability-since tracking) are rustdoc's, recorded here only to prevent conflation with the documentation version.
3. Nothing implemented, built, or runtime-verified.