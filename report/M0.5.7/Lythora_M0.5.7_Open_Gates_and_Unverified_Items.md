# Lythora M0.5.7 — Open Gates and Unverified Items

**Date:** 2026-12-25 · **Operator:** Saffron (Perch) · Consolidates every gate and unverified assumption remaining after M0.5.7. Documentation closure ≠ implementation or runtime acceptance: **every gate below remains open** except the one specific documentation-metadata uncertainty M0.5.7 was scoped to close.

## 1. Gates closed by M0.5.7 (the only closure in this milestone)

| # | Gate | Closure |
|---|---|---|
| G-R1 (M0.5.6) | "Documentation page exposed no version metadata; contract text must be re-verified if wording changes" | **Closed in its specific form:** the page's version metadata is observable and recorded (`std 1.101.0 (4fe83d837 2026-12-22)`, retrieved 2026-12-25; item annotation `1.8.0 · Source` distinguished). The forward-looking part survives as **G-R1′** below. |

## 2. Retained/new gates (all open)

### Rust toolchain and documentation

| # | Gate | Specified in | Status |
|---|---|---|---|
| G-R1′ | At toolchain-pinning time: compare the pinned toolchain's actual `Instant` API documentation/behaviour and the platform clock implementations against the M0.5.6 guarantee wording and the §5 platform requirements (Windows QPC mapping; Linux BOOTTIME-equivalent) | Version traceability report §6, §7 V2 | **Open** — not performable until a toolchain is selected; the observed docs version (std 1.101.0) is not evidence about any future toolchain |
| G-C1 | Windows: verify the selected Rust/platform API provides QPC-documented semantics (monotonic, system-time independent, suspend-inclusive). Linux: verify the selected source provides CLOCK_BOOTTIME-equivalent semantics; `std::time::Instant` alone is non-compliant on Linux | M0.5.5/M0.5.6 clock contracts | **Open** |
| G-C1a | Windows power states beyond the documented standby/hibernate/connected-standby set are not claimed covered | M0.5.5 clock report §2.4 | **Open** |

### IPv6 registry, generator, and CI

| # | Gate | Status |
|---|---|---|
| G-V1 | Policy generator implements the corrected partial-allocation rule (proven numeric containment; fail-closed on ambiguity) — specified, not implemented | **Open** |
| G-V2 | Committed IANA snapshots with recorded hashes (incl. the special-purpose snapshot `2071E0B9…` re-verified 2026-12-25) — specified, not committed | **Open** |
| G-V3 | CI registry-drift detection | **Open** |
| G-V4 | CIDR parser tested with the parse-then-policy vector discipline | **Open** |

### Inherited runtime gates (unchanged from M0.5.4–M0.5.6)

G-A1 (webview rebind/event ordering), G-A2 (webview 404 retry behaviour), G-A3 (renewal test battery), G-B3 (SSRF classification batteries): **all open**.

## 3. Test specifications — explicitly unexecuted

- Parent-deny specifications P1–P8 (parent deny report §6): **specifications only**.
- Traceability/verification specifications V1–V2 (version traceability report §7): **specifications only**.
- The M0.5.6 suites (18 IPv6 + 12 clock) are retained unchanged and remain unexecuted.
- **No test in any M0.5.7 document has been run; none is marked passed.**

## 4. Owner gates retained

- **Directed-broadcast residual risk: UNACCEPTED — PENDING EXPLICIT OWNER APPROVAL** (M0.5.5 disposition; untouched by M0.5.7; dependent implementation work remains gated on it).
- Deferred owner decisions unchanged: code-signing certificate budget (first Windows release); Apple developer account (macOS milestone); store packaging (indefinite); `LICENSE` copyright-holder string (clean-room completion); encoder-licensing decision (conditional on M-L1 gate failure).
- **No new owner decision arose from M0.5.7.**

## 5. Unverified assumptions

1. The special-purpose snapshot (Last Updated 2025-10-09) remains stable until the CI drift gate exists; the 2026-12-25 re-fetch confirmed no change as of today.
2. The rust-lang.org documentation version observed (std 1.101.0, built 2026-12-22) reflects what the site served on 2026-12-25; it is not evidence about any local installation or future pinned toolchain.
3. The blanket-deny rule's application to footnote-bearing rows is a documented Lythora policy choice; whether a future owner wishes to model IANA's footnote nuance is **not** decided here and requires explicit owner action if ever revisited.

## 6. Documentation closure vs acceptance (explicit separation)

M0.5.7 closes **documentation** defects: the omitted parent special-purpose row, the footnote interpretation, the parent-deny test coverage, and the Rust version-traceability error. It does **not** close any runtime, implementation, CI, generator, or owner gate above. IPv6 destination classification, generator correctness, clock behaviour, and platform mappings all remain unverified until the gates are performed under separate authorization.